"""Biografías de los galardonados: andamiaje, índice y enlaces bidireccionales.

Meta editorial: cada biografía redactada tiene al menos PALABRAS_MIN palabras,
fuentes reales y enlaza a sus expedientes Nobel (y ellos a ella). El generador
solo crea fichas ``pendiente`` con datos oficiales; NUNCA escribe la biografía.
Quien redacta una biografía borra las dos marcas de la cabecera y desde ese
momento el archivo es suyo: el generador ya no lo toca.
"""
from __future__ import annotations
import csv
import re
from pathlib import Path
from .catalog import CATEGORY_NAMES, CATEGORIES, assignment_slugs, bio_map, prize_dir
from .scaffold import EMOJI
from .visual import lectura_bio

PALABRAS_MIN = 3000
MARCA = "<!-- generado:nobel-bio -->"
PENDIENTE = "<!-- estado:pendiente -->"

PERSONA = [
    ("Origen y familia", "dónde y cuándo nació, contexto familiar, idioma, clase social, primeras influencias"),
    ("Formación", "escuelas, maestros, universidades, obstáculos y primeros intereses"),
    ("Trayectoria", "etapas de su vida profesional o creativa, con fechas, lugares e instituciones"),
    ("La obra explicada con claridad", "qué hizo, qué problema resolvió y por qué importó, sin jerga innecesaria"),
    ("Contexto histórico", "el mundo en el que vivió: guerras, política, instituciones, limitaciones"),
    ("El Nobel", "año del premio, año de la ceremonia, motivación oficial, con quién lo compartió y cómo se decidió"),
    ("Colaboradores, maestros y rivales", "la red humana detrás del trabajo; discrepancias y prioridades"),
    ("Controversias y límites", "críticas fundadas, errores, aspectos discutidos, con fuentes"),
    ("Después del Nobel", "los años siguientes, cargos, obras, cambios de rumbo"),
    ("Legado", "qué cambió, qué se corrigió, cómo se le recuerda"),
    ("Cronología", "tabla fecha · hecho · fuente"),
    ("Fuentes", "primarias (obras, cartas, discurso Nobel) y secundarias (biografías académicas)"),
]
ORGANIZACION = [
    ("Origen", "cuándo, dónde y por qué se fundó; fundadores"),
    ("Mandato y estructura", "qué hace, cómo se gobierna, cómo se financia"),
    ("Historia", "etapas, crisis y transformaciones"),
    ("Acción y resultados verificables", "qué logró y qué evidencia lo respalda"),
    ("Contexto histórico", "el entorno político y social en que actuó"),
    ("El Nobel", "año, motivación oficial, quién recogió el premio"),
    ("Críticas y límites", "objeciones fundadas, fracasos, dilemas éticos"),
    ("Después del Nobel", "evolución posterior"),
    ("Legado", "influencia duradera"),
    ("Cronología", "tabla fecha · hecho · fuente"),
    ("Fuentes", "documentos propios, informes y estudios independientes"),
]


def _rel(b):
    return "../../"


def _premios_md(b, desde_bio=True):
    filas = []
    for p in b["premios"]:
        slugs = {a.get("laureado_id"): s for a, s in assignment_slugs(p)}
        s = slugs.get(b["id"])
        ruta = f"{'../../' if desde_bio else ''}{prize_dir(p)}/{s}/README.md"
        filas.append(f"- {EMOJI[p['categoria']]} [{CATEGORY_NAMES[p['categoria']]} {p['anio']}]({ruta})")
    return "\n".join(filas)


def ficha_bio(b):
    l = b["laureado"]
    nombre = l.get("nombre") or f"Laureado {l['id']}"
    org = l["tipo"] == "organizacion"
    esquema = ORGANIZACION if org else PERSONA
    filas = "\n".join(f"| {i} | {t} | {d} |" for i, (t, d) in enumerate(esquema, 1))
    mot = []
    for p in b["premios"]:
        for a in p["asignaciones"]:
            if a.get("laureado_id") == b["id"]:
                mot.append(f"> {a.get('motivacion') or p.get('motivacion_general') or '—'}  \n> — {CATEGORY_NAMES[p['categoria']]} {p['anio']}, porción {a.get('porcion') or '—'}")
    return f"""{MARCA}
{PENDIENTE}
# 📖 {nombre}

[🏠 Inicio](../../README.md) · [📖 Biografías](../README.md) · [🗂️ Década {b['decada']}](README.md)

> **Estado: ⬜ biografía pendiente.** Esta ficha reúne datos oficiales y la estructura que debe tener la biografía (mínimo **{PALABRAS_MIN:,} palabras**, con fuentes reales). Todavía no es una biografía.

## Línea de vida

![Línea de vida de {nombre}](../../assets/diagramas/biografias/{b['slug']}.svg)

**Cómo leer el diagrama:** {lectura_bio(b)}

## Ficha oficial

| Dato | Valor |
|---|---|
| Nombre | {nombre} |
| Tipo | {l['tipo']} |
| Nacimiento / fallecimiento | {l.get('nacimiento') or '—'} / {l.get('fallecimiento') or '—'} |
| Identificador Nobel | `{l['id']}` |
| Ficha oficial | <{l.get('fuente') or '—'}> |

## Sus Premios Nobel

{_premios_md(b)}

**Motivación oficial** (original en inglés):

{chr(10).join(mot)}

## Estructura que debe tener la biografía

| # | Sección | Debe cubrir |
|---:|---|---|
{filas}

## Reglas de redacción

1. Entre **{PALABRAS_MIN:,} y 6 000 palabras**: ni un resumen ni un tratado.
2. Estilo claro y pedagógico, en español, sin hagiografía: se explican también los límites y las controversias.
3. Cada dato biográfico verificable lleva fuente; lo no comprobado se marca `⚠️ pendiente de verificación`.
4. Se distinguen **año del trabajo**, **año del premio** y **año de la ceremonia**.
5. Enlaza a cada expediente Nobel de la lista de arriba; el expediente ya enlaza de vuelta a esta página.
6. Al terminar, borra las dos primeras líneas de este archivo (marcas `generado` y `estado`) y ejecuta `python scripts/nobel.py check`.

Datos: NobelPrize.org API 2.1 (CC0). Proyecto independiente, sin afiliación con la Fundación Nobel.
"""


def _w(path: Path, texto: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    texto = texto if texto.endswith("\n") else texto + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != texto:
        path.write_text(texto, encoding="utf-8")


def palabras(texto: str) -> int:
    """Cuenta palabras de prosa propia: sin marcas HTML, destinos de enlaces, código, tablas ni bibliografía."""
    t = re.sub(r"<!--.*?-->", " ", texto, flags=re.S)
    t = re.split(r"^## Fuentes\b", t, maxsplit=1, flags=re.M)[0]   # la bibliografía no cuenta
    t = re.sub(r"^\|.*$", " ", t, flags=re.M)                      # tablas (ficha, cronología) no cuentan
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"^\|?[-:| ]+\|?$", " ", t, flags=re.M)
    return len(re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", t, flags=re.U))


def estado_bio(path: Path) -> tuple[str, int]:
    if not path.is_file():
        return "falta", 0
    t = path.read_text(encoding="utf-8")
    if PENDIENTE in t:
        return "pendiente", 0
    n = palabras(t)
    return ("redactada" if n >= PALABRAS_MIN else "corta"), n


def build_biografias(catalog, root: Path) -> dict:
    root = Path(root)
    bios = bio_map(catalog)
    cuenta = {"escrito": 0, "conservado": 0}
    for b in bios.values():
        path = root / b["ruta"]
        if path.exists() and MARCA not in path.read_text(encoding="utf-8"):
            cuenta["conservado"] += 1
            continue
        _w(path, ficha_bio(b))
        cuenta["escrito"] += 1
    por_dec: dict[str, list] = {}
    filas_csv = []
    for b in sorted(bios.values(), key=lambda b: (b["premios"][0]["anio"], int(b["id"]))):
        est, n = estado_bio(root / b["ruta"])
        por_dec.setdefault(b["decada"], []).append((b, est, n))
        filas_csv.append({"id": b["id"], "nombre": b["laureado"]["nombre"], "tipo": b["laureado"]["tipo"], "primer_premio": b["premios"][0]["anio"], "ruta": b["ruta"], "estado": est, "palabras": n})
    icono = {"pendiente": "⬜", "redactada": "✅", "corta": "🟡", "falta": "❌"}
    for dec, items in por_dec.items():
        tabla = "\n".join(f"| [{b['laureado']['nombre']}]({b['slug']}.md) | {', '.join(f'{CATEGORY_NAMES[p['categoria']]} {p['anio']}' for p in b['premios'])} | {icono[e]} | {n or '—'} |" for b, e, n in items)
        _w(root / "biografias" / dec / "README.md", f"""<!-- generado:nobel-bio-indice -->
# 📖 Biografías de la década {dec}

[🏠 Inicio](../../README.md) · [📖 Biografías](../README.md)

{len(items)} galardonados cuyo primer Nobel fue en la década de {dec}.

| Galardonado | Premios | Estado | Palabras |
|---|---|:---:|---:|
{tabla}
""")
    total = len(filas_csv)
    hechas = sum(1 for f in filas_csv if f["estado"] == "redactada")
    tabla = "\n".join(f"| [{d}]({d}/README.md) | {len(i)} | {sum(1 for _, e, _ in i if e == 'redactada')} |" for d, i in sorted(por_dec.items()))
    leer = []
    for b in sorted(bios.values(), key=lambda b: (b["premios"][0]["anio"], int(b["id"]))):
        est, n = estado_bio(root / b["ruta"])
        if est != "redactada":
            continue
        p0 = b["premios"][0]
        sl = {a["laureado_id"]: s_ for a, s_ in assignment_slugs(p0)}[b["id"]]
        dev = len(list((root / prize_dir(p0) / sl).glob("unidad-??.md"))) == 20
        leer.append(f"| {p0['anio']} | {p0['categoria_es']} | [{b['laureado']['nombre']}]({b['ruta'].split('/', 1)[1]}) | {n:,} | " + (f"[Expediente de 20 unidades](../{prize_dir(p0)}/{sl}/README.md)" if dev else "—") + " |")
    lista = "\n".join(leer)
    _w(root / "biografias" / "README.md", f"""<!-- generado:nobel-bio-indice -->
# 📖 Biografías de los galardonados

[🏠 Inicio](../README.md) · [🏅 Premios](../premios/README.md) · [📅 Programa](../programa/README.md)

Una biografía de **al menos {PALABRAS_MIN:,} palabras** por cada galardonado, **antes** de desarrollar su expediente Nobel. Cada expediente enlaza a la biografía y la biografía a sus expedientes.

**{hechas} de {total} redactadas** · ⬜ pendiente · ✅ redactada (≥ {PALABRAS_MIN:,} palabras) · 🟡 en curso, aún corta

## ✅ Lo que ya puedes leer

| Año | Disciplina | Biografía | Palabras | Expediente |
|---:|---|---|---:|---|
{lista}

## Todas las décadas

| Década del primer Nobel | Galardonados | Redactadas |
|---|---:|---:|
{tabla}

Estructura y reglas: ver la sección «Biografías» de [AGENTS.md](../AGENTS.md). Progreso en [`data/catalog/biografias.csv`](../data/catalog/biografias.csv).
""")
    with (root / "data" / "catalog" / "biografias.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "nombre", "tipo", "primer_premio", "ruta", "estado", "palabras"], lineterminator="\n")
        w.writeheader()
        w.writerows(filas_csv)
    return {"biografias": total, "redactadas": hechas, **cuenta}
