# Portal estático

Este directorio se utiliza para generar la página `catalogo.html` con `uv run nobel sync` o `uv run nobel build-site` después de contar con `data/catalog/catalogo.json`.

**No requiere npm, pnpm ni servidor.** Abre el HTML directamente en un navegador. Usa búsqueda client-side por año, galardonados y motivos. No incluye código externo. La página se genera desde los datos del catálogo, no desde fichas biográficas creadas con IA.

Para una demostración de las herramientas sin conectividad utiliza `uv run nobel import-fixture`. La salida de ese comando no corresponde al catálogo histórico completo.
