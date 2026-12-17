"""Crea la estructura de carpetas premios/<disciplina>/<año>/<laureado>/.

Solo genera fichas informativas con datos oficiales y el mapa de las 20
unidades. NUNCA fabrica lecciones: el contenido pedagógico se escribe
aparte, con fuentes. Los archivos creados a mano (sin la marca
``MARCA``) no se sobrescriben jamás.
"""
from __future__ import annotations
from pathlib import Path
from .catalog import CATEGORY_NAMES, UNIDADES, assignment_slugs, prize_dir, expediente_state, DIRS, bio_map

MARCA = "<!-- generado:nobel-scaffold -->"
REPO = "https://github.com/vladimiracunadev-create/nobel-knowledge-program"

ENFOQUE = {
    "phy": "modelos, ecuaciones, instrumentos y réplica experimental",
    "chem": "reacciones, estructuras, síntesis y reproducibilidad",
    "med": "estudios biológicos, ensayos y evaluación clínica",
    "lit": "lectura crítica en lengua original, análisis textual y recepción",
    "pea": "documentos históricos, actuaciones y resultados comprobables",
    "eco": "modelos formales, evidencia empírica y límites de identificación",
}
EMOJI = {"phy": "⚛️", "chem": "🧪", "med": "🧬", "lit": "📖", "pea": "🕊️", "eco": "📈"}


def _escribir(path: Path, texto: str) -> str:
    """Escribe solo si no existe o si fue generado antes. Devuelve el resultado."""
    if path.exists():
        if MARCA not in path.read_text(encoding="utf-8"):
            return "conservado"
    path.parent.mkdir(parents=True, exist_ok=True)
    nuevo = texto if texto.endswith("\n") else texto + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == nuevo:
        return "igual"
    path.write_text(nuevo, encoding="utf-8")
    return "escrito"


def _fecha(valor):
    return valor or "—"


def ficha_laureado(prize, asign, slug, laureados, root_rel="../../../../", bio=None):
    cat = prize["categoria"]
    lid = asign.get("laureado_id")
    info = laureados.get(lid or "", {})
    nombre = asign.get("nombre") or f"Laureado {lid}"
    porcion = asign.get("porcion") or "—"
    motiv = asign.get("motivacion") or prize.get("motivacion_general") or "—"
    otros = [(a, s) for a, s in assignment_slugs(prize) if s != slug]
    comp = "\n".join(f"- [{a.get('nombre') or s}](../{s}/README.md)" for a, s in otros) or "- Premio no compartido."
    filas = "\n".join(f"| {i:02d} | {t} | {d} | ⬜ pendiente |" for i, (t, d) in enumerate(UNIDADES, 1))
    bio_md = ""
    if bio:
        bio_md = f"""## 📖 Biografía y línea de vida

[Lee la biografía completa de {nombre}]({root_rel}{bio['ruta']}): su vida, su obra y el contexto del premio. Conviene leerla **antes** de estudiar este expediente.

![Línea de vida de {nombre}]({root_rel}assets/diagramas/biografias/{bio['slug']}.svg)

**Cómo leer el diagrama:** el eje es el tiempo; los círculos de color marcan los premios Nobel y la edad con que se recibieron. Sirve para ubicar el premio dentro de la vida y de la época.

"""
    return f"""{MARCA}
# {EMOJI[cat]} {CATEGORY_NAMES[cat]} {prize['anio']} — {nombre}

> **Estado pedagógico: ⬜ NO INICIADO.** Esta carpeta es un espacio listo para el expediente de 20 unidades. Los datos de abajo son la ficha oficial; **no es una explicación profunda** hasta que las unidades existan y pasen revisión.

[🏠 Inicio]({root_rel}README.md) · [📅 Año {prize['anio']}]({root_rel}programa/anios/{prize['anio']}.md) · [🏅 Premio {prize['anio']}](../README.md) · [🗂️ {CATEGORY_NAMES[cat]}]({root_rel}premios/{DIRS[cat]}/README.md)

{bio_md}## Ficha oficial

| Dato | Valor |
|---|---|
| Galardonado | {nombre} |
| Tipo | {info.get('tipo', 'desconocido')} |
| Nacimiento / fallecimiento | {_fecha(info.get('nacimiento'))} / {_fecha(info.get('fallecimiento'))} |
| Premio | {CATEGORY_NAMES[cat]} {prize['anio']} (`{prize['id']}`) |
| Porción del premio | {porcion} |
| Fuente oficial del premio | <{prize['fuente']}> |
| Fuente oficial del laureado | <{info.get('fuente') or '—'}> |

**Motivación oficial** (texto original en inglés, tal como lo publica la Fundación Nobel):

> {motiv}

## Con quién compartió el premio

{comp}

## Mapa de las 20 unidades

![Mapa de las 20 unidades]({root_rel}assets/diagramas/mapa-20-unidades.svg)

**Cómo leer el diagrama:** las 20 unidades se agrupan en cinco etapas (situar, comprender, explicar, evaluar, integrar); se estudian en orden, y la tabla de abajo muestra cuáles están escritas.

Enfoque de esta disciplina: **{ENFOQUE[cat]}**. Cada unidad sigue [la metodología de 20 unidades]({root_rel}docs/metodologia/20-unidades.md) y se escribe como `unidad-NN.md` dentro de esta carpeta.

| # | Unidad | Qué debe resolver | Estado |
|---:|---|---|---|
{filas}

## Cómo desarrollar este expediente

1. Copia la [plantilla editorial]({root_rel}docs/plantillas/expediente.md) y registra fuentes primarias y secundarias reales.
2. Escribe las unidades en orden, con explicación, ejemplo, actividad y evidencia (referencia: [expediente Einstein 1921]({root_rel}premios/fisica/1921/einstein/README.md)).
3. Cada afirmación factual lleva una fuente trazable; lo que no se pueda verificar se marca como pendiente, nunca se inventa.
4. Al terminar las 20 unidades ejecuta `python scripts/nobel.py check`: el estado pasa a **desarrollado** y las matrices se actualizan solas.
5. Enlaza el expediente en la [síntesis del año {prize['anio']}]({root_rel}programa/anios/{prize['anio']}.md).

Datos: NobelPrize.org API 2.1 (CC0). Proyecto independiente, sin afiliación con la Fundación Nobel. [Ver marcas y descargos]({root_rel}TRADEMARKS.md).
"""


def ficha_premio(prize, laureados, anios):
    cat = prize["categoria"]
    y = prize["anio"]
    slugs = assignment_slugs(prize)
    estado = {"sin_laureados": "⚪ sin laureados en el registro oficial", "andamiaje": "⬜ andamiaje (carpetas listas)", "desarrollado": "✅ desarrollado"}
    if slugs:
        filas = []
        for a, s in slugs:
            info = laureados.get(a.get("laureado_id") or "", {})
            filas.append(f"| [{a.get('nombre') or s}]({s}/README.md) | {info.get('tipo', '—')} | {a.get('porcion') or '—'} | {a.get('motivacion') or '—'} |")
        tabla = "| Galardonado | Tipo | Porción | Motivación oficial (inglés) |\n|---|---|---|---|\n" + "\n".join(filas)
    else:
        tabla = ("El registro oficial de NobelPrize.org **no lista galardonados** para esta edición (premio no concedido o reservado). "
                 f"Consulta la [ficha oficial]({prize['fuente']}) para el motivo. Este caso también se estudia: ver [Años sin galardonados](../../../programa/conexiones/sin-galardonados.md).")
    prev_y = next((n for n in (y - 1, y - 2, y - 3, y - 4) if n in anios.get(cat, ())), None)
    next_y = next((n for n in (y + 1, y + 2, y + 3, y + 4) if n in anios.get(cat, ())), None)
    nav = " · ".join(filter(None, [f"[← {prev_y}](../{prev_y}/README.md)" if prev_y else "", f"[{next_y} →](../{next_y}/README.md)" if next_y else ""]))
    return f"""{MARCA}
# {EMOJI[cat]} Premio Nobel de {CATEGORY_NAMES[cat]} {y}

[🏠 Inicio](../../../README.md) · [📅 Integración del año {y}](../../../programa/anios/{y}.md) · [🗂️ Todos los premios de {CATEGORY_NAMES[cat]}](../README.md){(' · ' + nav) if nav else ''}

**Estado del expediente:** {estado[expediente_state_placeholder(prize)]}
**Fuente oficial:** <{prize['fuente']}>
**Identificador:** `{prize['id']}`

{tabla}

> Esta ficha reúne datos oficiales. El estudio profundo vive en la carpeta de cada galardonado, con su mapa de 20 unidades.
"""


def expediente_state_placeholder(prize):
    return prize.get("_estado", "andamiaje")


def _indice_disciplina(cat, premios):
    filas = []
    for p in premios:
        nombres = ", ".join(a.get("nombre") or "?" for a in p["asignaciones"]) or "_sin galardonados en el registro oficial_"
        filas.append(f"| [{p['anio']}]({p['anio']}/README.md) | {nombres} | {ESTADO_ICONO[p['_estado']]} |")
    return "| Año | Galardonados | Expediente |\n|---:|---|:---:|\n" + "\n".join(filas)


ESTADO_ICONO = {"sin_laureados": "⚪", "andamiaje": "⬜", "desarrollado": "✅"}
INI, FIN = "<!-- indice:inicio -->", "<!-- indice:fin -->"


def _reemplazar_bloque(path: Path, contenido: str, titulo_si_nuevo: str):
    bloque = f"{INI}\n{contenido}\n{FIN}"
    if path.exists():
        texto = path.read_text(encoding="utf-8")
        if INI in texto and FIN in texto:
            a, b = texto.index(INI), texto.index(FIN) + len(FIN)
            nuevo = texto[:a] + bloque + texto[b:]
        else:
            nuevo = texto.rstrip() + "\n\n## Índice de premios\n\n" + bloque + "\n"
    else:
        nuevo = titulo_si_nuevo + "\n\n" + bloque + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != nuevo:
        path.write_text(nuevo, encoding="utf-8")


def scaffold(catalog, root: Path) -> dict:
    root = Path(root)
    laureados = {l["id"]: l for l in catalog["laureados"]}
    por_cat = {}
    for p in catalog["premios"]:
        p["_estado"] = expediente_state(root, p)
        por_cat.setdefault(p["categoria"], []).append(p)
    anios = {c: {p["anio"] for p in ps} for c, ps in por_cat.items()}
    bios = bio_map(catalog)
    cuenta = {"escrito": 0, "igual": 0, "conservado": 0}
    carpetas = 0
    for p in catalog["premios"]:
        base = root / prize_dir(p)
        cuenta[_escribir(base / "README.md", ficha_premio(p, laureados, anios))] += 1
        carpetas += 1
        for a, slug in assignment_slugs(p):
            cuenta[_escribir(base / slug / "README.md", ficha_laureado(p, a, slug, laureados, bio=bios.get(a.get("laureado_id"))))] += 1
            carpetas += 1
    for cat, ps in por_cat.items():
        ps.sort(key=lambda x: x["anio"])
        _reemplazar_bloque(root / "premios" / DIRS[cat] / "README.md", _indice_disciplina(cat, ps), f"# Premios Nobel — {CATEGORY_NAMES[cat]}")
    for p in catalog["premios"]:
        p.pop("_estado", None)
    return {"carpetas": carpetas, **{k: v for k, v in cuenta.items()}}
