"""Modelo de datos y normalización del API oficial Nobel 2.1.

Una edición de premio (categoria-año) es distinta del galardonado y de
la asignación del premio a una persona u organización.
"""
from __future__ import annotations
import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

CATEGORY_NAMES = {
    "phy": "Física", "chem": "Química", "med": "Fisiología o Medicina",
    "lit": "Literatura", "pea": "Paz", "eco": "Ciencias Económicas",
}
CATEGORY_PATHS = {
    "phy": "physics", "chem": "chemistry", "med": "medicine",
    "lit": "literature", "pea": "peace", "eco": "economic-sciences",
}
CATEGORIES = tuple(CATEGORY_NAMES)
# Carpeta de cada disciplina bajo premios/
DIRS = {"phy": "fisica", "chem": "quimica", "med": "medicina", "lit": "literatura", "pea": "paz", "eco": "economia"}
# Carpetas de expedientes escritas a mano antes de existir el generador.
SLUG_OVERRIDES = {"1921-phy:26": "einstein"}
UNIDADES = (
    ("Introducción", "resultado esperado, diagnóstico y mapa de preguntas"),
    ("Contexto", "historia y debates previos, evitando presentismo"),
    ("Galardonados", "biografías breves, colaboradores, redes y condiciones institucionales"),
    ("Antes del avance", "problemas irresueltos y teorías entonces disponibles"),
    ("Problema original", "pregunta precisa y condiciones del momento"),
    ("Fundamentos", "conceptos, definiciones y supuestos necesarios"),
    ("Métodos", "cómo se obtuvieron y evaluaron los argumentos o datos"),
    ("Cronología", "versiones iniciales, dificultades y avances acumulativos"),
    ("Contribución", "explicación profunda y articulada del fenómeno, obra o iniciativa"),
    ("Evidencia primaria", "experimento, documento, obra o corpus original"),
    ("Ejemplos", "problemas graduados, representaciones y errores comunes"),
    ("Recepción", "réplicas, crítica, recepción literaria o efectos diplomáticos"),
    ("Reconocimiento", "qué reconoció realmente el jurado y cuándo se concedió"),
    ("Debates", "controversias sustentadas y diversas interpretaciones"),
    ("Límites", "alcance, fallas, resultados corregidos y preguntas abiertas"),
    ("Aplicaciones", "usos reales y distinción entre ciencia, tecnología e inferencia"),
    ("Conexiones", "influencias antes/después y cruces entre categorías"),
    ("Ética e impacto", "beneficios, daños, distribución y responsabilidades"),
    ("Práctica", "proyecto, rúbrica, autoevaluación, soluciones diferenciadas"),
    ("Síntesis", "explicación integradora, bibliografía y nuevas investigaciones"),
)


def slugify(text, limit=60):
    import re
    import unicodedata
    tabla = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "Ø": "O", "đ": "d", "Đ": "D", "ð": "d", "Ð": "D", "ı": "i", "ß": "ss", "æ": "ae", "Æ": "AE", "œ": "oe", "Œ": "OE", "þ": "th", "Þ": "Th"})
    text = unicodedata.normalize("NFKD", (text or "").translate(tabla)).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:limit].strip("-")


def assignment_slugs(prize):
    """Pares (asignación, carpeta) únicos y estables dentro de un premio."""
    used, out = set(), []
    for a in prize["asignaciones"]:
        lid = a.get("laureado_id") or "x"
        slug = SLUG_OVERRIDES.get(f"{prize['id']}:{lid}") or slugify(a.get("nombre") or "") or f"laureado-{lid}"
        if slug in used:
            slug = f"{slug}-{lid}"
        used.add(slug)
        out.append((a, slug))
    return out


def prize_dir(prize):
    return f"premios/{DIRS[prize['categoria']]}/{prize['anio']}"


def expediente_state(root, prize):
    """'desarrollado' si alguna carpeta de laureado tiene sus 20 unidades."""
    if not prize["asignaciones"]:
        return "sin_laureados"
    base = Path(root) / prize_dir(prize)
    for _, slug in assignment_slugs(prize):
        if len(list((base / slug).glob("unidad-??.md"))) == 20:
            return "desarrollado"
    return "andamiaje"


def localized(value):
    if isinstance(value, dict):
        return value.get("en") or value.get("se") or next((v for v in value.values() if isinstance(v, str)), "")
    return value if isinstance(value, str) else ""


def name_of_laureate(item):
    for field in ("knownName", "fullName", "orgName"):
        name = localized(item.get(field))
        if name:
            return name
    return " ".join(filter(None, [localized(item.get("givenName")), localized(item.get("familyName"))])) or None


def as_category(item):
    raw = localized(item.get("category", ""))
    if raw in CATEGORIES:
        return raw
    norm = raw.strip().lower()
    reverse = {
        "physics": "phy", "chemistry": "chem", "physiology or medicine": "med",
        "literature": "lit", "peace": "pea", "economic sciences": "eco",
    }
    if norm in reverse:
        return reverse[norm]
    raise ValueError(f"Categoría Nobel desconocida: {raw!r}")


def _laureate_link(lid):
    return f"https://www.nobelprize.org/laureate/{lid}" if lid else None


def _prize_url(category, year):
    return f"https://www.nobelprize.org/prizes/{CATEGORY_PATHS[category]}/{year}/summary/"


def normalize(prizes, laureates, collected_at=None):
    """Normaliza payloads de /nobelPrizes y /laureates en datos reproducibles.

    No deduce automáticamente 'sin premio' desde un subconjunto de la API.
    """
    collected_at = collected_at or datetime.now(timezone.utc).isoformat()
    ls = {}
    for l in laureates:
        lid = str(l["id"])
        ls[lid] = {
            "id": lid,
            "nombre": name_of_laureate(l),
            "tipo": "organizacion" if l.get("orgName") else "persona",
            "nacimiento": (l.get("birth") or {}).get("date"),
            "fallecimiento": (l.get("death") or {}).get("date"),
            "fuente": _laureate_link(lid),
        }

    result = []
    seen = set()
    for item in prizes:
        category = as_category(item)
        year = int(item["awardYear"])
        uid = f"{year}-{category}"
        if uid in seen:
            raise ValueError(f"Premio duplicado en API: {uid}")
        seen.add(uid)
        awards = []
        for a in item.get("laureates") or []:
            lid = str(a.get("id", ""))
            if lid and lid not in ls:
                # La API de premios puede traer datos abreviados, no completar con suposiciones.
                ls[lid] = {"id": lid, "nombre": name_of_laureate(a), "tipo": "desconocido", "nacimiento": None, "fallecimiento": None, "fuente": _laureate_link(lid)}
            elif lid and not ls[lid]["nombre"]:
                ls[lid]["nombre"] = name_of_laureate(a)
            awards.append({
                "laureado_id": lid or None,
                "nombre": (ls.get(lid) or {}).get("nombre") or name_of_laureate(a),
                "porcion": a.get("portion"),
                "motivacion": localized(a.get("motivation")),
                "orden": a.get("sortOrder"),
            })
        result.append({
            "id": uid,
            "anio": year,
            "categoria": category,
            "categoria_es": CATEGORY_NAMES[category],
            "estado": "otorgado" if awards else "sin_laureados_en_registro",
            "fecha_registrada_api": item.get("dateAwarded"),
            "motivacion_general": localized(item.get("topMotivation")),
            "asignaciones": awards,
            "fuente": _prize_url(category, year),
        })
    result.sort(key=lambda x: (x["anio"], CATEGORIES.index(x["categoria"])))
    return {"meta": {"fuente": "NobelPrize.org API 2.1", "consultado_utc": collected_at, "premios": len(result), "laureados_identificados": len(ls), "politica_vacios": "ausente no equivale a sin premio"}, "premios": result, "laureados": sorted(ls.values(), key=lambda x: x["id"])}


def coverage(catalog, end_year=2026, root=None):
    """Crea años/categorías como casillas; 'sin registro' NO significa ausencia de premio.

    El estado 'sin_premio_confirmado' exige corroboración del histórico oficial
    y no se deriva automáticamente de una casilla ausente.
    """
    indexed = {p["id"]: p for p in catalog["premios"]}
    out = []
    for year in range(1901, end_year + 1):
        for cat in CATEGORIES:
            if cat == "eco" and year < 1969:
                continue
            uid = f"{year}-{cat}"
            prize = indexed.get(uid)
            out.append({"anio": year, "categoria": cat, "id": uid, "estado": prize["estado"] if prize else "sin_registro_verificado", "expediente": (expediente_state(root, prize) if (prize and root) else ("andamiaje" if prize else "pendiente")), "ruta": (prize_dir(prize) + "/" if prize else ""), "fuente": _prize_url(cat, year)})
    return out


def save_catalog(catalog, root: Path, end_year=2026):
    outdir = root / "data" / "catalog"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "catalogo.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    slots = coverage(catalog, end_year=end_year, root=root)
    with (outdir / "cobertura.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["anio", "categoria", "id", "estado", "expediente", "ruta", "fuente"], lineterminator="\n")
        w.writeheader(); w.writerows(slots)
    return len(slots)


def bio_map(catalog):
    """Biografía de cada galardonado: ruta estable biografias/<década>/<slug>.md.

    La década es la del primer premio. Los slugs son únicos en todo el
    repositorio (si chocan, se añade el ID).
    """
    premios = defaultdict(list)
    for p in catalog["premios"]:
        for a in p["asignaciones"]:
            if a.get("laureado_id"):
                premios[a["laureado_id"]].append(p)
    out, usados = {}, set()
    for l in sorted(catalog["laureados"], key=lambda x: int(x["id"])):
        ps = sorted(premios.get(l["id"], []), key=lambda p: (p["anio"], CATEGORIES.index(p["categoria"])))
        if not ps:
            continue
        slug = slugify(l.get("nombre") or "") or f"laureado-{l['id']}"
        if slug in usados:
            slug = f"{slug}-{l['id']}"
        usados.add(slug)
        dec = f"{ps[0]['anio'] // 10 * 10}s"
        out[l["id"]] = {"id": l["id"], "slug": slug, "decada": dec, "ruta": f"biografias/{dec}/{slug}.md", "laureado": l, "premios": ps}
    return out
