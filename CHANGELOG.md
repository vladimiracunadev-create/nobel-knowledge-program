<!-- cabecera:inicio -->
<div align="center">

# 📝 Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Registro de cambios](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Sin publicar] — Años 1901 a 1966

- 6 biografías redactadas (Röntgen, van 't Hoff, Behring, Sully Prudhomme, Dunant, Passy; 3 600–4 400 palabras cada una).
- 6 expedientes de 20 unidades desarrollados (todos los premios de 1901), pendientes de revisión externa.
- Año 1902: 7 biografías (Lorentz, Zeeman, Fischer, Ross, Mommsen, Ducommun, Gobat) y 7 expedientes de 20 unidades.
- Años 1903–1905: 18 biografías y 18 expedientes de 20 unidades (Becquerel, P. y M. Curie, Arrhenius, Finsen, Bjørnson, Cremer; Rayleigh, Ramsay, Pavlov, Mistral, Echegaray, Institut de Droit International; Lenard, Baeyer, Koch, Sienkiewicz, Suttner).
- Síntesis de los años 1901 a 1905 en `programa/anios/`.
- Años 1906–1908: 19 biografías, 19 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1909–1911: 17 biografías nuevas, 18 expedientes de 20 unidades (incluido Química 1911 de Marie Curie) y 3 síntesis anuales.
- Corregida la definición de 1910 del curie en los expedientes de Física 1903.
- Años 1912–1914: 14 biografías, 14 expedientes de 20 unidades y 3 síntesis anuales.
- Tabla «Qué puedes leer hoy» generada, con banderas de nacimiento y nacionalidad y edad al premio (`data/curado/laureados.csv`).
- Años 1915–1917: 9 biografías, 9 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1918–1920: 11 biografías, 11 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1921–1923: 15 biografías, 15 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1924–1926: 15 biografías, 15 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1927–1929: 18 biografías, 18 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1930–1932: 16 biografías, 16 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1933–1935: 16 biografías, 16 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1936–1938: 19 biografías, 19 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1939–1941: 5 biografías, 5 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1942–1944: 9 biografías, 9 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1945–1947: 22 biografías, 22 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1948–1950: 18 biografías, 18 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1951–1953: 20 biografías, 20 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1954–1956: 22 biografías, 22 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1957–1959: 22 biografías, 22 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1960–1962: 19 biografías, 19 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1963–1965: 27 biografías, 27 expedientes de 20 unidades y 3 síntesis anuales.
- Años 1966–1966: 6 biografías, 6 expedientes de 20 unidades y 1 síntesis anuales.
- `nobel build-recursos`: material integral, guía de evaluación y rúbrica por expediente, y cartera de verificación `docs/PENDIENTES.md`; protocolo en `docs/REVISION_EXTERNA.md`.
- `nobel check` audita ahora la estructura de cada expediente con unidades; los generadores del programa no sobrescriben páginas escritas a mano.

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`, idempotente).
- Guías: estudiante, formador, alcance, biografías, índice de documentación e historial de licencias.
- Workflows `security.yml` (gitleaks, bandit) y `enlaces.yml` (revisión mensual de enlaces externos); `.gitleaks.toml`, `.markdownlint-cli2.jsonc`, `.gitattributes`.

### Cambiado
- Matriz histórica, ruta y gráfica por década rediseñadas para verse completas y legibles al ancho de la página.
- Titularidad del copyright: Vladimir Acuña.

## [0.2.0] — 2026-12-17

### Añadido
- Catálogo oficial completo sincronizado: **688 ediciones (1901–2026), 1 028 galardonados**, versionado en `data/catalog/catalogo.json`.
- Estructura `premios/<disciplina>/<año>/<galardonado>/` con ficha oficial y mapa de 20 unidades para las 688 ediciones y 1 036 asignaciones.
- Programa de integración: 126 páginas por año, 13 por década y 4 de conexiones (múltiples Nobel, organizaciones, ediciones sin galardonados).
- Diagramas SVG generados desde los datos (portada, matriz histórica, premios por década, ruta).
- Sitio estático en GitHub Pages con portada, catálogo buscable y una página por año.
- Comandos `build-program`, `build-site`, `build-all` y `check`.
- Documentación estándar: AGENTS, SECURITY, CODE_OF_CONDUCT, SUPPORT, INSTALL, ROADMAP, licencias, plantillas de *issues* y PR.
- CI con validación de estructura, enlaces y cifras; despliegue automático del sitio.

### Cambiado
- `cobertura.csv` incluye estado de expediente y ruta de carpeta.

## [0.1.0] — 2026-10-13
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.
