"""Diagramas SVG generados a partir del catálogo (sin dependencias)."""
from __future__ import annotations
from collections import defaultdict
from html import escape
from pathlib import Path
from .catalog import CATEGORY_NAMES, CATEGORIES, expediente_state

COLOR = {"phy": "#4f8cff", "chem": "#2fbf8f", "med": "#ef5b6b", "lit": "#f2a73b", "pea": "#9a7bff", "eco": "#22b8cf"}
FONT = "font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"
BG, FG, MUTED = "#0f172a", "#f1f5f9", "#94a3b8"


def _svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>'
            f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>{body}</svg>\n')


def _estados(catalog, root):
    return {p["id"]: expediente_state(root, p) for p in catalog["premios"]}


def matriz(catalog, root):
    anios = sorted({p["anio"] for p in catalog["premios"]})
    idx = {p["id"]: p for p in catalog["premios"]}
    est = _estados(catalog, root)
    cw, ch, x0, y0 = 9, 26, 150, 78
    W = x0 + cw * len(anios) + 24
    H = y0 + ch * len(CATEGORIES) + 70
    b = [f'<text x="24" y="38" fill="{FG}" style="{FONT};font-size:20px;font-weight:700">Matriz histórica de premios Nobel, {anios[0]}–{anios[-1]}</text>',
         f'<text x="24" y="58" fill="{MUTED}" style="{FONT};font-size:12px">Cada casilla es una edición (año × disciplina). Color = disciplina; gris = sin galardonados en el registro oficial; borde blanco = expediente desarrollado.</text>']
    for r, cat in enumerate(CATEGORIES):
        y = y0 + r * ch
        b.append(f'<text x="{x0 - 10}" y="{y + 17}" text-anchor="end" fill="{FG}" style="{FONT};font-size:12px">{escape(CATEGORY_NAMES[cat])}</text>')
        for c, an in enumerate(anios):
            p = idx.get(f"{an}-{cat}")
            x = x0 + c * cw
            if not p:
                continue
            e = est[p["id"]]
            fill = "#475569" if e == "sin_laureados" else COLOR[cat]
            extra = ' stroke="#ffffff" stroke-width="1.6"' if e == "desarrollado" else ""
            b.append(f'<rect x="{x}" y="{y + 3}" width="{cw - 1}" height="{ch - 5}" rx="1.5" fill="{fill}"{extra}><title>{an} · {escape(CATEGORY_NAMES[cat])}</title></rect>')
    for an in anios:
        if an % 10 == 0:
            x = x0 + (an - anios[0]) * cw
            b.append(f'<text x="{x}" y="{y0 + ch * len(CATEGORIES) + 18}" fill="{MUTED}" style="{FONT};font-size:10px">{an}</text>')
    ly = H - 24
    lx = x0
    for cat in CATEGORIES:
        b.append(f'<rect x="{lx}" y="{ly - 9}" width="10" height="10" rx="2" fill="{COLOR[cat]}"/><text x="{lx + 15}" y="{ly}" fill="{FG}" style="{FONT};font-size:11px">{escape(CATEGORY_NAMES[cat])}</text>')
        lx += 22 + 7 * len(CATEGORY_NAMES[cat])
    return _svg(W, H, "Matriz histórica de premios Nobel", "Rejilla de años por disciplina; cada casilla marca una edición con galardonados, sin galardonados o con expediente desarrollado.", "".join(b))


def decadas(catalog):
    cuenta = defaultdict(lambda: defaultdict(int))
    for p in catalog["premios"]:
        if p["asignaciones"]:
            cuenta[p["anio"] // 10 * 10][p["categoria"]] += 1
    decs = sorted(cuenta)
    W, H, x0, y0, bw, gap, alto = 760, 400, 60, 70, 36, 22, 250
    mx = max(sum(cuenta[d].values()) for d in decs)
    b = [f'<text x="24" y="36" fill="{FG}" style="{FONT};font-size:20px;font-weight:700">Premios otorgados por década</text>',
         f'<text x="24" y="56" fill="{MUTED}" style="{FONT};font-size:12px">Ediciones con galardonados, apiladas por disciplina. Economía aparece desde 1969.</text>']
    for i, d in enumerate(decs):
        x = x0 + i * (bw + gap)
        y = y0 + alto
        tot = sum(cuenta[d].values())
        for cat in CATEGORIES:
            n = cuenta[d].get(cat, 0)
            if not n:
                continue
            h = n / mx * alto
            y -= h
            b.append(f'<rect x="{x}" y="{y:.1f}" width="{bw}" height="{h:.1f}" fill="{COLOR[cat]}"><title>{d}s · {escape(CATEGORY_NAMES[cat])}: {n}</title></rect>')
        b.append(f'<text x="{x + bw / 2}" y="{y - 6:.1f}" text-anchor="middle" fill="{FG}" style="{FONT};font-size:11px">{tot}</text>')
        b.append(f'<text x="{x + bw / 2}" y="{y0 + alto + 18}" text-anchor="middle" fill="{MUTED}" style="{FONT};font-size:11px">{d}s</text>')
    lx = x0
    for cat in CATEGORIES:
        b.append(f'<rect x="{lx}" y="{H - 36}" width="10" height="10" rx="2" fill="{COLOR[cat]}"/><text x="{lx + 15}" y="{H - 27}" fill="{FG}" style="{FONT};font-size:11px">{escape(CATEGORY_NAMES[cat])}</text>')
        lx += 22 + 7 * len(CATEGORY_NAMES[cat])
    return _svg(W, H, "Premios otorgados por década", "Barras apiladas por década y disciplina.", "".join(b))


def ruta():
    pasos = [("1", "Catálogo oficial", "API NobelPrize.org\n688 ediciones"), ("2", "Carpetas", "año · disciplina\n· galardonado"),
             ("3", "Expediente", "20 unidades con\nfuentes y práctica"), ("4", "Integración", "síntesis por año\ny por década"),
             ("5", "Revisión", "especialistas y\ncorrección pública"), ("6", "Publicación", "sitio web y\nversión citada")]
    W, H = 1040, 230
    b = [f'<text x="24" y="38" fill="{FG}" style="{FONT};font-size:20px;font-weight:700">Ruta de desarrollo del programa</text>']
    for i, (n, t, s) in enumerate(pasos):
        x = 24 + i * 168
        b.append(f'<rect x="{x}" y="70" width="148" height="120" rx="12" fill="#1e293b" stroke="{list(COLOR.values())[i]}" stroke-width="2"/>')
        b.append(f'<circle cx="{x + 24}" cy="96" r="13" fill="{list(COLOR.values())[i]}"/><text x="{x + 24}" y="101" text-anchor="middle" fill="#0f172a" style="{FONT};font-size:13px;font-weight:700">{n}</text>')
        b.append(f'<text x="{x + 46}" y="101" fill="{FG}" style="{FONT};font-size:14px;font-weight:700">{escape(t)}</text>')
        for j, line in enumerate(s.split("\n")):
            b.append(f'<text x="{x + 14}" y="{132 + j * 18}" fill="{MUTED}" style="{FONT};font-size:12px">{escape(line)}</text>')
        if i < len(pasos) - 1:
            b.append(f'<path d="M{x + 150} 130 h14" stroke="{MUTED}" stroke-width="2" marker-end="url(#a)"/>')
    b.insert(0, f'<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="{MUTED}"/></marker></defs>')
    return _svg(W, H, "Ruta de desarrollo", "Seis pasos: catálogo, carpetas, expediente, integración, revisión y publicación.", "".join(b))


def portada(catalog, root):
    prem = [p for p in catalog["premios"] if p["asignaciones"]]
    asign = sum(len(p["asignaciones"]) for p in prem)
    ok = sum(1 for p in catalog["premios"] if expediente_state(root, p) == "desarrollado")
    kp = [(str(len(catalog["premios"])), "ediciones 1901–2026"), (str(len(prem)), "con galardonados"), (str(len(catalog["laureados"])), "galardonados"), ("6", "disciplinas"), (str(ok), "expedientes completos")]
    W, H = 1040, 300
    b = [f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#4f8cff"/><stop offset="1" stop-color="#9a7bff"/></linearGradient></defs>',
         f'<text x="40" y="84" fill="url(#g)" style="{FONT};font-size:44px;font-weight:800">Nobel Knowledge Program</text>',
         f'<text x="40" y="122" fill="{FG}" style="{FONT};font-size:18px">Cada Premio Nobel desde 1901, explicado con claridad y profundidad.</text>',
         f'<text x="40" y="148" fill="{MUTED}" style="{FONT};font-size:14px">Física · Química · Fisiología o Medicina · Literatura · Paz · Ciencias Económicas</text>']
    for i, (n, t) in enumerate(kp):
        x = 40 + i * 195
        b.append(f'<rect x="{x}" y="186" width="178" height="80" rx="12" fill="#1e293b"/><text x="{x + 16}" y="224" fill="{FG}" style="{FONT};font-size:30px;font-weight:800">{n}</text><text x="{x + 16}" y="248" fill="{MUTED}" style="{FONT};font-size:12px">{escape(t)}</text>')
    return _svg(W, H, "Portada del programa", f"{len(catalog['premios'])} ediciones, {len(catalog['laureados'])} galardonados y seis disciplinas.", "".join(b))


def build_visual(catalog, root: Path) -> list:
    out = Path(root) / "assets" / "diagramas"
    out.mkdir(parents=True, exist_ok=True)
    archivos = {"portada.svg": portada(catalog, root), "matriz-cobertura.svg": matriz(catalog, root),
                "premios-por-decada.svg": decadas(catalog), "ruta-del-programa.svg": ruta()}
    for n, t in archivos.items():
        (out / n).write_text(t, encoding="utf-8")
    return sorted(archivos)
