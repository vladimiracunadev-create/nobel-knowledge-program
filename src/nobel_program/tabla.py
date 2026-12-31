"""Tabla «Qué puedes leer hoy» del README, con banderas y edad al premio."""
from __future__ import annotations

import csv
from pathlib import Path

from .biografias import estado_bio
from .catalog import assignment_slugs, bio_map, prize_dir

INICIO = "<!-- tabla:inicio -->"
FIN = "<!-- tabla:fin -->"

PAISES = {
    "AR": "Argentina", "AT": "Austria", "AU": "Australia", "BE": "Bélgica", "BY": "Bielorrusia",
    "CA": "Canadá", "DZ": "Argelia", "CH": "Suiza", "CL": "Chile", "CN": "China", "CZ": "Chequia",
    "DE": "Alemania", "DK": "Dinamarca", "EG": "Egipto", "ES": "España", "FI": "Finlandia",
    "FO": "Islas Feroe", "FR": "Francia", "GB": "Reino Unido", "HR": "Croacia", "HU": "Hungría",
    "IE": "Irlanda", "IN": "India", "ID": "Indonesia", "IS": "Islandia", "IT": "Italia", "JP": "Japón",
    "LT": "Lituania", "LU": "Luxemburgo", "LV": "Letonia", "NL": "Países Bajos", "NO": "Noruega",
    "NZ": "Nueva Zelanda", "PL": "Polonia", "PT": "Portugal", "RO": "Rumanía", "RU": "Rusia",
    "SE": "Suecia", "SI": "Eslovenia", "SK": "Eslovaquia", "UA": "Ucrania", "US": "Estados Unidos",
    "ZA": "Sudáfrica",
    "AZ": "Azerbaiyán", "BA": "Bosnia y Herzegovina", "BR": "Brasil", "GP": "Guadalupe",
    "YU": "Yugoslavia", "ZW": "Zimbabue",
    "BG": "Bulgaria", "CO": "Colombia", "EE": "Estonia", "GR": "Grecia", "GT": "Guatemala", "IL": "Israel",
    "IR": "Irán", "KE": "Kenia", "KR": "Corea del Sur", "LB": "Líbano", "LC": "Santa Lucía", "MX": "México",
    "PE": "Perú", "PK": "Pakistán", "RS": "Serbia", "TR": "Turquía", "TT": "Trinidad y Tobago",
    "VE": "Venezuela", "VN": "Vietnam",
}
# Estados desaparecidos: no tienen emoji de bandera.
SIN_BANDERA = {"YU"}
DISCIPLINAS = {
    "phy": "⚛️ Física", "che": "🧪 Química", "chem": "🧪 Química", "med": "🧬 Medicina",
    "lit": "📖 Literatura", "pea": "🕊️ Paz", "eco": "📈 Economía",
}
ORDEN = list(DISCIPLINAS)


def bandera(codigo: str) -> str:
    """Emoji de bandera a partir del código ISO de dos letras."""
    return "".join(chr(0x1F1E6 + ord(c) - ord("A")) for c in codigo)


def pais(codigo: str) -> str:
    return PAISES[codigo] if codigo in SIN_BANDERA else f"{bandera(codigo)} {PAISES[codigo]}"


def edad(nacimiento: str, anio: int) -> int:
    """Años cumplidos el 10 de diciembre del año del premio."""
    a, m, d = (int(x) for x in nacimiento.split("-"))
    return anio - a - ((m, d) > (12, 10))


def _curados(root: Path) -> dict:
    ruta = root / "data" / "curado" / "laureados.csv"
    if not ruta.exists():
        return {}
    with ruta.open(encoding="utf-8", newline="") as f:
        return {fila["id"]: fila for fila in csv.DictReader(f)}


def filas(catalog, root: Path) -> list[str]:
    curados, bios = _curados(root), bio_map(catalog)
    salida = []
    premios = sorted(catalog["premios"], key=lambda p: (p["anio"], ORDEN.index(p["categoria"])))
    for premio in premios:
        for asignacion, slug in assignment_slugs(premio):
            info = bios[asignacion["laureado_id"]]
            bio = root / info["ruta"]
            expediente = root / prize_dir(premio) / slug
            if not (expediente / "unidad-20.md").exists() or not bio.exists():
                continue
            if estado_bio(bio) == "pendiente":
                continue
            laureado = info["laureado"]
            dato = curados.get(str(asignacion["laureado_id"]))
            if laureado.get("tipo") != "persona":
                nacio, nacionalidad, anos = "— (organización)", "—", "—"
            elif dato:
                nacio = pais(dato["pais_nacimiento"])
                if dato["entonces"]:
                    nacio += f" <sub>(entonces {dato['entonces']})</sub>"
                nacionalidad = " · ".join(pais(c) for c in dato["nacionalidades"].split("|"))
                anos = str(edad(laureado["nacimiento"], premio["anio"]))
            else:
                nacio, nacionalidad = "⚠️ sin dato", "⚠️ sin dato"
                anos = str(edad(laureado["nacimiento"], premio["anio"]))
            salida.append(
                f"| {premio['anio']} | {DISCIPLINAS[premio['categoria']]} | {laureado['nombre']} "
                f"| {nacio} | {nacionalidad} | {anos} "
                f"| [leer]({info['ruta']}) | [abrir]({prize_dir(premio)}/{slug}/README.md) |"
            )
    return salida


def build_tabla(catalog, root: Path) -> int:
    """Reescribe la tabla entre las marcas del README. Devuelve el número de filas."""
    readme = root / "README.md"
    if not readme.exists():
        return 0
    texto = readme.read_text(encoding="utf-8")
    if INICIO not in texto or FIN not in texto:
        return 0
    cuerpo = filas(catalog, root)
    tabla = "\n".join([
        INICIO,
        "| Año | Premio | Galardonado | Nació en | Nacionalidad | Edad | Biografía | Expediente (20 unidades) |",
        "|---:|---|---|---|---|---:|---|---|",
        *cuerpo,
        "",
        "**Cómo leerla:** «Nació en» usa las fronteras actuales (y entre paréntesis, el Estado de entonces); "
        "la nacionalidad es la que tenía al recibir el premio y está [curada a mano](data/curado/README.md), "
        "pendiente de verificación externa; la edad es la cumplida el 10 de diciembre del año del premio.",
        FIN,
    ])
    antes, resto = texto.split(INICIO, 1)
    despues = resto.split(FIN, 1)[1]
    nuevo = antes + tabla + despues
    if nuevo != texto:
        readme.write_text(nuevo, encoding="utf-8", newline="\n")
    return len(cuerpo)
