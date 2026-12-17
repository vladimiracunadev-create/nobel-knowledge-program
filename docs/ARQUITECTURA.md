# 🏗️ Arquitectura

[🏠 Inicio](../README.md) · [📅 Programa](../programa/README.md) · [🛠️ Instalación](../INSTALL.md)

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
