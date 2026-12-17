"""Validación de estructura, enlaces internos y cifras frente al catálogo."""
from __future__ import annotations
import re
from pathlib import Path
from urllib.parse import unquote
from .catalog import assignment_slugs, prize_dir, bio_map

LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)")
OMITIR = {".git", "dist", ".venv", "__pycache__", "node_modules"}


def _md(root: Path):
    for p in root.rglob("*.md"):
        if not (set(p.relative_to(root).parts) & OMITIR):
            yield p


def validar(catalog, root: Path) -> list[str]:
    root = Path(root)
    err = []
    anios = {p["anio"] for p in catalog["premios"]}
    for p in catalog["premios"]:
        base = root / prize_dir(p)
        if not (base / "README.md").is_file():
            err.append(f"Falta ficha del premio {p['id']}: {base / 'README.md'}")
        for a, s in assignment_slugs(p):
            if not (base / s / "README.md").is_file():
                err.append(f"Falta carpeta del galardonado {p['id']}/{s}")
    from .biografias import estado_bio, PALABRAS_MIN
    for b in bio_map(catalog).values():
        ruta = root / b["ruta"]
        est, n = estado_bio(ruta)
        if est == "falta":
            err.append(f"Falta biografía de {b['laureado']['nombre']}: {b['ruta']}")
            continue
        if est == "corta":
            err.append(f"Biografía con {n} palabras (mínimo {PALABRAS_MIN}): {b['ruta']}")
        texto = ruta.read_text(encoding="utf-8")
        for p in b["premios"]:
            sl = {a.get("laureado_id"): s for a, s in assignment_slugs(p)}[b["id"]]
            destino = f"{prize_dir(p)}/{sl}/README.md"
            if destino not in texto.replace("../", ""):
                err.append(f"La biografía {b['ruta']} no enlaza a su expediente {destino}")
            ficha = root / prize_dir(p) / sl / "README.md"
            if ficha.is_file() and b["ruta"] not in ficha.read_text(encoding="utf-8").replace("../", ""):
                err.append(f"El expediente {destino} no enlaza a su biografía {b['ruta']}")
    # Los expedientes con 20 unidades se auditan como el piloto.
    for p in catalog["premios"]:
        for a, sl in assignment_slugs(p):
            carpeta = root / prize_dir(p) / sl
            unidades = sorted(carpeta.glob("unidad-??.md"))
            if not unidades:
                continue
            if len(unidades) != 20:
                err.append(f"Expediente incompleto ({len(unidades)}/20 unidades): {prize_dir(p)}/{sl}")
                continue
            for u in unidades:
                t = u.read_text(encoding="utf-8")
                n = len(t.split())
                num = int(u.stem[-2:])
                if n < 160:
                    err.append(f"Unidad demasiado corta ({n} palabras): {u.relative_to(root)}")
                for marca in ("**Actividad:**", "**Evidencia:**"):
                    if marca not in t:
                        err.append(f"Falta {marca} en {u.relative_to(root)}")
                if num not in (19, 20) and "**Pregunta" not in t:
                    err.append(f"Falta **Pregunta en {u.relative_to(root)}")
    for y in anios:
        if not (root / "programa" / "anios" / f"{y}.md").is_file():
            err.append(f"Falta integración del año {y}")
    for md in _md(root):
        texto = md.read_text(encoding="utf-8")
        if "�" in texto:
            err.append(f"Codificación dañada: {md.relative_to(root)}")
        for m in LINK.finditer(texto):
            destino = m.group(1)
            if destino.startswith(("http://", "https://", "mailto:", "#", "<")):
                continue
            ruta = unquote(destino.split("#")[0])
            if ruta and not (md.parent / ruta).resolve().exists():
                err.append(f"Enlace roto en {md.relative_to(root)}: {destino}")
    return err
