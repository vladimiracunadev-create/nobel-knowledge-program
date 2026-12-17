"""Validación de estructura, enlaces internos y cifras frente al catálogo."""
from __future__ import annotations
import re
from pathlib import Path
from urllib.parse import unquote
from .catalog import assignment_slugs, prize_dir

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
