<!-- cabecera:inicio -->
<div align="center">

# 🏗️ Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Arquitectura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.](../assets/diagramas/paginas/docs--arquitectura.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

```text
API oficial ──sync──▶ data/catalog/catalogo.json ──┬─scaffold──▶ premios/<disc>/<año>/<laureado>/
                                                   ├─build-program──▶ programa/ + assets/diagramas/*.svg
                                                   ├─build-site────▶ dist/sitio (GitHub Pages)
                                                   └─check─────────▶ estructura, enlaces y cifras
```

| Módulo (`src/nobel_program/`) | Responsabilidad |
|---|---|
| `api.py` | Cliente de NobelPrize.org API 2.1 con paginación, reintentos y validación |
| `catalog.py` | Normalización: edición ≠ asignación ≠ galardonado; slugs estables; estados de expediente |
| `scaffold.py` | Crea carpetas y fichas; **nunca** sobrescribe lo escrito a mano |
| `programa.py` | Páginas por año, década y conexiones |
| `visual.py` | Diagramas SVG derivados de los datos |
| `site.py` | Sitio estático sin JavaScript remoto |
| `validar.py` | Comprueba carpetas, enlaces internos y codificación |
| `cli.py` | Comandos `sync`, `scaffold`, `build-*`, `check`, `search`, `stats` |

## Decisiones de diseño

1. **Una fuente de verdad**: el catálogo. Todo lo demás se regenera.
2. **Marca de generación**: los archivos generados llevan `<!-- generado:... -->`. Sin marca = escrito a mano = intocable.
3. **Slugs estables**: la carpeta de un galardonado se deriva de su nombre; si hay colisión se añade su ID. Excepciones escritas a mano viven en `SLUG_OVERRIDES` (p. ej. `einstein`).
4. **Estado derivado del disco**: un expediente es «desarrollado» solo si existen sus 20 `unidad-NN.md`.
5. **Sin dependencias**: el proyecto corre en cualquier máquina con Python 3.11+.
6. **Sitio reproducible**: `dist/` no se versiona; el CI lo construye desde datos versionados, sin red.
