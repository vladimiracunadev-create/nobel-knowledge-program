"""Generador de un índice estático, sin framework ni JavaScript remoto."""
import html
from pathlib import Path
from .catalog import CATEGORY_NAMES

CSS = """body{font:16px/1.6 system-ui,Arial,sans-serif;background:#f8fafc;color:#162238;max-width:1100px;margin:32px auto;padding:0 22px}h1{font-size:2.3rem}nav{background:white;border:1px solid #d9e2ec;border-radius:12px;padding:1em;margin-bottom:18px}table{width:100%;border-collapse:collapse;background:#fff}th,td{text-align:left;border-bottom:1px solid #e0e5ed;padding:8px}th{background:#eff3f8}a{color:#1252a2}input,select{padding:10px;margin:5px;border:1px solid #bfcad9;border-radius:6px}small{color:#53657c}.wrap{overflow-x:auto}.kpi{display:inline-block;padding:12px;border-radius:8px;background:#e9f2ff;margin-right:12px}.note{background:#fff7d6;padding:12px;border-left:4px solid #c69d25}tr[hidden]{display:none} @media (prefers-color-scheme:dark){body{background:#111827;color:#f1f5f9}nav,table{background:#1f2937}th{background:#374151}.kpi{background:#273a51}.note{background:#4b3b16}}"""
SCRIPT = """const rows=[...document.querySelectorAll('tbody tr')]; const q=document.querySelector('#q'),c=document.querySelector('#cat'); function filter(){let t=q.value.toLowerCase(),k=c.value;rows.forEach(r=>r.hidden=!(r.dataset.text.includes(t)&&(!k||r.dataset.cat===k))); document.querySelector('#visible').textContent=rows.filter(r=>!r.hidden).length;} q.addEventListener('input',filter); c.addEventListener('change',filter);filter();"""

def write_site(catalog, outfile: Path):
    rows = []
    for p in catalog["premios"]:
        names = ", ".join(a.get("nombre") or f"ID {a.get('laureado_id')}" for a in p["asignaciones"]) or "—"
        motivation = p.get("motivacion_general") or "; ".join(filter(None, (a.get("motivacion") for a in p["asignaciones"]))) or "—"
        term = f"{p['anio']} {CATEGORY_NAMES[p['categoria']]} {names} {motivation}".lower()
        a = '<a href="{}" target="_blank" rel="noopener noreferrer">Ficha oficial</a>'.format(html.escape(p["fuente"], quote=True))
        rows.append(f'<tr data-cat="{html.escape(p["categoria"])}" data-text="{html.escape(term, quote=True)}"><td>{p["anio"]}</td><td>{html.escape(CATEGORY_NAMES[p["categoria"]])}</td><td>{html.escape(names)}</td><td>{html.escape(motivation)}</td><td>{a}</td></tr>')
    opts = "".join(f'<option value="{k}">{html.escape(v)}</option>' for k, v in CATEGORY_NAMES.items())
    out = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Catálogo Nobel · Programa educativo</title><style>{CSS}</style></head><body><h1>Catálogo de los Premios Nobel</h1><p>Portal estático de consulta y aprendizaje (fuente: NobelPrize.org API 2.1).</p><nav><span class="kpi"><strong>{len(catalog['premios'])}</strong> registros de premios cargados</span><span class="kpi"><strong id="visible">0</strong> visibles</span><p><input id="q" type="search" aria-label="Buscar" placeholder="Buscar por persona, año, tema..."><select id="cat" aria-label="Categoría"><option value="">Todas las disciplinas</option>{opts}</select></p></nav><div class="note">El catálogo muestra registros obtenidos de la fuente; no declara que el contenido pedagógico de cada premio esté terminado. Para estudiar en profundidad, comienza por el expediente Einstein, 1921, dentro del repositorio.</div><div class="wrap"><table><thead><tr><th>Año</th><th>Área</th><th>Galardonados</th><th>Motivación</th><th>Fuente</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div><p><small>Este proyecto independiente no está afiliado a la Fundación Nobel.</small></p><script>{SCRIPT}</script></body></html>'''
    outfile.parent.mkdir(parents=True, exist_ok=True)
    outfile.write_text(out, encoding="utf-8")
