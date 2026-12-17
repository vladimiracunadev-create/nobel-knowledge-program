# Versión 0.1.0 — 13 de octubre de 2026

## Entregado y verificable

- Filosofía y estructura curricular para seis disciplinas y 11 roles profesionales.
- Pedagogía de 20 unidades y seis niveles, sin semestre ni horas obligatorias.
- Física 1921 (Albert Einstein): 20 lecciones efectivas en Markdown, un material integral, guía de evaluación y laboratorio Python reproducible.
- CLI de sincronización con API NobelPrize.org v2.1, paginación, validación de duplicados y separación premio/laureado/asignación.
- Script que genera índices de años premiados **solo cuando hay registros cargados** y no reemplaza archivos creados a mano.
- Matriz de 688 casillas año-categoría entre 1901 y 2026, etiquetadas «sin registro verificado» hasta sincronización real.
- HTML demostrativo local con cuatro fichas de prueba, explorador HTML generable desde API oficial, 10 pruebas de código.
- Política de fuentes, licencias, revisiones y protocolo crítico de «Lo que el Nobel no cuenta».

## Límites conocidos

- No se incluye el catálogo oficial en caché: no hubo acceso directo desde el entorno de generación a la API. Ejecutar el comando `sync` con internet para descargarlo.
- Solo Einstein tiene 20 unidades desarrolladas. Los índices del resto son metadata, no cursos terminados.
- Las lecciones están redactadas para enseñanza inicial y deben recibir revisión académica independiente antes de certificación externa.
- No hay agentes IA operativos, LMS, app móvil ni publicación en GitHub. El repositorio queda listo para que el usuario lo suba.
- El sitio `site/demo.html` contiene datos de ensayo deliberadamente simplificados, no sirve de referencia académica.
