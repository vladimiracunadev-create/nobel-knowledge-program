"""Genera el programa de integración por año, década y conexiones.

Todo se deriva del catálogo oficial. Las páginas incluyen preguntas y tareas
de investigación; no afirman hechos históricos que el catálogo no contiene.
"""
from __future__ import annotations
from collections import defaultdict
from pathlib import Path
from .catalog import CATEGORY_NAMES, CATEGORIES, DIRS, assignment_slugs, prize_dir, expediente_state
from .scaffold import EMOJI, ESTADO_ICONO

NAV = "[🏠 Inicio](../../README.md) · [📅 Programa](../README.md) · [🗓️ Años](README.md) · [🗂️ Décadas](../decadas/README.md) · [🔗 Conexiones](../conexiones/README.md)"
CAB = "<!-- generado:nobel-programa -->"


def _w(path: Path, texto: str):
    """Escribe solo si el archivo no existe o fue generado antes (lleva la marca)."""
    if path.exists() and CAB not in path.read_text(encoding="utf-8"):
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    texto = texto if texto.endswith("\n") else texto + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != texto:
        path.write_text(texto, encoding="utf-8")


def decada(y):
    return f"{y // 10 * 10}s"


def _por_anio(catalog):
    d = defaultdict(list)
    for p in catalog["premios"]:
        d[p["anio"]].append(p)
    for v in d.values():
        v.sort(key=lambda p: CATEGORIES.index(p["categoria"]))
    return dict(sorted(d.items()))


def _preguntas(anio, premios):
    cats = [p["categoria"] for p in premios if p["asignaciones"]]
    q = [
        f"**Contexto compartido.** ¿Qué hechos políticos, económicos y científicos rodean a {anio}? Anota al menos tres, cada uno con su fuente.",
        "**Rezago.** Para cada premio, ¿en qué año se hizo el trabajo reconocido y cuántos años pasaron hasta el Nobel? ¿Qué explica el intervalo?",
    ]
    if len(cats) >= 2:
        pares = [f"{CATEGORY_NAMES[a]} y {CATEGORY_NAMES[b]}" for i, a in enumerate(cats) for b in cats[i + 1:i + 2]]
        q.append("**Diálogo entre disciplinas.** ¿Qué comparten o en qué chocan " + "; ".join(pares) + f" en {anio}? Busca instituciones, personas, países o ideas comunes.")
    q.append("**Geografía y redes.** ¿Dónde trabajaban los galardonados y con quién? Dibuja la red de colaboración, maestros y rivales.")
    if any(not p["asignaciones"] for p in premios):
        q.append("**Ausencias.** ¿Qué edición no tuvo galardonados este año y por qué? Contrasta la ficha oficial con bibliografía histórica.")
    q.append("**Lectura crítica.** ¿Qué trabajo importante de este año **no** fue premiado? ¿Qué sesgos de época, género, región o disciplina muestra el conjunto?")
    return "\n".join(f"{i}. {t}" for i, t in enumerate(q, 1))


def pagina_anio(anio, premios, anios):
    laur = sum(len(p["asignaciones"]) for p in premios)
    filas, desarrollados = [], 0
    for p in premios:
        est = p["_estado"]
        desarrollados += est == "desarrollado"
        nombres = ", ".join(f"[{a.get('nombre') or s}](../../{prize_dir(p)}/{s}/README.md)" for a, s in assignment_slugs(p)) or "_sin galardonados en el registro oficial_"
        filas.append(f"| {EMOJI[p['categoria']]} [{CATEGORY_NAMES[p['categoria']]}](../../{prize_dir(p)}/README.md) | {nombres} | {ESTADO_ICONO[est]} |")
    ks = sorted(anios)
    i = ks.index(anio)
    nav = " · ".join(filter(None, [f"[← {ks[i - 1]}]({ks[i - 1]}.md)" if i else "", f"[{ks[i + 1]} →]({ks[i + 1]}.md)" if i < len(ks) - 1 else ""]))
    n = len(premios)
    return f"""{CAB}
# 📅 Integración del año {anio}

{NAV}{(chr(10) + chr(10) + nav) if nav else ''}

**{n} premios registrados · {laur} asignaciones · {desarrollados}/{sum(1 for p in premios if p['asignaciones'])} expedientes desarrollados** · Década: [{decada(anio)}](../decadas/{decada(anio)}.md)

## Premios del año

![Premios Nobel de {anio}](../../assets/diagramas/anios/{anio}.svg)

**Cómo leer el diagrama:** cada fila es una disciplina (color) con sus galardonados; gris indica que el registro oficial no lista galardonados.

| Disciplina | Galardonados | Expediente |
|---|---|:---:|
{chr(10).join(filas)}

Leyenda: ✅ desarrollado (20 unidades) · ⬜ andamiaje listo · ⚪ sin galardonados en el registro oficial.

## Preguntas de integración

Se responden **después** de estudiar los expedientes del año y sirven para unir las disciplinas en una sola historia.

{_preguntas(anio, premios)}

## Tareas de la síntesis del año

| Tarea | Evidencia esperada | Estado |
|---|---|:---:|
| Línea de tiempo del año | Hechos mundiales y científicos, con fuente | ⬜ |
| Expedientes de los premios | Las 20 unidades de cada galardonado | {'✅' if desarrollados and desarrollados == sum(1 for p in premios if p['asignaciones']) else '⬜'} |
| Mapa de conexiones entre premios | Diagrama + texto que lo interpreta | ⬜ |
| Síntesis transversal | Ensayo de 1 000–2 000 palabras con citas | ⬜ |
| Evaluación integradora | Preguntas que cruzan disciplinas y rúbrica | ⬜ |

## Síntesis del año {anio}

_Pendiente. Se redacta cuando existan los expedientes; no se rellena con texto genérico._
"""


def pagina_decada(dec, anios_dec, por_anio):
    cuenta = defaultdict(int)
    total = laur = 0
    for y in anios_dec:
        for p in por_anio[y]:
            if p["asignaciones"]:
                cuenta[p["categoria"]] += 1
                total += 1
                laur += len(p["asignaciones"])
    filas = "\n".join(f"| {EMOJI[c]} {CATEGORY_NAMES[c]} | {cuenta[c]} |" for c in CATEGORIES if cuenta[c])
    anios = " · ".join(f"[{y}](../anios/{y}.md)" for y in anios_dec)
    sin = sum(1 for y in anios_dec for p in por_anio[y] if not p["asignaciones"])
    return f"""{CAB}
# 🗂️ Década de {dec}

[🏠 Inicio](../../README.md) · [📅 Programa](../README.md) · [🗂️ Décadas](README.md)

**{total} premios con galardonados · {laur} asignaciones · {sin} ediciones sin galardonados**

![Premios de la década de {dec}](../../assets/diagramas/decadas/{dec}.svg)

**Cómo leer el diagrama:** cada barra cuenta los premios otorgados en esa disciplina durante la década; compara cuáles disciplinas dominan y cuáles aparecen más tarde (Economía, desde 1969).

## Años

{anios}

## Premios por disciplina

| Disciplina | Premios otorgados |
|---|---:|
{filas}

## Preguntas de la década

1. ¿Qué cambió en el modo de hacer ciencia, literatura o diplomacia entre el primer y el último año de la década?
2. ¿Qué instituciones y países concentran los premios y por qué?
3. ¿Qué eventos históricos de la década alteraron quién pudo investigar, publicar o recibir un premio?
"""


def _indices(por_anio):
    anios = sorted(por_anio)
    decs = defaultdict(list)
    for y in anios:
        decs[decada(y)].append(y)
    return decs


def conexiones(catalog):
    por_laur = defaultdict(list)
    for p in catalog["premios"]:
        for a in p["asignaciones"]:
            por_laur[a["laureado_id"]].append((p, a))
    mult = {k: v for k, v in por_laur.items() if len(v) > 1}
    nom = {l["id"]: l for l in catalog["laureados"]}
    filas = []
    for k, v in sorted(mult.items(), key=lambda kv: kv[1][0][0]["anio"]):
        prem = " · ".join(f"[{p['anio']} {CATEGORY_NAMES[p['categoria']]}](../../{prize_dir(p)}/README.md)" for p, _ in v)
        filas.append(f"| {nom[k]['nombre']} | {nom[k]['tipo']} | {len(v)} | {prem} |")
    multiples = f"""{CAB}
# 🔁 Galardonados con más de un Nobel

[🏠 Inicio](../../README.md) · [📅 Programa](../README.md) · [🔗 Conexiones](README.md)

{len(mult)} personas u organizaciones aparecen en más de una edición del registro oficial. Estudiar sus casos permite comparar trayectorias y criterios del jurado.

| Galardonado | Tipo | Premios | Ediciones |
|---|---|---:|---|
{chr(10).join(filas)}
"""
    orgs = [l for l in catalog["laureados"] if l["tipo"] == "organizacion"]
    filas = []
    for l in sorted(orgs, key=lambda l: l["nombre"] or ""):
        ps = [p for p in catalog["premios"] for a in p["asignaciones"] if a["laureado_id"] == l["id"]]
        ed = " · ".join(f"[{p['anio']} {CATEGORY_NAMES[p['categoria']]}](../../{prize_dir(p)}/README.md)" for p in ps)
        filas.append(f"| {l['nombre']} | {ed} |")
    organizaciones = f"""{CAB}
# 🏛️ Organizaciones galardonadas

[🏠 Inicio](../../README.md) · [📅 Programa](../README.md) · [🔗 Conexiones](README.md)

{len(orgs)} organizaciones han recibido el Nobel. Su estudio exige otro enfoque: mandato, financiamiento, resultados verificables y críticas.

| Organización | Ediciones |
|---|---|
{chr(10).join(filas)}
"""
    vacios = [p for p in catalog["premios"] if not p["asignaciones"]]
    filas = "\n".join(f"| [{p['anio']}](../anios/{p['anio']}.md) | {CATEGORY_NAMES[p['categoria']]} | [ficha local](../../{prize_dir(p)}/README.md) · [oficial]({p['fuente']}) |" for p in sorted(vacios, key=lambda p: (p["anio"], CATEGORIES.index(p["categoria"]))))
    sin = f"""{CAB}
# ⚪ Ediciones sin galardonados en el registro oficial

[🏠 Inicio](../../README.md) · [📅 Programa](../README.md) · [🔗 Conexiones](README.md)

{len(vacios)} ediciones figuran en el registro oficial sin galardonados (premio no concedido o reservado). Cada una se estudia: qué estaba ocurriendo, qué dice el reglamento y qué trabajos quedaron sin reconocer.

| Año | Disciplina | Fichas |
|---:|---|---|
{filas}
"""
    indice = f"""{CAB}
# 🔗 Conexiones

[🏠 Inicio](../../README.md) · [📅 Programa](../README.md)

- [🔁 Galardonados con más de un Nobel]({'multiples-nobel.md'}) ({len(mult)})
- [🏛️ Organizaciones galardonadas](organizaciones.md) ({len(orgs)})
- [⚪ Ediciones sin galardonados](sin-galardonados.md) ({len(vacios)})
"""
    return {"README.md": indice, "multiples-nobel.md": multiples, "organizaciones.md": organizaciones, "sin-galardonados.md": sin}


def build_programa(catalog, root: Path) -> dict:
    root = Path(root)
    for p in catalog["premios"]:
        p["_estado"] = expediente_state(root, p)
    por_anio = _por_anio(catalog)
    anios = sorted(por_anio)
    base = root / "programa"
    for y in anios:
        _w(base / "anios" / f"{y}.md", pagina_anio(y, por_anio[y], anios))
    decs = _indices(por_anio)
    filas_a = []
    for dec, ys in decs.items():
        _w(base / "decadas" / f"{dec}.md", pagina_decada(dec, ys, por_anio))
        filas_a.append(f"- **{dec}:** " + " · ".join(f"[{y}]({y}.md)" for y in ys))
    _w(base / "anios" / "README.md", f"{CAB}\n# 🗓️ Integración por año (1901–{anios[-1]})\n\n[🏠 Inicio](../../README.md) · [📅 Programa](../README.md)\n\n" + "\n".join(filas_a))
    filas_d = [f"- [{d}]({d}.md) — {ys[0]}–{ys[-1]}" for d, ys in decs.items()]
    _w(base / "decadas" / "README.md", f"{CAB}\n# 🗂️ Décadas\n\n[🏠 Inicio](../../README.md) · [📅 Programa](../README.md)\n\n" + "\n".join(filas_d))
    for nombre, texto in conexiones(catalog).items():
        _w(base / "conexiones" / nombre, texto)
    n_ok = sum(1 for p in catalog["premios"] if p["_estado"] == "desarrollado")
    for p in catalog["premios"]:
        p.pop("_estado", None)
    return {"anios": len(anios), "decadas": len(decs), "expedientes_desarrollados": n_ok}
