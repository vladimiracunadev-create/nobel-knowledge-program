<!-- cabecera:inicio -->
<div align="center">

# 📝 Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
![Mapa de la página: Registro de cambios

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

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
![Mapa de la página: ](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
- Versión inicial: metodología, 11 rutas por rol, importador API 2.1, expediente piloto Einstein 1921.](assets/diagramas/paginas/changelog.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.3.0] — 2026-12-17

### Añadido
- **Biografías**: `biografias/<década>/<nombre>.md` para los 1 028 galardonados (fichas pendientes con estructura, datos oficiales y línea de vida), índices por década y `data/catalog/biografias.csv`. Meta: 3 000+ palabras por biografía, escritas antes del expediente.
- Biografía piloto de **Albert Einstein** (≈ 4 000 palabras, con fuentes).
- Enlaces bidireccionales biografía ↔ expediente, validados por `nobel check` (incluye el mínimo de palabras).
- **Diagramas SVG** para todo el material pedagógico: línea de vida por galardonado (1 028), figura por año (126) y por década (13), mapa de las 20 unidades y mapa de cada página de documentación. Ancho ≤ 900, tipografía ≥ 14 px, interpretados en el texto.
- Cabecera estándar (título, insignias, navegación) y figura en todas las páginas de documentación (`nobel build-docs`).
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
