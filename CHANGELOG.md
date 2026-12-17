# 📝 Registro de cambios

[🏠 Inicio](README.md) · [🗺️ Hoja de ruta](ROADMAP.md)

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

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
