"""Sitio estático (GitHub Pages): portada, catálogo y una página por año.

Sin frameworks ni JavaScript remoto. Se genera en dist/sitio/.
"""
from __future__ import annotations
import html
import shutil
from collections import defaultdict
from pathlib import Path
from .catalog import CATEGORY_NAMES, CATEGORIES, assignment_slugs, prize_dir, expediente_state
from .visual import COLOR

REPO = "https://github.com/vladimiracunadev-create/nobel-knowledge-program"
BASE = "/nobel-knowledge-program"
E = html.escape

CSS = """:root{--bg:#f8fafc;--fg:#0f172a;--mut:#53657c;--card:#fff;--bd:#d9e2ec;--ac:#3b6fd8}
@media(prefers-color-scheme:dark){:root{--bg:#0b1220;--fg:#f1f5f9;--mut:#94a3b8;--card:#131c2e;--bd:#24324b;--ac:#7aa5ff}}
*{box-sizing:border-box}body{margin:0;font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;background:var(--bg);color:var(--fg)}
a{color:var(--ac)}header.top{position:sticky;top:0;background:var(--card);border-bottom:1px solid var(--bd);z-index:5}
header.top nav{max-width:1180px;margin:auto;padding:10px 20px;display:flex;gap:18px;flex-wrap:wrap;align-items:center}
header.top strong{margin-right:auto}main{max-width:1180px;margin:auto;padding:24px 20px 60px}
.hero img{width:100%;max-width:900px;display:block;margin:auto;height:auto;border-radius:14px}.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:22px 0}
.kpi{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:14px}.kpi b{display:block;font-size:1.9rem}
.card{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:16px;margin:16px 0}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;background:var(--card)}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--bd);vertical-align:top}
th{position:sticky;top:0}input,select{padding:10px;border:1px solid var(--bd);border-radius:8px;background:var(--card);color:var(--fg);margin:4px 6px 4px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px}.grid a{display:block;text-align:center;padding:8px 0;border-radius:8px;background:var(--card);border:1px solid var(--bd);text-decoration:none;font-weight:600}
.dot{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px}.note{border-left:4px solid #c69d25;background:rgba(198,157,37,.12);padding:10px 14px;border-radius:6px}
footer{max-width:1180px;margin:auto;padding:20px;color:var(--mut);font-size:.9rem}tr[hidden]{display:none}.bd{font-size:.8rem;color:var(--mut)}"""

JS = """const q=document.querySelector('#q'),c=document.querySelector('#cat');if(q){const rows=[...document.querySelectorAll('tbody tr')];
function f(){const t=q.value.toLowerCase(),k=c.value;rows.forEach(r=>r.hidden=!(r.dataset.text.includes(t)&&(!k||r.dataset.cat===k)));
document.querySelector('#visible').textContent=rows.filter(r=>!r.hidden).length}q.addEventListener('input',f);c.addEventListener('change',f);f()}"""


def _page(title, body, depth=0, js=False):
    r = "../" * depth
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} · Nobel Knowledge Program</title><meta name="description" content="Exploración pedagógica de cada Premio Nobel desde 1901 en todas las disciplinas."><link rel="stylesheet" href="{r}estilo.css"></head><body>
<header class="top"><nav><strong>🏅 Nobel Knowledge Program</strong><a href="{r}index.html">Inicio</a><a href="{r}catalogo.html">Catálogo</a><a href="{r}anios/index.html">Años</a><a href="{REPO}/tree/main/biografias">Biografías</a><a href="{REPO}">GitHub</a></nav></header>
<main>{body}</main><footer>Datos: NobelPrize.org API 2.1 (CC0). Proyecto educativo independiente, sin afiliación con la Fundación Nobel. Contenido CC BY-NC-SA 4.0 · código MIT.</footer>{'<script>' + JS + '</script>' if js else ''}</body></html>"""


def _nombres(p, link=False):
    return ", ".join(E(a.get("nombre") or "?") for a in p["asignaciones"]) or "<em>sin galardonados en el registro oficial</em>"


def build_site(catalog, root: Path, out: Path) -> dict:
    root, out = Path(root), Path(out)
    (out / "anios").mkdir(parents=True, exist_ok=True)
    (out / "assets").mkdir(exist_ok=True)
    (out / "estilo.css").write_text(CSS, encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    for svg in (root / "assets" / "diagramas").glob("*.svg"):
        shutil.copy(svg, out / "assets" / svg.name)
    prem = catalog["premios"]
    est = {p["id"]: expediente_state(root, p) for p in prem}
    por_anio = defaultdict(list)
    for p in prem:
        por_anio[p["anio"]].append(p)
    anios = sorted(por_anio)
    ok = sum(1 for v in est.values() if v == "desarrollado")
    con = sum(1 for p in prem if p["asignaciones"])
    leyenda = "".join(f'<span class="bd"><i class="dot" style="background:{COLOR[c]}"></i>{E(CATEGORY_NAMES[c])}</span> ' for c in CATEGORIES)
    # --- portada
    cuadro = "".join(f'<a href="anios/{y}.html">{y}</a>' for y in anios)
    body = f"""<section class="hero"><img src="assets/portada.svg" alt="Portada: Nobel Knowledge Program"></section>
<div class="kpis"><div class="kpi"><b>{len(prem)}</b>ediciones 1901–{anios[-1]}</div><div class="kpi"><b>{con}</b>con galardonados</div><div class="kpi"><b>{len(catalog['laureados'])}</b>galardonados</div><div class="kpi"><b>6</b>disciplinas</div><div class="kpi"><b>{ok}</b>expedientes completos</div></div>
<div class="card"><h2>🎯 Objetivo</h2><p>Explorar en profundidad cada Premio Nobel desde 1901, explicando cada caso de forma clara y pedagógica en todas las ciencias que el Nobel cubre. Cada galardonado tiene su espacio con un mapa de 20 unidades, y cada año tiene una síntesis que integra las disciplinas.</p>
<p class="note"><strong>Estado honesto:</strong> las carpetas y fichas oficiales existen para todas las ediciones; los expedientes de 20 unidades se desarrollan por lotes. Hoy hay <strong>{ok}</strong> completo(s). Una ficha de catálogo no es una explicación profunda.</p></div>
<div class="card"><h2>🗺️ Matriz histórica</h2><img src="assets/matriz-cobertura.svg" alt="Matriz de ediciones por año y disciplina" style="width:100%;max-width:900px;height:auto;display:block;margin:auto"></div>
<div class="card"><h2>📊 Premios por década</h2><img src="assets/premios-por-decada.svg" alt="Premios por década" style="width:100%;max-width:900px;height:auto;display:block;margin:auto"></div>
<div class="card"><h2>🧭 Ruta de desarrollo</h2><img src="assets/ruta-del-programa.svg" alt="Ruta de desarrollo" style="width:100%;max-width:900px;height:auto;display:block;margin:auto"></div>
<div class="card"><h2>📅 Elige un año</h2><div class="grid">{cuadro}</div></div>"""
    (out / "index.html").write_text(_page("Inicio", body), encoding="utf-8")
    # --- catálogo
    filas = []
    for p in prem:
        txt = f"{p['anio']} {CATEGORY_NAMES[p['categoria']]} {' '.join(a.get('nombre') or '' for a in p['asignaciones'])} {' '.join(a.get('motivacion') or '' for a in p['asignaciones'])}".lower()
        mot = E("; ".join(filter(None, (a.get("motivacion") for a in p["asignaciones"]))) or "—")
        gh = f"{REPO}/tree/main/{prize_dir(p)}"
        filas.append(f'<tr data-cat="{p["categoria"]}" data-text="{E(txt, quote=True)}"><td><a href="anios/{p["anio"]}.html">{p["anio"]}</a></td><td><i class="dot" style="background:{COLOR[p["categoria"]]}"></i>{E(CATEGORY_NAMES[p["categoria"]])}</td><td>{_nombres(p)}</td><td>{mot}</td><td><a href="{gh}">carpeta</a> · <a href="{E(p["fuente"])}" rel="noopener">oficial</a></td></tr>')
    opts = "".join(f'<option value="{k}">{E(v)}</option>' for k, v in CATEGORY_NAMES.items())
    cat = f"""<h1>Catálogo de los Premios Nobel</h1><p><strong id="visible">0</strong> de {len(prem)} ediciones visibles.</p>
<p><input id="q" type="search" placeholder="Buscar persona, año o tema…" aria-label="Buscar"><select id="cat" aria-label="Disciplina"><option value="">Todas las disciplinas</option>{opts}</select></p>
<div class="wrap"><table><thead><tr><th>Año</th><th>Disciplina</th><th>Galardonados</th><th>Motivación oficial (inglés)</th><th>Enlaces</th></tr></thead><tbody>{''.join(filas)}</tbody></table></div>"""
    (out / "catalogo.html").write_text(_page("Catálogo", cat, js=True), encoding="utf-8")
    # --- páginas por año
    idx = []
    for i, y in enumerate(anios):
        filas = []
        for p in por_anio[y]:
            slugs = assignment_slugs(p)
            personas = ", ".join(f'<a href="{REPO}/tree/main/{prize_dir(p)}/{s}">{E(a.get("nombre") or s)}</a>' for a, s in slugs) or "<em>sin galardonados en el registro oficial</em>"
            mot = E("; ".join(filter(None, (a.get("motivacion") for a in p["asignaciones"]))) or "—")
            icono = {"desarrollado": "✅", "andamiaje": "⬜", "sin_laureados": "⚪"}[est[p["id"]]]
            filas.append(f'<tr><td><i class="dot" style="background:{COLOR[p["categoria"]]}"></i>{E(CATEGORY_NAMES[p["categoria"]])}</td><td>{personas}</td><td>{mot}</td><td>{icono}</td></tr>')
        nav = (f'<a href="{anios[i - 1]}.html">← {anios[i - 1]}</a>' if i else "") + " · " + (f'<a href="{anios[i + 1]}.html">{anios[i + 1]} →</a>' if i < len(anios) - 1 else "")
        cuerpo = f"""<h1>📅 Año {y}</h1><p>{nav}</p><div class="wrap"><table><thead><tr><th>Disciplina</th><th>Galardonados</th><th>Motivación oficial (inglés)</th><th>Expediente</th></tr></thead><tbody>{''.join(filas)}</tbody></table></div>
<p class="bd">✅ desarrollado · ⬜ andamiaje listo · ⚪ sin galardonados en el registro oficial</p>
<div class="card"><p>Preguntas de integración y tareas de síntesis: <a href="{REPO}/blob/main/programa/anios/{y}.md">programa/anios/{y}.md</a></p></div>"""
        (out / "anios" / f"{y}.html").write_text(_page(f"Año {y}", cuerpo, depth=1), encoding="utf-8")
    idx = "".join(f'<a href="{y}.html">{y}</a>' for y in anios)
    (out / "anios" / "index.html").write_text(_page("Años", f'<h1>📅 Años</h1><div class="grid">{idx}</div>', depth=1), encoding="utf-8")
    return {"paginas": 2 + len(anios) + 1, "carpeta": str(out)}
