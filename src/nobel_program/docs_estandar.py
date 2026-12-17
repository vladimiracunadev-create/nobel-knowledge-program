"""Cabecera profesional y figura de apoyo para cada página de documentación.

Replica el estándar de los otros programas: bloque ``cabecera`` (título,
insignias y navegación) y bloque ``figura`` (mapa SVG de la página).
Es idempotente: reemplaza los bloques si ya existen.
"""
from __future__ import annotations
import re
from pathlib import Path
from . import __version__
from .visual import fig_pagina

RAIZ = ["CHANGELOG", "CODE_OF_CONDUCT", "CONTRIBUTING", "DATA_LICENSES", "INICIO_RAPIDO_WINDOWS", "INSTALL",
        "LICENSE-CONTENT", "LICENSING_AUDIT", "RELEASE_NOTES", "ROADMAP", "SECURITY", "SUPPORT", "THIRD_PARTY_NOTICES", "TRADEMARKS"]
EXTRA = ["programa/README.md", "programa/METODO-DE-INTEGRACION.md", "programa/FASES.md", "premios/README.md",
         "data/catalog/README.md", "proyectos/README.md", "site/README.md"]
CAB = re.compile(r"<!-- cabecera:inicio -->.*?<!-- cabecera:fin -->\n*", re.S)
TIT = re.compile(r"<!-- cabecera:inicio -->.*?^# ([^\n]+)$", re.S | re.M)
FIG = re.compile(r"<!-- figura:inicio -->.*?<!-- figura:fin -->\n*", re.S)
EMOJI_RE = re.compile(r"^[←-⯿\U0001F000-\U0001FAFF️]")


def _objetivos(root: Path):
    for n in RAIZ:
        if (root / f"{n}.md").is_file():
            yield root / f"{n}.md"
    for p in sorted((root / "docs").rglob("*.md")):
        yield p
    for e in EXTRA:
        if (root / e).is_file():
            yield root / e


def _cabecera(titulo, rel, cat):
    n_ed, n_lau = len(cat["premios"]), len(cat["laureados"])
    r = rel
    return f"""<!-- cabecera:inicio -->
<div align="center">

# {titulo}

**Nobel Knowledge Program · {n_ed} ediciones · {format(n_lau, ',').replace(',', ' ')} galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-{__version__}-e67e22?style=flat-square)]({r}CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-{n_ed}-7c5cff?style=flat-square)]({r}premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)]({r}README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)]({r}LICENSE-CONTENT.md)

[🏠 Inicio]({r}README.md) ·
[🏅 Premios]({r}premios/README.md) ·
[📅 Programa]({r}programa/README.md) ·
[📖 Biografías]({r}biografias/README.md) ·
[👋 Empieza aquí]({r}docs/EMPIEZA-AQUI.md) ·
[❓ FAQ]({r}docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->
"""


def aplicar_docs(catalog, root: Path) -> dict:
    root = Path(root)
    out = root / "assets" / "diagramas" / "paginas"
    out.mkdir(parents=True, exist_ok=True)
    hechos = 0
    for md in _objetivos(root):
        rel_ruta = md.relative_to(root)
        rel = "../" * (len(rel_ruta.parts) - 1)
        texto = md.read_text(encoding="utf-8")
        previo = TIT.search(texto)
        texto = CAB.sub("", texto, count=1)
        texto = FIG.sub("", texto, count=1)
        lineas = texto.lstrip("\n").split("\n")
        titulo = None
        if lineas and lineas[0].startswith("# "):
            titulo = lineas[0][2:].strip()
            lineas = lineas[1:]
            while lineas and lineas[0].strip() == "":
                lineas = lineas[1:]
            if lineas and lineas[0].startswith("[") and " · [" in lineas[0]:
                lineas = lineas[1:]
        cuerpo = "\n".join(lineas).lstrip("\n")
        titulo = titulo or (previo.group(1).strip() if previo else md.stem.replace("_", " ").replace("-", " ").title())
        if not EMOJI_RE.match(titulo):
            titulo = "📄 " + titulo
        secs = [re.sub(r"^[#\s\d.·]+", "", h).strip() for h in re.findall(r"^## (.+)$", cuerpo, flags=re.M)]
        secs = [re.sub(r"[\U0001F000-\U0001FAFF←-⯿️]\s*", "", s_).strip() for s_ in secs if s_]
        slug = "--".join(rel_ruta.with_suffix("").parts).lower()
        limpio = re.sub(r"^[^\w]+", "", titulo)
        (out / f"{slug}.svg").write_text(fig_pagina(limpio, secs or ["Contenido de la página"]), encoding="utf-8")
        figura = f"""<!-- figura:inicio -->
![Mapa de la página: {limpio}]({rel}assets/diagramas/paginas/{slug}.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->
"""
        nuevo = _cabecera(titulo, rel, catalog) + "\n" + figura + "\n" + cuerpo
        nuevo = nuevo if nuevo.endswith("\n") else nuevo + "\n"
        if nuevo != md.read_text(encoding="utf-8"):
            md.write_text(nuevo, encoding="utf-8")
            hechos += 1
    return {"paginas": sum(1 for _ in _objetivos(root)), "actualizadas": hechos}
