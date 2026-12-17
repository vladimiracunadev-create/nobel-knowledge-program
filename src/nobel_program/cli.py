"""Interfaz para la sincronización, evaluación y consulta local."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .api import fetch_all
from .catalog import normalize, save_catalog
from .site import write_site
from .scaffold import scaffold


def root_path():
    return Path(__file__).resolve().parents[2]


def load(root):
    f = root / "data/catalog/catalogo.json"
    if not f.exists():
        raise FileNotFoundError("El catálogo todavía no está sincronizado. Ejecuta: uv run nobel sync")
    return json.loads(f.read_text(encoding="utf-8"))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="nobel", description="Programa de conocimiento Nobel")
    parser.add_argument("--root", type=Path, default=root_path(), help="Directorio del repositorio")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sy = sub.add_parser("sync", help="Importar TODOS los premios desde NobelPrize.org")
    sy.add_argument("--until", type=int, default=2026)
    imp = sub.add_parser("import-fixture", help="Importación de archivo de prueba local; NO catálogo oficial")
    imp.add_argument("--until", type=int, default=2026)
    sub.add_parser("stats", help="Estadísticas del catálogo local")
    se = sub.add_parser("search", help="Buscar nombre o año en el catálogo")
    se.add_argument("texto")
    sub.add_parser("build-site", help="Generar HTML offline del catálogo sincronizado")
    sub.add_parser("scaffold", help="Genera índices (no lecciones) para cada premio registrado, sin sobrescribir")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.cmd in ("sync", "import-fixture"):
            if args.cmd == "sync":
                prizes, laureates = fetch_all("nobelPrizes"), fetch_all("laureates")
            else:
                payload = json.loads((root / "tests/fixtures/api_sample.json").read_text(encoding="utf-8"))
                prizes, laureates = payload["nobelPrizes"], payload["laureates"]
            cat = normalize(prizes, laureates)
            slots = save_catalog(cat, root, args.until)
            write_site(cat, root / "site/catalogo.html")
            mode = "MUESTRA DE PRUEBA" if args.cmd == "import-fixture" else "SINCRONIZADO DESDE FUENTE OFICIAL"
            print(f"{mode}: {len(cat['premios'])} premios, {len(cat['laureados'])} laureados, {slots} casillas históricas.")
        elif args.cmd == "stats":
            cat = load(root)
            print(json.dumps(cat["meta"], ensure_ascii=False, indent=2))
            if len(cat["premios"]) < 100:
                print("ADVERTENCIA: catálogo parcial/de muestra, no universo histórico completo.")
        elif args.cmd == "search":
            cat = load(root)
            q = args.texto.casefold()
            for prize in cat["premios"]:
                text = " ".join([str(prize["anio"]), prize["categoria_es"], prize.get("motivacion_general") or "", " ".join(a.get("nombre") or "" for a in prize["asignaciones"])]).casefold()
                if q in text:
                    print(f"{prize['anio']} · {prize['categoria_es']} · {', '.join(a.get('nombre') or '?' for a in prize['asignaciones'])} · {prize['fuente']}")
        elif args.cmd == "scaffold":
            cat = load(root)
            print(json.dumps(scaffold(cat, root), ensure_ascii=False))
        elif args.cmd == "build-site":
            cat = load(root)
            write_site(cat, root / "site/catalogo.html")
            print("Portal regenerado: site/catalogo.html")
        return 0
    except (RuntimeError, FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
