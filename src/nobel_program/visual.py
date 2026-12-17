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
    """Una fila por década, 10 columnas de años; cada año es un bloque de 6 cuadros (uno por disciplina)."""
    idx = {p["id"]: p for p in catalog["premios"]}
    est = _estados(catalog, root)
    anios = sorted({p["anio"] for p in catalog["premios"]})
    decs = sorted({a // 10 * 10 for a in anios})
    cw, ch, x0, y0 = 72, 54, 100, 140
    W, H = x0 + 10 * cw + 30, y0 + len(decs) * ch + 40
    b = [f'<text x="30" y="46" fill="{FG}" style="{FONT};font-size:26px;font-weight:800">Matriz histórica de premios Nobel</text>',
         f'<text x="30" y="76" fill="{MUTED}" style="{FONT};font-size:17px">Cada bloque es un año; cada cuadro, una disciplina.</text>',
         f'<text x="30" y="100" fill="{MUTED}" style="{FONT};font-size:17px">Gris: sin galardonados en el registro oficial. Borde blanco: expediente desarrollado.</text>']
    for c in range(10):
        b.append(f'<text x="{x0 + c * cw + cw / 2 - 4}" y="{y0 - 12}" text-anchor="middle" fill="{MUTED}" style="{FONT};font-size:16px;font-weight:700">+{c}</text>')
    pos = {"phy": (0, 0), "chem": (1, 0), "med": (2, 0), "lit": (0, 1), "pea": (1, 1), "eco": (2, 1)}
    for r, d in enumerate(decs):
        y = y0 + r * ch
        b.append(f'<text x="{x0 - 14}" y="{y + 32}" text-anchor="end" fill="{FG}" style="{FONT};font-size:19px;font-weight:700">{d}s</text>')
        for c in range(10):
            an = d + c
            if an not in anios:
                continue
            x = x0 + c * cw
            b.append(f'<text x="{x + 2}" y="{y + 16}" fill="{MUTED}" style="{FONT};font-size:13px">{an}</text>')
            for cat in CATEGORIES:
                p = idx.get(f"{an}-{cat}")
                if not p:
                    continue
                cx, cy = pos[cat]
                e = est[p["id"]]
                fill = "#64748b" if e == "sin_laureados" else COLOR[cat]
                extra = ' stroke="#ffffff" stroke-width="2.5"' if e == "desarrollado" else ""
                b.append(f'<rect x="{x + cx * 22}" y="{y + 20 + cy * 17}" width="19" height="14" rx="3" fill="{fill}"{extra}><title>{an} · {escape(CATEGORY_NAMES[cat])}</title></rect>')
    ly = y0 + len(decs) * ch + 18
    lx = 30
    for cat in CATEGORIES:
        b.append(f'<rect x="{lx}" y="{ly - 13}" width="16" height="16" rx="3" fill="{COLOR[cat]}"/><text x="{lx + 22}" y="{ly}" fill="{FG}" style="{FONT};font-size:15px">{escape(CATEGORY_NAMES[cat])}</text>')
        lx += 34 + 8 * len(CATEGORY_NAMES[cat])
    return _svg(W, H + 20, "Matriz histórica de premios Nobel", "Una fila por década y un bloque por año; cada cuadro de color es una disciplina con premio otorgado.", "".join(b))


def decadas(catalog):
    cuenta = defaultdict(lambda: defaultdict(int))
    for p in catalog["premios"]:
        if p["asignaciones"]:
            cuenta[p["anio"] // 10 * 10][p["categoria"]] += 1
    decs = sorted(cuenta)
    W, H, x0, y0, bw, gap, alto = 900, 500, 40, 100, 42, 22, 290
    mx = max(sum(cuenta[d].values()) for d in decs)
    b = [f'<text x="24" y="36" fill="{FG}" style="{FONT};font-size:28px;font-weight:800">Premios otorgados por década</text>',
         f'<text x="24" y="62" fill="{MUTED}" style="{FONT};font-size:17px">Ediciones con galardonados, apiladas por disciplina. Economía aparece desde 1969.</text>']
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
        b.append(f'<text x="{x + bw / 2}" y="{y - 6:.1f}" text-anchor="middle" fill="{FG}" style="{FONT};font-size:16px;font-weight:700">{tot}</text>')
        b.append(f'<text x="{x + bw / 2}" y="{y0 + alto + 26}" text-anchor="middle" fill="{MUTED}" style="{FONT};font-size:16px">{d}s</text>')
    lx = x0
    for cat in CATEGORIES:
        b.append(f'<rect x="{lx}" y="{H - 40}" width="16" height="16" rx="3" fill="{COLOR[cat]}"/><text x="{lx + 22}" y="{H - 27}" fill="{FG}" style="{FONT};font-size:15px">{escape(CATEGORY_NAMES[cat])}</text>')
        lx += 34 + 8 * len(CATEGORY_NAMES[cat])
    return _svg(W, H, "Premios otorgados por década", "Barras apiladas por década y disciplina.", "".join(b))


def ruta():
    pasos = [("1", "Catálogo oficial", "API NobelPrize.org:\n688 ediciones"), ("2", "Carpetas", "año · disciplina\n· galardonado"),
             ("3", "Biografías", "3 000+ palabras\npor galardonado"), ("4", "Expedientes", "20 unidades con\nfuentes y práctica"),
             ("5", "Integración", "síntesis por año\ny por década"), ("6", "Revisión", "especialistas y\ncorrección pública")]
    W, H = 900, 440
    cols = list(COLOR.values())
    b = [f'<text x="30" y="46" fill="{FG}" style="{FONT};font-size:26px;font-weight:800">Ruta de desarrollo del programa</text>',
         f'<text x="30" y="74" fill="{MUTED}" style="{FONT};font-size:16px">Se lee de izquierda a derecha y de arriba abajo: cada paso se apoya en el anterior.</text>']
    for i, (n, t, sub) in enumerate(pasos):
        x, y = 30 + (i % 3) * 285, 100 + (i // 3) * 165
        b.append(f'<rect x="{x}" y="{y}" width="260" height="140" rx="14" fill="#1e293b" stroke="{cols[i]}" stroke-width="3"/>')
        b.append(f'<circle cx="{x + 32}" cy="{y + 36}" r="18" fill="{cols[i]}"/><text x="{x + 32}" y="{y + 43}" text-anchor="middle" fill="#0f172a" style="{FONT};font-size:20px;font-weight:800">{n}</text>')
        b.append(f'<text x="{x + 62}" y="{y + 44}" fill="{FG}" style="{FONT};font-size:21px;font-weight:700">{escape(t)}</text>')
        for j, line in enumerate(sub.split("\n")):
            b.append(f'<text x="{x + 20}" y="{y + 88 + j * 26}" fill="{MUTED}" style="{FONT};font-size:18px">{escape(line)}</text>')
        if i % 3 < 2:
            b.append(f'<path d="M{x + 262} {y + 70} h20" stroke="{FG}" stroke-width="3" marker-end="url(#a)"/>')
    b.insert(0, f'<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="{FG}"/></marker></defs>')
    return _svg(W, H, "Ruta de desarrollo", "Seis pasos: catálogo, carpetas, biografías, expedientes, integración y revisión.", "".join(b))


def portada(catalog, root):
    prem = [p for p in catalog["premios"] if p["asignaciones"]]
    ok = sum(1 for p in catalog["premios"] if expediente_state(root, p) == "desarrollado")
    kp = [(str(len(catalog["premios"])), "ediciones"), (str(len(prem)), "con galardonados"), (f"{len(catalog['laureados']):,}".replace(",", " "), "galardonados"), ("6", "disciplinas"), (str(ok), "expedientes")]
    W, H = 900, 330
    b = [f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#4f8cff"/><stop offset="1" stop-color="#9a7bff"/></linearGradient></defs>',
         f'<text x="40" y="82" fill="url(#g)" style="{FONT};font-size:46px;font-weight:800">Nobel Knowledge Program</text>',
         f'<text x="40" y="124" fill="{FG}" style="{FONT};font-size:22px">Cada Premio Nobel desde 1901, explicado con claridad.</text>',
         f'<text x="40" y="156" fill="{MUTED}" style="{FONT};font-size:16px">Física · Química · Medicina · Literatura · Paz · Economía</text>']
    for i, (n, t) in enumerate(kp):
        x = 40 + i * 164
        b.append(f'<rect x="{x}" y="192" width="148" height="100" rx="12" fill="#1e293b"/><text x="{x + 14}" y="236" fill="{FG}" style="{FONT};font-size:34px;font-weight:800">{n}</text><text x="{x + 14}" y="268" fill="{MUTED}" style="{FONT};font-size:16px">{escape(t)}</text>')
    return _svg(W, H, "Portada del programa", f"{len(catalog['premios'])} ediciones, {len(catalog['laureados'])} galardonados y seis disciplinas.", "".join(b))


def _anio_de(fecha):
    try:
        return int(str(fecha)[:4]) if fecha and int(str(fecha)[:4]) > 0 else None
    except ValueError:
        return None


def _lineas(txt, n):
    palabras, out, cur = txt.split(), [], ""
    for w in palabras:
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + ([cur] if cur else [])


def fig_bio(b):
    """Línea de vida: nacimiento, premios (con edad) y fallecimiento sobre un eje de años."""
    l = b["laureado"]
    nac, fal = _anio_de(l.get("nacimiento")), _anio_de(l.get("fallecimiento"))
    ps = b["premios"]
    ys = [p["anio"] for p in ps]
    lo = (nac if nac else min(ys) - 15)
    hi = (fal if fal else max(max(ys) + 15, min(2026, (nac or 0) + 90)))
    hi = max(hi, max(ys) + 5)
    W, H, x0, x1, yl = 900, 330, 50, 850, 190
    X = lambda y: x0 + (y - lo) / max(hi - lo, 1) * (x1 - x0)
    nombre = l.get("nombre") or "Galardonado"
    body = [f'<text x="30" y="44" fill="{FG}" style="{FONT};font-size:26px;font-weight:800">{escape(nombre[:44])}</text>',
            f'<text x="30" y="72" fill="{MUTED}" style="{FONT};font-size:16px">Línea de vida y premios Nobel</text>',
            f'<line x1="{x0}" y1="{yl}" x2="{x1}" y2="{yl}" stroke="#64748b" stroke-width="5" stroke-linecap="round"/>']
    paso = 5 if hi - lo <= 40 else 10 if hi - lo <= 110 else 20
    t = (lo // paso + 1) * paso
    while t < hi:
        body.append(f'<line x1="{X(t):.0f}" y1="{yl - 8}" x2="{X(t):.0f}" y2="{yl + 8}" stroke="#64748b" stroke-width="2"/><text x="{X(t):.0f}" y="{yl + 30}" text-anchor="middle" fill="{MUTED}" style="{FONT};font-size:15px">{t}</text>')
        t += paso
    if nac:
        body.append(f'<circle cx="{X(nac):.0f}" cy="{yl}" r="9" fill="{FG}"/><text x="{X(nac):.0f}" y="{yl + 58}" text-anchor="start" fill="{FG}" style="{FONT};font-size:17px;font-weight:700">Nace {nac}</text>')
    if fal:
        body.append(f'<circle cx="{X(fal):.0f}" cy="{yl}" r="9" fill="{FG}"/><text x="{X(fal):.0f}" y="{yl + 58}" text-anchor="end" fill="{FG}" style="{FONT};font-size:17px;font-weight:700">Fallece {fal}</text>')
    for i, p in enumerate(ps):
        x = X(p["anio"])
        edad = f" · {p['anio'] - nac} años" if nac else ""
        arriba = 112 if i % 2 == 0 else 150
        anc = "end" if x > 700 else "start" if x < 200 else "middle"
        body.append(f'<line x1="{x:.0f}" y1="{arriba + 8}" x2="{x:.0f}" y2="{yl}" stroke="{COLOR[p["categoria"]]}" stroke-width="3"/><circle cx="{x:.0f}" cy="{yl}" r="13" fill="{COLOR[p["categoria"]]}" stroke="#fff" stroke-width="3"/>')
        body.append(f'<text x="{x:.0f}" y="{arriba}" text-anchor="{anc}" fill="{COLOR[p["categoria"]]}" style="{FONT};font-size:18px;font-weight:800">{escape(CATEGORY_NAMES[p["categoria"]])} {p["anio"]}{edad}</text>')
    return _svg(W, H, f"Línea de vida de {nombre}", lectura_bio(b), "".join(body))


def lectura_bio(b):
    l = b["laureado"]
    nombre = l.get("nombre") or "El galardonado"
    nac, fal = _anio_de(l.get("nacimiento")), _anio_de(l.get("fallecimiento"))
    ps = b["premios"]
    pr = "; ".join(f"{CATEGORY_NAMES[p['categoria']]} {p['anio']}" + (f" (a los {p['anio'] - nac} años)" if nac else "") for p in ps)
    if l["tipo"] == "organizacion":
        return f"{nombre} es una organización galardonada en: {pr}. El eje marca los años y cada círculo de color, un premio."
    vida = (f"nació en {nac}" if nac else "no tiene año de nacimiento en el registro") + (f" y falleció en {fal}" if fal else " y el registro no indica fallecimiento")
    return f"{nombre} {vida}. Recibió: {pr}. En el eje, cada círculo de color es un premio (el color indica la disciplina) y su edad aparece junto al nombre del premio."


def mapa_20_unidades():
    from .catalog import UNIDADES
    W, H = 900, 560
    b = [f'<text x="30" y="44" fill="{FG}" style="{FONT};font-size:26px;font-weight:800">Mapa de las 20 unidades de un expediente</text>',
         f'<text x="30" y="72" fill="{MUTED}" style="{FONT};font-size:16px">Cada expediente recorre cinco etapas, de la pregunta inicial a la síntesis.</text>']
    etapas = [("Situar", range(0, 4), "#4f8cff"), ("Comprender", range(4, 8), "#2fbf8f"), ("Explicar", range(8, 12), "#f2a73b"), ("Evaluar", range(12, 16), "#ef5b6b"), ("Integrar", range(16, 20), "#9a7bff")]
    for r, (nom, rng, col) in enumerate(etapas):
        y = 96 + r * 92
        b.append(f'<text x="30" y="{y + 30}" fill="{col}" style="{FONT};font-size:18px;font-weight:800">{nom}</text>')
        for c, i in enumerate(rng):
            x = 160 + c * 185
            t = UNIDADES[i][0]
            b.append(f'<rect x="{x}" y="{y}" width="172" height="76" rx="10" fill="#1e293b" stroke="{col}" stroke-width="2.5"/><text x="{x + 12}" y="{y + 28}" fill="{col}" style="{FONT};font-size:17px;font-weight:800">{i + 1:02d}</text><text x="{x + 12}" y="{y + 56}" fill="{FG}" style="{FONT};font-size:16px;font-weight:600">{escape(t)}</text>')
    return _svg(W, H, "Mapa de las 20 unidades", "Cinco etapas de cuatro unidades: situar, comprender, explicar, evaluar e integrar.", "".join(b))


def fig_anio(anio, premios):
    W = 900
    n = max(len(premios), 1)
    h = 90 + n * 60
    b = [f'<text x="30" y="46" fill="{FG}" style="{FONT};font-size:28px;font-weight:800">Premios Nobel de {anio}</text>']
    for i, p in enumerate(premios):
        y = 76 + i * 60
        col = "#64748b" if not p["asignaciones"] else COLOR[p["categoria"]]
        nombres = ", ".join(a.get("nombre") or "?" for a in p["asignaciones"]) or "Sin galardonados en el registro oficial"
        if len(nombres) > 52:
            nombres = nombres[:50] + "…"
        b.append(f'<rect x="30" y="{y}" width="190" height="48" rx="10" fill="{col}"/><text x="46" y="{y + 31}" fill="#0b1220" style="{FONT};font-size:18px;font-weight:800">{escape(CATEGORY_NAMES[p["categoria"]][:18])}</text>')
        b.append(f'<rect x="226" y="{y}" width="644" height="48" rx="10" fill="#1e293b"/><text x="242" y="{y + 31}" fill="{FG}" style="{FONT};font-size:18px">{escape(nombres)}</text>')
    return _svg(W, h, f"Premios Nobel de {anio}", "; ".join(f"{CATEGORY_NAMES[p['categoria']]}: " + (", ".join(a.get('nombre') or '?' for a in p['asignaciones']) or "sin galardonados") for p in premios), "".join(b))


def fig_decada(dec, premios):
    cnt = {c: 0 for c in CATEGORIES}
    sin = 0
    for p in premios:
        if p["asignaciones"]:
            cnt[p["categoria"]] += 1
        else:
            sin += 1
    W, H = 900, 340
    mx = max(max(cnt.values()), 1)
    b = [f'<text x="30" y="46" fill="{FG}" style="{FONT};font-size:28px;font-weight:800">Década de {dec}: premios por disciplina</text>']
    for i, c in enumerate(CATEGORIES):
        x = 50 + i * 138
        h = cnt[c] / mx * 170
        b.append(f'<rect x="{x}" y="{250 - h:.0f}" width="104" height="{h:.0f}" rx="8" fill="{COLOR[c]}"/><text x="{x + 52}" y="{240 - h:.0f}" text-anchor="middle" fill="{FG}" style="{FONT};font-size:22px;font-weight:800">{cnt[c]}</text><text x="{x + 52}" y="{282}" text-anchor="middle" fill="{FG}" style="{FONT};font-size:15px;font-weight:600">{escape(CATEGORY_NAMES[c].replace("Fisiología o Medicina", "Medicina").replace("Ciencias Económicas", "Economía"))}</text>')
    b.append(f'<text x="30" y="318" fill="{MUTED}" style="{FONT};font-size:16px">Ediciones sin galardonados en la década: {sin}</text>')
    return _svg(W, H, f"Década de {dec}", "Barras con el número de premios otorgados por disciplina.", "".join(b))


def fig_pagina(titulo, secciones):
    """Mapa de una página de documentación: su título y sus secciones principales."""
    secs = secciones[:8]
    W = 900
    h = 120 + ((len(secs) + 1) // 2) * 62
    b = [f'<text x="30" y="48" fill="{FG}" style="{FONT};font-size:26px;font-weight:800">{escape(titulo[:56])}</text>',
         f'<text x="30" y="76" fill="{MUTED}" style="{FONT};font-size:16px">Mapa de la página: lo que encontrarás, en orden</text>']
    cols = list(COLOR.values())
    for i, t in enumerate(secs):
        x, y = 30 + (i % 2) * 435, 100 + (i // 2) * 62
        b.append(f'<rect x="{x}" y="{y}" width="415" height="50" rx="10" fill="#1e293b" stroke="{cols[i % 6]}" stroke-width="2.5"/><text x="{x + 14}" y="{y + 32}" fill="{FG}" style="{FONT};font-size:18px"><tspan fill="{cols[i % 6]}" font-weight="800">{i + 1}</tspan>  {escape(t[:38])}</text>')
    return _svg(W, h, f"Mapa de la página: {titulo}", "Secciones principales: " + "; ".join(secs), "".join(b))


def build_visual(catalog, root: Path) -> list:
    out = Path(root) / "assets" / "diagramas"
    out.mkdir(parents=True, exist_ok=True)
    archivos = {"portada.svg": portada(catalog, root), "matriz-cobertura.svg": matriz(catalog, root),
                "premios-por-decada.svg": decadas(catalog), "ruta-del-programa.svg": ruta(), "mapa-20-unidades.svg": mapa_20_unidades()}
    for n, t in archivos.items():
        (out / n).write_text(t, encoding="utf-8")
    from .catalog import bio_map
    for sub in ("biografias", "anios", "decadas"):
        (out / sub).mkdir(exist_ok=True)
    for b in bio_map(catalog).values():
        (out / "biografias" / f"{b['slug']}.svg").write_text(fig_bio(b), encoding="utf-8")
    por_anio, por_dec = {}, {}
    for p in catalog["premios"]:
        por_anio.setdefault(p["anio"], []).append(p)
        por_dec.setdefault(f"{p['anio'] // 10 * 10}s", []).append(p)
    for y, ps in por_anio.items():
        ps.sort(key=lambda p: CATEGORIES.index(p["categoria"]))
        (out / "anios" / f"{y}.svg").write_text(fig_anio(y, ps), encoding="utf-8")
    for d, ps in por_dec.items():
        (out / "decadas" / f"{d}.svg").write_text(fig_decada(d, ps), encoding="utf-8")
    return sorted(archivos) + [f"biografias/*.svg ({len(bio_map(catalog))})", f"anios/*.svg ({len(por_anio)})", f"decadas/*.svg ({len(por_dec)})"]
