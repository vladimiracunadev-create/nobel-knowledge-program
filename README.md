# Nobel Knowledge Program — Enciclopedia del Conocimiento Nobel

**Programa educativo abierto, multidisciplinario, autónomo y progresivo (1901–actualidad).**

> No basta con memorizar quién ganó: queremos comprender el problema original, los fundamentos, el método, la evidencia, sus límites, los desacuerdos y lo que podemos hacer con ese conocimiento.

**Estado actual: versión inicial funcional 0.1.0.** El repositorio incluye metodología, **11 rutas por rol**, seis disciplinas, una matriz histórica de cobertura, importador de **NobelPrize.org API 2.1**, un catálogo web estático generable, pruebas automatizadas y **un expediente piloto desarrollado (Einstein, Física 1921) con 20 unidades**. **NO** afirma que todos los expedientes Nobel estén desarrollados. El catálogo oficial completo **se obtiene ejecutando una sincronización con acceso a internet**; no viene precargado en este ZIP. Los archivos de prueba contienen datos de ejemplo y están expresamente identificados.

## 🎯 Objetivo del programa

**Explorar en profundidad cada Premio Nobel desde sus inicios (1901) hasta hoy**, explicando y describiendo de manera **clara y pedagógica** el trabajo, el problema, el método y el impacto de cada premio y cada laureado, **cubriendo todas las ciencias y disciplinas que el Nobel abarca**: Física, Química, Fisiología o Medicina, Literatura, Paz y Ciencias Económicas.

## 1. Propósito y principios

- Partir de cero y llegar a la investigación, sin duración ni semestres obligatorios.
- Mantener **cada premio**, **cada laureado** y **cada asignación** como entidades diferentes.
- Cubrir Física, Química, Fisiología o Medicina, Literatura, Paz y Ciencias Económicas.
- Integrar formación humanista, científica, tecnológica, histórica y ética.
- Demostrar aprendizajes con evidencias y proyectos, no solamente cuestionarios.
- Evaluar críticamente el reconocimiento Nobel; estudiar también trabajo no premiado.
- Distinguir la **fuente oficial**, interpretaciones académicas y análisis propios.

## 2. Empieza a estudiar ahora

**Ruta sin programación:** abre `premios/fisica/1921/einstein/README.md`, sigue las 20 unidades en orden o toma primero la guía de tu nivel en `docs/metodologia/niveles.md`. Realiza el laboratorio computacional solo si deseas experimentar; la lectura y ejercicios conceptuales son suficientes para comenzar.

**Ruta técnica sin npm/pnpm:** se utiliza Python 3.11+, sin librerías de ejecución externas. Con `uv` y conexión para resolver el backend de instalación:

```bash
uv sync
uv run python -m unittest discover -s tests -v
uv run nobel import-fixture  # SOLO demostración offline: 4 premios de ejemplo
uv run nobel stats
uv run nobel search "Einstein"
# Cuando tengas internet:
uv run nobel sync  # Obtiene todos los premios/laureados desde API oficial
uv run nobel build-site
uv run nobel scaffold  # genera SOLO índices de premios, no lecciones falsas
```

El archivo `site/catalogo.html` se abre en cualquier navegador. **Nunca uses `import-fixture` para afirmar que has cargado el catálogo completo.** La sincronización usa paginación, validaciones, manejo de errores y datos originales (no contenido generado por IA).

**Ejecución sin instalar nada, ideal sin red (Windows/macOS/Linux):**

```bash
python scripts/nobel.py import-fixture
python scripts/nobel.py search Einstein
python -m unittest discover -s tests  # definir PYTHONPATH=src o instalar el paquete
python premios/fisica/1921/einstein/laboratorios/fotoelectrico.py
# Si prefieres uv sin instalación del proyecto:
uv run --no-project python scripts/nobel.py import-fixture
```

Con internet disponible, `python scripts/nobel.py sync` también funciona sin instalación previa; solo necesita conectividad para consultar el API oficial. Sin uv, puedes instalar con `python -m pip install -e .` si lo deseas. Para ejecutar pruebas sin instalar en Windows PowerShell, usa `$env:PYTHONPATH='src'; python -m unittest discover -s tests -v`; en bash, `PYTHONPATH=src python -m unittest discover -s tests -v`. La instalación de paquete con `uv sync` sí requiere resolver `setuptools` en el primer uso.

## 3. Seis disciplinas

| Código | Disciplina | Forma principal de evidencia |
|---|---|---|
| phy | Física | Modelos, ecuaciones y experimentos |
| chem | Química | Reacciones, estructuras y reproducibilidad |
| med | Fisiología o Medicina | Estudios biológicos, ensayos y evaluación clínica |
| lit | Literatura | Lectura crítica, análisis textual y recepción histórica |
| pea | Paz | Documentos históricos, actuaciones y resultados comprobables |
| eco | Ciencias Económicas | Modelos, datos, identificación causal y discusión metodológica |

**Economía nace como premio en 1969**, no en 1901. Véase `docs/disciplinas/README.md`.

## 4. Modelo educativo de un expediente — 20 unidades

| U | Tema | U | Tema |
|---|---|---|---|
| 01 | Introducción y objetivos | 11 | Ejemplos y demostraciones |
| 02 | Contexto histórico | 12 | Validación y recepción |
| 03 | Galardonados y colaboradores | 13 | Reconocimiento Nobel |
| 04 | Estado del conocimiento anterior | 14 | Debates y controversias |
| 05 | Problema original | 15 | Limitaciones y revisiones |
| 06 | Fundamentos e hipótesis | 16 | Aplicaciones reales |
| 07 | Métodos | 17 | Conexiones con otros premios |
| 08 | Cronología | 18 | Ética e impacto social |
| 09 | Descubrimiento, obra o acción | 19 | Práctica y evaluación |
| 10 | Evidencia primaria | 20 | Síntesis y fuentes |

Los niveles son: **1 Descubrir · 2 Comprender · 3 Profundizar · 4 Aplicar · 5 Cuestionar · 6 Investigar**. Son niveles de **competencia**, no años académicos, y pueden recorrerse de modo no lineal con prerequisitos mínimos.

## 5. Rutas por rol (parte principal de este proyecto)

| Ruta | Pregunta orientadora | Producto de aprendizaje |
|---|---|---|
| Público general | ¿Por qué importa? | Explicación sencilla rigurosa |
| Estudiante | ¿Cómo se demuestra? | Ejercicios resueltos y proyecto |
| Docente | ¿Cómo se enseña? | Secuencia didáctica y rúbrica |
| Investigador | ¿Qué evidencia lo sustenta? | Estado del arte y réplica |
| Ingeniero/desarrollador | ¿Cómo se implementa? | Simulación o prototipo |
| Salud | ¿Qué cambia en la práctica clínica? | Revisión crítica con cautelas |
| Economista/administrador | ¿Qué decisiones mejora? | Evaluación de política o modelo |
| Escritor/humanista | ¿Qué significa culturalmente? | Ensayo o comentario textual |
| Historiador/politólogo | ¿Qué contexto lo explica? | Análisis de fuentes primarias |
| Emprendedor | ¿Se transfiere a un producto? | Hipótesis y análisis responsable |
| IA/datos | ¿Qué conexiones computacionales abre? | Experimento reproducible y auditoría |

Las rutas completas, criterios de selección y puntos de entrada están en **[`docs/rutas-por-rol/README.md`](docs/rutas-por-rol/README.md)**. Un Nobel puede aparecer en varias rutas sin copiar los expedientes.

## 6. Catálogo: qué significa «completo»

- `data/catalog/cobertura.csv`: matriz de **casillas año/categoría** (1901–2026), NO lista de ganadores. `sin_registro_verificado` no implica ausencia histórica de premio.
- `data/catalog/catalogo.json`: se genera a partir de API oficial con `nobel sync`; incluye premios y laureados, fuentes y fecha de extracción UTC.
- `site/catalogo.html`: visualizador estático generado después de importar. `site/demo.html`: vista local con solo cuatro ejemplos claramente etiquetados.
- `tests/fixtures/api_sample.json`: **solo** casos sintéticos/simplificados de prueba, no una copia exacta de la API ni catálogo completo.
- `data/examples/ejemplo_1921_einstein.json`: ficha didáctica semilla contrastada con NobelPrize.org.

Un premio Nobel puede ser compartido y un laureado puede obtener más de un premio: no confundimos 633 premios concedidos entre 1901–2025 con número de personas distintas. Fuente: [histórico Nobel oficial](https://www.nobelprize.org/prizes/list/all-nobel-prizes/). Los premios 2026 ya han sido anunciados al 13 de octubre de 2026, y el importador permite incorporar los últimos registros cuando la API los refleje.

## 7. Investigación y control de calidad

Antes de calificar un expediente como «revisado» deben existir: (a) al menos una fuente primaria localizable, (b) evidencia secundaria independiente y actual, (c) explicación por niveles, (d) actividades con respuestas o rúbricas, (e) discusión de límites, (f) autor, revisor, fecha y versión. Más información: `docs/investigacion/criterios-editoriales.md`.

Una pieza creada por IA queda marcada como **borrador pendiente de verificación humana** y nunca inventa citas. «Sin Nobel» no equivale a «sin mérito». Véase `docs/investigacion/lo-que-el-nobel-no-cuenta.md`.

## 8. Estado y hoja de ruta

| Entregable | Estado actual |
|---|---|
| Arquitectura documental y roles | Incluido |
| Metodología, seis niveles y 20 unidades | Incluido |
| Importador API oficial y pruebas | Incluido; requiere conectividad para la carga total |
| Matriz histórica de cobertura 1901–2026 | Incluida, con estados pendientes honestos |
| Portal navegable por categoría/búsqueda | Generable offline desde el catálogo disponible |
| Einstein 1921: expediente integral | Piloto con 20 unidades, laboratorio y evaluación |
| Todos los demás premios | **Pendiente de desarrollo académico** |
| Revisión externa interdisciplinaria | Pendiente |

## 9. Organización

`docs/` = método, disciplinas, roles y criterios de revisión. `premios/<disciplina>/<año>/<laureado>/` = expedientes. `src/` = importación y portal. `tests/` = pruebas de normalización. `scripts/` = auditoría del contenido. `data/` = catálogo y recursos. `proyectos/` = propuestas interdisciplinarias. No necesitas rediseñar la estructura al sumar años o premios.

## 10. Fuentes oficiales y licencia

- [API NobelPrize.org v2.1](https://www.nobelprize.org/organization/developer-zone-2/)
- [Listado histórico oficial](https://www.nobelprize.org/prizes/list/all-nobel-prizes/)
- [Premio Física 1921: Einstein](https://www.nobelprize.org/prizes/physics/1921/summary/)

Código, documentación original y material propio del repositorio: **MIT**. **No** se relicencian obras literarias, fotografías, discursos, publicaciones ni material de terceros. Las motivaciones originales de premios tienen su fuente y deben usarse conforme a las condiciones aplicables. Este proyecto educativo es independiente y no está avalado ni afiliado a Nobel Prize Outreach o Fundación Nobel.

**Contribuir:** consulta `CONTRIBUTING.md`, utiliza las plantillas y respeta revisión crítica, protección de datos y atribución.
