# Catálogo y cobertura

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.
