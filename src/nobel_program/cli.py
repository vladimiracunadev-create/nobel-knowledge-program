"""Interfaz para la sincronización, evaluación y consulta local."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .api import fetch_all
from .catalog import normalize, save_catalog
from .site import build_site
from .scaffold import scaffold
from .programa import build_programa
from .visual import build_visual
from .validar import validar
from .biografias import build_biografias
from .docs_estandar import aplicar_docs
from .recursos import build_recursos
from .tabla import build_tabla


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
    imp.add_argument("--force", action="store_true", help="Sobrescribir un catálogo completo con la muestra")
    sub.add_parser("stats", help="Estadísticas del catálogo local")
    se = sub.add_parser("search", help="Buscar nombre o año en el catálogo")
    se.add_argument("texto")
    bs = sub.add_parser("build-site", help="Generar el sitio estático (GitHub Pages) en dist/sitio")
    bs.add_argument("--out", type=Path, default=None)
    sub.add_parser("scaffold", help="Crea premios/<disciplina>/<año>/<galardonado>/ sin sobrescribir lo escrito a mano")
    sub.add_parser("build-program", help="Genera programa/ (años, décadas, conexiones) y los diagramas SVG")
    sub.add_parser("build-bios", help="Crea biografias/ (fichas pendientes, índices y CSV de avance)")
    sub.add_parser("build-docs", help="Aplica cabecera estándar y figura a las páginas de documentación")
    sub.add_parser("build-recursos", help="Material integral, guía de evaluación y cartera de verificación de los expedientes desarrollados")
    sub.add_parser("build-all", help="diagramas + carpetas + biografías + programa + docs + sitio")
    sub.add_parser("check", help="Valida estructura, enlaces y cifras contra el catálogo")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.cmd in ("sync", "import-fixture"):
            if args.cmd == "sync":
                prizes, laureates = fetch_all("nobelPrizes"), fetch_all("laureates")
            else:
                actual = root / "data/catalog/catalogo.json"
                if not args.force and actual.exists() and len(json.loads(actual.read_text(encoding="utf-8"))["premios"]) > 100:
                    raise ValueError("Ya hay un catálogo oficial completo; import-fixture lo sobrescribiría con 4 premios. Usa --force si de verdad lo quieres.")
                payload = json.loads((root / "tests/fixtures/api_sample.json").read_text(encoding="utf-8"))
                prizes, laureates = payload["nobelPrizes"], payload["laureates"]
            cat = normalize(prizes, laureates)
            slots = save_catalog(cat, root, max(args.until, max(p["anio"] for p in cat["premios"])))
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
            res = scaffold(cat, root)
            save_catalog(cat, root, max(p["anio"] for p in cat["premios"]))
            print(json.dumps(res, ensure_ascii=False))
        elif args.cmd == "build-program":
            cat = load(root)
            print(json.dumps({**build_programa(cat, root), "diagramas": build_visual(cat, root)}, ensure_ascii=False))
        elif args.cmd == "build-site":
            cat = load(root)
            print(json.dumps(build_site(cat, root, args.out or root / "dist" / "sitio"), ensure_ascii=False))
        elif args.cmd == "build-all":
            cat = load(root)
            r3 = build_visual(cat, root)
            r1 = scaffold(cat, root)
            r5 = build_biografias(cat, root)
            save_catalog(cat, root, max(p["anio"] for p in cat["premios"]))
            r2 = build_programa(cat, root)
            r6 = aplicar_docs(cat, root)
            r7 = build_recursos(cat, root)
            build_tabla(cat, root)
            r4 = build_site(cat, root, root / "dist" / "sitio")
            print(json.dumps({"recursos": r7, "scaffold": r1, "biografias": r5, "programa": r2, "diagramas": r3, "docs": r6, "sitio": r4}, ensure_ascii=False))
        elif args.cmd == "build-recursos":
            print(json.dumps(build_recursos(load(root), root), ensure_ascii=False))
        elif args.cmd == "build-bios":
            print(json.dumps(build_biografias(load(root), root), ensure_ascii=False))
        elif args.cmd == "build-docs":
            print(json.dumps(aplicar_docs(load(root), root), ensure_ascii=False))
        elif args.cmd == "check":
            cat = load(root)
            errores = validar(cat, root)
            for e in errores[:60]:
                print("✗", e)
            print(f"{len(errores)} problema(s)." if errores else "✓ Estructura, enlaces y cifras consistentes.")
            return 1 if errores else 0
        return 0
    except (RuntimeError, FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
