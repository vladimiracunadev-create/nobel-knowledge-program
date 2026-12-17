# Estándar permanente de desarrollo pedagógico

Estas reglas aplican a toda creación, revisión o ampliación de expedientes, años y décadas del programa.

## Principio central

El repositorio es un programa profesional de aprendizaje, no un índice de ganadores. Cada expediente debe permitir comprender el problema, el método, la evidencia, los límites y el impacto del trabajo premiado, sin depender de afirmaciones vacías. El expediente piloto `premios/fisica/1921/einstein` es la referencia de tono y construcción.

## Contenido

- Explicar desde primeros principios: qué es, cómo funciona, por qué importa, cómo se relaciona con lo anterior, cómo se aplica y cuáles son sus límites.
- Desarrollar causas, mecanismos y consecuencias; no enumerar siglas ni títulos de obras.
- Interpretar cada diagrama dentro del texto. Un gráfico decorativo se elimina.
- Incluir práctica reproducible, criterios de verificación, errores comunes y preguntas que obliguen a razonar.
- Adaptar la pedagogía a la disciplina (ver `docs/metodologia/20-unidades.md`); no aplicar la misma plantilla a Física y a Literatura.
- No considerar terminado un expediente por su extensión: debe cubrir las 20 unidades y superar revisión cualitativa.

## Fuentes y veracidad

- **No inventar** datos, citas, fechas, experimentos, estados ni consensos. Lo no verificado se marca como pendiente.
- Priorizar fuentes primarias (artículos originales, discursos Nobel, archivos, obras) y fuentes oficiales de la Fundación Nobel.
- Indicar qué afirmación respalda cada fuente; nada de bibliografía decorativa.
- Distinguir hechos documentados, interpretaciones académicas, inferencias pedagógicas y análisis propio.
- Año del premio ≠ año de la ceremonia ≠ año del trabajo reconocido: indicarlos siempre.
- No reproducir obras protegidas: se citan y se enlazan.

## Estado y cifras

- Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades) se miden por separado.
- «Desarrollado» exige las 20 unidades; «revisado», además revisión externa. No usar «completo» fuera de esos criterios.
- Las cifras del README se derivan del catálogo y de `python scripts/nobel.py check`; no se escriben a mano.

## Código y datos

- Python ≥ 3.11 sin dependencias de ejecución. Todo cambio de código se acompaña de pruebas ejecutadas.
- Los generadores nunca sobrescriben archivos sin la marca `generado:` (lo escrito a mano se conserva).
- No inventar ausencias: «sin registro» no equivale a «premio no concedido».
- Nombres neutrales, privacidad y licencias respetadas. No publicar datos personales no incluidos en la fuente oficial.

## Publicación

- Validar con `python scripts/nobel.py check` y las pruebas antes de publicar.
- Un commit por expediente y otro por síntesis anual; no mezclar cambios ajenos.
- No crear releases de GitHub sin autorización expresa.
