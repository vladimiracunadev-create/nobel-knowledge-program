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


if __name__ == "__main__":
    unittest.main()
