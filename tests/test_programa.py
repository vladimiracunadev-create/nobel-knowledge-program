import json
import tempfile
import unittest
from pathlib import Path
from nobel_program.catalog import normalize, slugify, assignment_slugs, expediente_state
from nobel_program.scaffold import scaffold, MARCA
from nobel_program.programa import build_programa
from nobel_program.visual import build_visual
from nobel_program.site import build_site
from nobel_program.validar import validar
from nobel_program.recursos import guia

FIX = Path(__file__).parent / "fixtures/api_sample.json"


def catalogo():
    p = json.loads(FIX.read_text(encoding="utf-8"))
    return normalize(p["nobelPrizes"], p["laureates"], "2026-01-01T00:00:00Z")


class ProgramaTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Marie Skłodowska-Curie"), "marie-sklodowska-curie")
        self.assertEqual(slugify(""), "")

    def test_slugs_unicos_en_un_premio(self):
        prize = {"id": "x", "asignaciones": [{"laureado_id": "1", "nombre": "Ana Ruiz"}, {"laureado_id": "2", "nombre": "Ana Ruiz"}]}
        slugs = [s for _, s in assignment_slugs(prize)]
        self.assertEqual(len(set(slugs)), 2)

    def test_generacion_completa_y_validacion(self):
        cat = catalogo()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "docs/metodologia").mkdir(parents=True)
            (root / "docs/metodologia/20-unidades.md").write_text("x", encoding="utf-8")
            res = scaffold(cat, root)
            self.assertEqual(res["escrito"], res["carpetas"])
            build_programa(cat, root)
            build_visual(cat, root)
            for p in cat["premios"]:
                self.assertTrue((root / "premios" / {"phy": "fisica", "chem": "quimica", "med": "medicina", "lit": "literatura", "pea": "paz", "eco": "economia"}[p["categoria"]] / str(p["anio"]) / "README.md").is_file())
            out = build_site(cat, root, root / "dist" / "sitio")
            self.assertTrue((root / "dist/sitio/index.html").is_file())
            self.assertGreater(out["paginas"], 3)
            falta = [e for e in validar(cat, root) if e.startswith(("Falta ficha", "Falta carpeta", "Falta integración"))]
            self.assertEqual(falta, [])

    def test_no_sobrescribe_lo_escrito_a_mano(self):
        cat = catalogo()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = cat["premios"][0]
            slug = assignment_slugs(p)[0][1]
            manual = root / "premios" / {"phy": "fisica", "chem": "quimica", "med": "medicina", "lit": "literatura", "pea": "paz", "eco": "economia"}[p["categoria"]] / str(p["anio"]) / slug / "README.md"
            manual.parent.mkdir(parents=True)
            manual.write_text("TEXTO A MANO", encoding="utf-8")
            res = scaffold(cat, root)
            self.assertEqual(manual.read_text(encoding="utf-8"), "TEXTO A MANO")
            self.assertGreaterEqual(res["conservado"], 1)

    def test_generado_es_idempotente(self):
        cat = catalogo()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            scaffold(cat, root)
            r2 = scaffold(cat, root)
            self.assertEqual(r2["escrito"], 0)

    def test_estado_desarrollado_requiere_20_unidades(self):
        cat = catalogo()
        p = next(x for x in cat["premios"] if x["asignaciones"])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.assertEqual(expediente_state(root, p), "andamiaje")
            scaffold(cat, root)
            base = root / "premios" / {"phy": "fisica", "chem": "quimica", "med": "medicina", "lit": "literatura", "pea": "paz", "eco": "economia"}[p["categoria"]] / str(p["anio"]) / assignment_slugs(p)[0][1]
            for i in range(1, 20):
                (base / f"unidad-{i:02d}.md").write_text("x", encoding="utf-8")
            self.assertEqual(expediente_state(root, p), "andamiaje")
            (base / "unidad-20.md").write_text("x", encoding="utf-8")
            self.assertEqual(expediente_state(root, p), "desarrollado")


class TestTabla(unittest.TestCase):
    def test_edad_se_cuenta_a_10_de_diciembre(self):
        from nobel_program.tabla import edad
        self.assertEqual(edad("1867-11-07", 1903), 36)
        self.assertEqual(edad("1867-11-07", 1911), 44)
        self.assertEqual(edad("1865-12-30", 1907), 41)

    def test_bandera_desde_codigo_iso(self):
        from nobel_program.tabla import bandera, pais
        self.assertEqual(bandera("SE"), "\U0001F1F8\U0001F1EA")
        self.assertTrue(pais("CH").endswith("Suiza"))

class EnlacesGuiaTests(unittest.TestCase):
    def test_la_guia_ajusta_los_enlaces_relativos(self):
        with tempfile.TemporaryDirectory() as d:
            exp = Path(d)
            (exp / "unidad-01.md").write_text(
                "# Unidad 1\n\n**Actividad:** lee la [bio](../../x.md), la [otra](unidad-02.md), "
                "la [web](https://example.org) y [aquí](#a).\n", encoding="utf-8")
            texto = guia(exp, "Prueba")
        for esperado in ("](../../../x.md)", "](../unidad-02.md)", "](https://example.org)", "](#a)"):
            self.assertIn(esperado, texto)


if __name__ == "__main__":
    unittest.main()


class BiografiasTests(unittest.TestCase):
    def test_palabras_ignora_tablas_enlaces_y_fuentes(self):
        from nobel_program.biografias import palabras
        t = "<!-- x -->\n# Título\n\nUno dos [tres](http://a.b/c) cuatro.\n\n| a | b |\n|---|---|\n| cinco | seis |\n\n## Fuentes\n\nsiete ocho"
        self.assertEqual(palabras(t), 5)

    def test_estados_de_biografia(self):
        from nobel_program.biografias import build_biografias, estado_bio, PALABRAS_MIN
        cat = catalogo()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "data/catalog").mkdir(parents=True)
            res = build_biografias(cat, root)
            self.assertEqual(res["biografias"], res["escrito"])
            from nobel_program.catalog import bio_map
            b = next(iter(bio_map(cat).values()))
            ruta = root / b["ruta"]
            self.assertEqual(estado_bio(ruta)[0], "pendiente")
            ruta.write_text("# corta\n\n" + "palabra " * 10, encoding="utf-8")
            self.assertEqual(estado_bio(ruta)[0], "corta")
            ruta.write_text("# larga\n\n" + "palabra " * PALABRAS_MIN, encoding="utf-8")
            self.assertEqual(estado_bio(ruta)[0], "redactada")
            r2 = build_biografias(cat, root)          # no pisa lo redactado
            self.assertEqual(r2["conservado"], 1)
            self.assertIn("palabra palabra", ruta.read_text(encoding="utf-8"))

    def test_validar_exige_enlace_de_vuelta(self):
        from nobel_program.biografias import build_biografias
        from nobel_program.visual import build_visual
        cat = catalogo()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "data/catalog").mkdir(parents=True)
            build_visual(cat, root)
            scaffold(cat, root)
            build_biografias(cat, root)
            build_programa(cat, root)
            self.assertEqual([e for e in validar(cat, root) if e.startswith(("Falta biograf", "Biografía con")) or "no enlaza" in e], [])
            ficha = next(p for p in (root / "premios").rglob("README.md") if p.parent.parent.parent.parent.name == "premios")
            ficha.write_text(ficha.read_text(encoding="utf-8").replace("biografias/", "x/"), encoding="utf-8")
            self.assertTrue(any("no enlaza a su biografía" in e for e in validar(cat, root)))

    def test_figuras_svg_acotadas_al_ancho(self):
        import re
        from nobel_program.catalog import bio_map
        from nobel_program.visual import fig_bio, mapa_20_unidades, matriz, ruta
        cat = catalogo()
        for b in bio_map(cat).values():
            self.assertIn('viewBox="0 0 900 ', fig_bio(b))
        self.assertIn('viewBox="0 0 900 ', mapa_20_unidades())
        self.assertIn('viewBox="0 0 900 ', ruta())
        with tempfile.TemporaryDirectory() as d:
            w = int(re.search(r'viewBox="0 0 (\d+) ', matriz(cat, Path(d))).group(1))
            self.assertLessEqual(w, 900)


class DocsTests(unittest.TestCase):
    def test_aplicar_docs_es_idempotente(self):
        from nobel_program import docs_estandar as de
        cat = catalogo()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "docs").mkdir()
            (root / "docs" / "GLOSARIO.md").write_text("# 📖 Glosario\n\n[a](x.md) · [b](y.md)\n\n## Uno\n\ntexto\n\n## Dos\n\notro\n", encoding="utf-8")
            de.aplicar_docs(cat, root)
            primero = (root / "docs" / "GLOSARIO.md").read_text(encoding="utf-8")
            for _ in range(3):
                de.aplicar_docs(cat, root)
            self.assertEqual((root / "docs" / "GLOSARIO.md").read_text(encoding="utf-8"), primero)
            self.assertEqual(primero.count("cabecera:inicio"), 1)
            self.assertIn("# 📖 Glosario", primero)
            self.assertEqual(primero.count("texto"), 1)


class TestRecursos(unittest.TestCase):
    def test_recursos_generados_son_idempotentes_y_respetan_lo_manual(self):
        import json, tempfile, shutil
        from pathlib import Path
        from nobel_program.recursos import build_recursos, MARCA
        raiz = Path(__file__).resolve().parents[1]
        cat = json.loads((raiz / "data/catalog/catalogo.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            exp = d / "premios/fisica/1901/wilhelm-conrad-rontgen"
            shutil.copytree(raiz / "premios/fisica/1901/wilhelm-conrad-rontgen", exp)
            for f in list(exp.glob("material_integral.md")) + list(exp.glob("evaluaciones/*")):
                f.unlink()
            r1 = build_recursos(cat, d)
            self.assertGreaterEqual(r1["escritos"], 2)
            texto = (exp / "material_integral.md").read_text(encoding="utf-8")
            self.assertIn(MARCA, texto)
            self.assertIn("## Bibliografía y claves de cita", texto)
            self.assertEqual(build_recursos(cat, d)["escritos"], 0)
            (exp / "material_integral.md").write_text("# a mano\n", encoding="utf-8")
            build_recursos(cat, d)
            self.assertEqual((exp / "material_integral.md").read_text(encoding="utf-8"), "# a mano\n")
