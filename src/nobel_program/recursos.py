"""Recursos derivados de las 20 unidades de cada expediente desarrollado.

Genera, sin inventar contenido nuevo:
- ``material_integral.md``: las 20 unidades en un solo archivo + índice de fuentes + puntos pendientes.
- ``evaluaciones/guia_y_rubrica.md``: diagnóstico, criterios de evidencia por unidad, rúbrica y autoevaluación.
- bloque de recursos en el ``README.md`` del expediente (entre marcas).
- ``docs/PENDIENTES.md``: cartera de verificación (marcas ⚠️) de biografías y expedientes.

Nunca sobrescribe un archivo sin la marca ``generado:nobel-recursos``.
"""
from __future__ import annotations
import re
from pathlib import Path
from .catalog import assignment_slugs, prize_dir, bio_map

MARCA = "<!-- generado:nobel-recursos -->"
R_INI, R_FIN = "<!-- recursos:inicio -->", "<!-- recursos:fin -->"
AVISO = "⚠️"


def _unidades(carpeta: Path):
    return sorted(carpeta.glob("unidad-??.md"))


def _titulo(texto: str) -> str:
    m = re.search(r"^## (Unidad \d\d[^\n]*)$", texto, re.M)
    return m.group(1) if m else ""


def _cuerpo(texto: str) -> str:
    """Contenido de la unidad: desde el título `## Unidad` hasta el cierre `---` final."""
    m = re.search(r"^## Unidad \d\d[^\n]*\n", texto, re.M)
    t = texto[m.end():] if m else texto
    corte = t.rfind("\n---")
    if corte != -1:
        t = t[:corte]
    return t.strip()


def _campo(texto: str, marca: str, hasta: tuple[str, ...]) -> str:
    m = re.search(re.escape(marca) + r"\s*(.*?)(?=" + "|".join(re.escape(h) for h in hasta) + r"|\n\n|\n---|\Z)", texto, re.S)
    return " ".join(m.group(1).split()) if m else ""


def _pendientes(texto: str) -> list[str]:
    out = []
    for parrafo in re.split(r"\n\s*\n", texto):
        if AVISO not in parrafo:
            continue
        p = " ".join(parrafo.split())
        for frag in re.split(r"(?<=[.;])\s+", p):
            if AVISO in frag:
                out.append(frag if len(frag) <= 320 else frag[:317] + "…")
    return out


def _escribir(path: Path, texto: str) -> bool:
    if path.exists() and MARCA not in path.read_text(encoding="utf-8"):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == texto:
        return False
    path.write_text(texto, encoding="utf-8")
    return True


def material_integral(carpeta: Path, nombre: str) -> str:
    partes, fuentes, pend = [], [], []
    for u in _unidades(carpeta):
        t = u.read_text(encoding="utf-8")
        tit = _titulo(t)
        partes.append(f"## {tit}\n\n{_cuerpo(t)}\n")
        f = _campo(t, "**Fuentes:**", ())
        if f:
            fuentes.append(f"- **{tit.split(' — ')[0]}** — {f}")
        for p in _pendientes(_cuerpo(t)):
            pend.append(f"- **{tit.split(' — ')[0]}** — {p}")
    return (f"{MARCA}\n# {nombre}: material integral\n\n"
            "> Compilación **automática** de las 20 unidades (mismo texto, en un solo archivo, para leer de corrido o imprimir), "
            "con el índice de fuentes por unidad y la lista de puntos que siguen **pendientes de verificación**. "
            "No añade contenido nuevo; si una unidad cambia, se regenera con `nobel build-recursos`.\n\n"
            "[Volver al índice del expediente](README.md) · [Guía de evaluación](evaluaciones/guia_y_rubrica.md)\n\n---\n\n"
            + "\n".join(partes)
            + "\n## Bibliografía y claves de cita\n\nFuentes que cada unidad declara (los detalles y límites están en cada unidad):\n\n"
            + "\n".join(fuentes)
            + "\n\n## Puntos pendientes de verificación\n\n"
            + ("\n".join(pend) if pend else "Ninguno marcado.") + "\n")


def _un_nivel_abajo(texto: str) -> str:
    """Ajusta los enlaces relativos de una unidad al copiarlos a ``evaluaciones/``."""
    return re.sub(r"\]\((?!#|[a-z][a-z0-9+.-]*:|/)", "](../", texto)


def guia(carpeta: Path, nombre: str) -> str:
    preguntas, criterios = {}, []
    for u in _unidades(carpeta):
        t = _un_nivel_abajo(u.read_text(encoding="utf-8"))
        n = int(u.stem[-2:])
        tit = _titulo(t)
        q = _campo(t, "**Pregunta:**", ("**Actividad:**", "**Evidencia:**", "**Fuentes:**"))
        ev = _campo(t, "**Evidencia:**", ("**Fuentes:**",))
        act = _campo(t, "**Actividad:**", ("**Evidencia:**", "**Fuentes:**"))
        preguntas[n] = q
        criterios.append(f"### {tit}\n\n" + (f"- **Pregunta:** {q}\n" if q else "") + (f"- **Actividad:** {act}\n" if act else "") + (f"- **Qué debe mostrar la respuesta (evidencia):** {ev}\n" if ev else ""))
    diag = "\n".join(f"{i}. {preguntas[n]}" for i, n in enumerate([n for n in (1, 5, 9, 14, 15) if preguntas.get(n)], 1))
    return (f"{MARCA}\n# Guía de evaluación y rúbrica — {nombre}\n\n"
            "> Derivada **de las propias unidades**: las preguntas, las actividades y el criterio de evidencia que cada unidad declara. "
            "No contiene claves de respuesta externas ni ha sido revisada por especialistas; úsala como punto de partida y ajusta el nivel.\n\n"
            "[Volver al índice del expediente](../README.md) · [Material integral](../material_integral.md)\n\n"
            "## Diagnóstico inicial (sin consultar el material)\n\n" + diag + "\n\n"
            "## Criterios de evidencia por unidad\n\n" + "\n".join(criterios) + "\n"
            "## Rúbrica de proyecto final (0–4 por dimensión)\n\n"
            "| Dimensión | 0–1 (insuficiente) | 2 (básico) | 3 (sólido) | 4 (excelente) |\n|---|---|---|---|---|\n"
            "| Precisión conceptual | Errores de fondo | Idea general correcta, sin mecanismo | Mecanismo correcto con un matiz débil | Mecanismo, supuestos y límites correctos |\n"
            "| Uso de evidencia y fuentes | Sin fuentes | Fuentes sin indicar qué respaldan | Cada afirmación clave tiene fuente | Distingue fuente primaria, secundaria y análisis propio |\n"
            "| Fechas y atribución | Mezcla trabajo, premio y ceremonia | Distingue dos de tres | Distingue las tres fechas | Además, atribuye con cautela cuando las fuentes discrepan |\n"
            "| Límites y debates | No los menciona | Menciona uno sin fuente | Explica límites con fuente | Contrasta interpretaciones y marca lo no verificado |\n"
            "| Comunicación | Confusa | Comprensible | Clara y ordenada | Clara, concisa y adaptada al público |\n\n"
            "## Autoevaluación final\n\n"
            "- [ ] Puedo explicar el problema original sin usar siglas ni jerga.\n"
            "- [ ] Puedo distinguir qué se hizo, cuándo se premió y cuándo fue la ceremonia.\n"
            "- [ ] Puedo nombrar al menos dos límites o debates, con su fuente.\n"
            "- [ ] Puedo decir qué datos de este expediente siguen pendientes de verificación.\n"
            "- [ ] Sé qué conexiones hay con otros premios del mismo año.\n")


def bloque_readme() -> str:
    return (f"{R_INI}\n## 📦 Recursos del expediente\n\n"
            "- [Material integral](material_integral.md): las 20 unidades en un solo archivo, con fuentes y puntos pendientes.\n"
            "- [Guía de evaluación y rúbrica](evaluaciones/guia_y_rubrica.md): diagnóstico, criterios de evidencia y autoevaluación.\n"
            f"{R_FIN}\n")


def _readme(path: Path) -> bool:
    t = path.read_text(encoding="utf-8")
    b = bloque_readme()
    if R_INI in t:
        nuevo = re.sub(re.escape(R_INI) + r".*?" + re.escape(R_FIN) + r"\n?", lambda _: b, t, flags=re.S)
    else:
        nuevo = t.rstrip("\n") + "\n\n" + b
    if nuevo == t:
        return False
    path.write_text(nuevo, encoding="utf-8")
    return True


def build_recursos(catalog, root: Path) -> dict:
    root = Path(root)
    res = {"expedientes": 0, "escritos": 0}
    for p in catalog["premios"]:
        for a, slug in assignment_slugs(p):
            c = root / prize_dir(p) / slug
            if len(_unidades(c)) != 20:
                continue
            nombre = (re.search(r"^# Expediente Nobel ([^\n]+)$", _unidades(c)[0].read_text(encoding="utf-8"), re.M) or [None, slug])[1]
            res["expedientes"] += 1
            if (c / "material_integral.md").exists() and MARCA not in (c / "material_integral.md").read_text(encoding="utf-8"):
                pass  # escrito a mano (piloto): se conserva
            else:
                res["escritos"] += _escribir(c / "material_integral.md", material_integral(c, nombre))
            g = c / "evaluaciones" / "guia_y_rubrica.md"
            if not (g.exists() and MARCA not in g.read_text(encoding="utf-8")):
                res["escritos"] += _escribir(g, guia(c, nombre))
            if (c / "README.md").exists() and (c / "material_integral.md").exists() and R_INI not in (c / "README.md").read_text(encoding="utf-8") and "material_integral.md" in (c / "README.md").read_text(encoding="utf-8"):
                continue  # el piloto ya enlaza sus recursos a mano
            if (c / "README.md").exists():
                res["escritos"] += _readme(c / "README.md")
    res["pendientes"] = build_pendientes(catalog, root)
    return res


def build_pendientes(catalog, root: Path) -> int:
    """Cartera de verificación: cuenta marcas ⚠️ en biografías redactadas y expedientes desarrollados."""
    root = Path(root)
    filas, total = [], 0
    for b in sorted(bio_map(catalog).values(), key=lambda b: (b["premios"][0]["anio"], int(b["id"]))):
        ruta = root / b["ruta"]
        if not ruta.exists() or "<!-- estado:pendiente -->" in ruta.read_text(encoding="utf-8"):
            continue
        p0 = b["premios"][0]
        sl = {x["laureado_id"]: s for x, s in assignment_slugs(p0)}[b["id"]]
        carpeta = root / prize_dir(p0) / sl
        n_bio = ruta.read_text(encoding="utf-8").count(AVISO)
        n_exp = sum(u.read_text(encoding="utf-8").count(AVISO) for u in _unidades(carpeta))
        total += n_bio + n_exp
        filas.append(f"| {p0['anio']} | {b['laureado']['nombre']} | [biografía](../{b['ruta']}) | {n_bio} | [expediente](../{prize_dir(p0)}/{sl}/README.md) | {n_exp} |")
    texto = (f"{MARCA}\n# Cartera de verificación\n\n[🏠 Inicio](../README.md) · [Revisión externa](REVISION_EXTERNA.md) · [Estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md)\n\n"
             "Cada marca `⚠️ pendiente de verificación` es un dato que quien redactó **no pudo confirmar** en una fuente fiable. "
             "Esta tabla las cuenta por biografía y expediente: es la lista de trabajo de quien haga la revisión (propia o externa). "
             f"Total: **{total}** marcas en {len(filas)} galardonados.\n\n"
             "| Año | Galardonado | Biografía | Marcas | Expediente | Marcas |\n|---:|---|---|---:|---|---:|\n" + "\n".join(filas) + "\n")
    _escribir(root / "docs" / "PENDIENTES.md", texto)
    return total
