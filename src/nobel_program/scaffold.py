"""Genera índices informativos a partir de premios VERIFICADOS del catálogo.

No crea unidades ficticias ni modifica expedientes ya escritos.
"""
from pathlib import Path
from .catalog import CATEGORY_NAMES

DIRS = {"phy": "fisica", "chem": "quimica", "med": "medicina", "lit": "literatura", "pea": "paz", "eco": "economia"}


def scaffold(catalog, root: Path) -> dict:
    done = 0
    skipped = 0
    for p in catalog["premios"]:
        target = root / "premios" / DIRS[p["categoria"]] / str(p["anio"]) / "README.md"
        if target.exists():
            skipped += 1
            continue
        laureates = ", ".join(a.get("nombre") or a.get("laureado_id") or "[Sin identificar]" for a in p["asignaciones"]) or "Pendiente de validación de galardonados"
        motivation = p["motivacion_general"] or "; ".join(a.get("motivacion") or "" for a in p["asignaciones"]) or "Motivación pendiente de revisión"
        if p["id"] == "1921-phy":
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("# Nobel de Física 1921\n\n[Expediente didáctico profundo de Albert Einstein](einstein/README.md)\n\n", encoding="utf-8")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"# {CATEGORY_NAMES[p['categoria']]} — Premio Nobel {p['anio']}\n\n**Estado pedagógico: NO INICIADO.** Esta es una ficha de catálogo; no es una explicación profunda del premio.\n\n- **Galardonados (metadata API):** {laureates}\n- **Motivación (API, revisar fuente oficial):** {motivation}\n- **Consulta primaria:** {p['fuente']}\n- **Identificador:** `{p['id']}`\n\nPara desarrollar el expediente usa [`docs/plantillas/expediente.md`](../../../docs/plantillas/expediente.md), con 20 unidades verificadas, actividades y evidencias.\n\n**Nota:** el enlace a plantilla anterior es relativo a la raíz desde tres subdirectorios del índice.\n",encoding="utf-8")
        done += 1
    return {"creados": done, "existentes_sin_modificar": skipped}
