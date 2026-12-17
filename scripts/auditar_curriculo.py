"""Audita integridad formal del expediente piloto. No sustituye revisión académica."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
folder = ROOT / "premios/fisica/1921/einstein"
lessons = sorted(folder.glob("unidad-??.md"))
issues = []
if len(lessons) != 20:
    issues.append(f"Se esperaban 20 unidades; hay {len(lessons)}")
for i in range(1, 21):
    file = folder / f"unidad-{i:02d}.md"
    if not file.exists():
        issues.append(f"No existe {file.name}"); continue
    text = file.read_text(encoding="utf-8")
    if len(text.split()) < 160:
        issues.append(f"Explicación demasiado corta {file.name}")
    for token in ("**Actividad:**", "**Evidencia:**", "**Pregunta"):
        if token not in text and (i not in (19, 20) or token != "**Pregunta"):
            issues.append(f"Falta sección {token} en {file.name}")
for path in [ROOT / "README.md", ROOT / "docs/rutas-por-rol/README.md", ROOT / "docs/metodologia/niveles.md", folder / "evaluaciones/guia_y_rubrica.md"]:
    if not path.is_file():
        issues.append(f"Falta archivo esencial {path}")
if issues:
    print("AUDITORÍA INCOMPLETA:\n" + "\n".join("- "+x for x in issues))
    raise SystemExit(1)
print("Auditoría estructural correcta: 20 unidades + recursos esenciales. Verificación académica pendiente.")
