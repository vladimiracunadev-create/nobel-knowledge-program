#!/usr/bin/env python3
"""Revisa los enlaces externos de los .md (uso mensual, no bloquea el CI).

Uso: python scripts/revisar_enlaces.py informe.md
Código de salida: 0 sin rotos, 1 con enlaces rotos.
"""
import re
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
URL = re.compile(r"\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>")
OMITIR = ("shields.io", "github.com/vladimiracunadev-create/nobel-knowledge-program/security", "creativecommons.org")


def estado(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "nobel-knowledge-program/link-check"}, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:  # nosec B310 - solo http(s), validado por la expresión regular
            return r.status
    except Exception as e:  # noqa: BLE001
        codigo = getattr(e, "code", None)
        if codigo in (403, 405, 429):
            return 200
        return codigo or 0


def main():
    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "informe-enlaces.md"
    vistos, rotos = {}, []
    for md in RAIZ.rglob("*.md"):
        if {"dist", ".git", "premios", "biografias"} & set(md.relative_to(RAIZ).parts[:1]):
            continue
        for m in URL.finditer(md.read_text(encoding="utf-8")):
            u = m.group(1) or m.group(2)
            if any(o in u for o in OMITIR):
                continue
            vistos.setdefault(u, []).append(str(md.relative_to(RAIZ)))
    for u, fuentes in sorted(vistos.items()):
        e = estado(u)
        if not 200 <= e < 400:
            rotos.append((u, e, fuentes[0]))
    lineas = [f"# Revisión de enlaces externos\n\nRevisados: {len(vistos)} · Rotos: {len(rotos)}\n"]
    lineas += [f"- {u} → {e} (en `{f}`)" for u, e, f in rotos]
    destino.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 1 if rotos else 0


if __name__ == "__main__":
    sys.exit(main())
