<div align="center">

# 🏅 Nobel Knowledge Program

![Portada del programa](assets/diagramas/portada.svg)

## **688 ediciones · 126 años · 1 028 galardonados · 6 disciplinas · de 1901 a hoy**

**Enciclopedia pedagógica del conocimiento Nobel: programa educativo abierto, multidisciplinario y progresivo en español.**

[![CI](https://github.com/vladimiracunadev-create/nobel-knowledge-program/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/nobel-knowledge-program/actions/workflows/ci.yml)
[![Sitio](https://github.com/vladimiracunadev-create/nobel-knowledge-program/actions/workflows/pages.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/nobel-knowledge-program/actions/workflows/pages.yml)

[![Ediciones](https://img.shields.io/badge/ediciones-688%20·%201901–2026-7c5cff?style=for-the-badge)](premios/README.md)
[![Disciplinas](https://img.shields.io/badge/disciplinas-6-2e8b57?style=for-the-badge)](docs/disciplinas/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=for-the-badge)](README.md)
[![Versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-7c5cff?style=for-the-badge)](LICENSE-CONTENT.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)

[![Python](https://img.shields.io/badge/Python-3.11%2B%20sin%20dependencias-3776AB?style=flat-square&logo=python&logoColor=white)](INSTALL.md)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-sitio%20vivo-222?style=flat-square&logo=githubpages&logoColor=white)](https://vladimiracunadev-create.github.io/nobel-knowledge-program/)
[![Datos](https://img.shields.io/badge/datos-NobelPrize.org%20API%202.1-black?style=flat-square)](DATA_LICENSES.md)

[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa por año](programa/README.md) ·
[🗓️ Años](programa/anios/README.md) ·
[🗂️ Décadas](programa/decadas/README.md) ·
[🔗 Conexiones](programa/conexiones/README.md) ·
[🧭 Rutas por rol](docs/rutas-por-rol/README.md) ·
[🔎 Sitio web](https://vladimiracunadev-create.github.io/nobel-knowledge-program/) ·
[📚 Fuentes](docs/FUENTES.md) ·
[📖 Glosario](docs/GLOSARIO.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md) ·
[🗺️ Roadmap](ROADMAP.md) ·
[🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> No basta con memorizar quién ganó: queremos comprender el problema original, los fundamentos, el método, la evidencia, sus límites, los desacuerdos y lo que podemos hacer con ese conocimiento.

## 🎯 Objetivo del programa

**Explorar en profundidad cada Premio Nobel desde sus inicios (1901) hasta hoy**, explicando y describiendo de manera **clara y pedagógica** el trabajo, el problema, el método y el impacto de cada premio y cada laureado, **cubriendo todas las ciencias y disciplinas que el Nobel abarca**: Física, Química, Fisiología o Medicina, Literatura, Paz y Ciencias Económicas.

Para lograrlo, el programa estudia **cada caso a fondo** (un expediente de 20 unidades por galardonado) y luego **integra los casos año por año**, para entender qué une y qué separa a las disciplinas en cada momento de la historia.

## 📌 Estado actual — versión 0.2.0

| Capa | Estado | Cifra |
|---|:---:|---|
| Catálogo oficial importado (API NobelPrize.org 2.1) | ✅ | 688 ediciones · 1 028 galardonados · 1 036 asignaciones |
| Carpeta y ficha oficial por edición | ✅ | 688 (`premios/<disciplina>/<año>/`) |
| Espacio por galardonado con mapa de 20 unidades | ✅ | 1 036 (`premios/<disciplina>/<año>/<galardonado>/`) |
| Programa de integración por año, década y conexiones | ✅ | 126 años · 13 décadas · 4 índices de conexiones |
| Sitio web, diagramas y CI | ✅ | GitHub Pages, 4 diagramas SVG, validación automática |
| **Expedientes de 20 unidades desarrollados** | 🟡 | **1 de 1 036** (piloto Einstein, Física 1921) |
| Revisión externa por especialistas | ⬜ | 0 |

> **Honestidad editorial.** Que exista una carpeta con su ficha oficial **no** significa que el premio esté explicado en profundidad: eso ocurre cuando se escriben las 20 unidades. La cobertura documental (estructura) y la completitud pedagógica (contenido) se miden por separado.

## 🗂️ Estructura creada para cada Nobel

```text
premios/
└── <disciplina>/            fisica · quimica · medicina · literatura · paz · economia
    ├── README.md            índice de todos los años de la disciplina
    └── <año>/
        ├── README.md        ficha oficial del premio (galardonados, motivación, fuente)
        └── <galardonado>/
            └── README.md    ficha oficial + mapa de las 20 unidades (estado ⬜ → ✅)
programa/
├── anios/AAAA.md            integración del año: premios, preguntas y tareas de síntesis (126)
├── decadas/NNNNs.md         lectura por década (13)
└── conexiones/              más de un Nobel · organizaciones · ediciones sin galardonados
```

![Matriz histórica de premios Nobel](assets/diagramas/matriz-cobertura.svg)

![Premios por década](assets/diagramas/premios-por-decada.svg)

## 📅 Programa de integración por año

Cada año reúne trabajos de distintas disciplinas en un mismo momento histórico. El [programa](programa/README.md) los estudia en dos niveles —el **caso** (20 unidades) y el **año** (línea de tiempo, mapa de conexiones, síntesis transversal, evaluación integradora)— siguiendo el [método de integración](programa/METODO-DE-INTEGRACION.md) y las [fases de desarrollo](programa/FASES.md).

![Ruta de desarrollo](assets/diagramas/ruta-del-programa.svg)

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

- `data/catalog/catalogo.json`: catálogo **oficial completo**, importado con `nobel sync` (fuente, fecha de consulta UTC, 688 ediciones, 1 028 galardonados).
- `data/catalog/cobertura.csv`: una fila por edición con su estado, el estado del expediente (`desarrollado` / `andamiaje` / `sin_laureados`) y la ruta de su carpeta.
- Una edición **sin galardonados** (49) figura así en el registro oficial; no se interpreta por su cuenta: se estudia en [conexiones](programa/conexiones/sin-galardonados.md).
- `tests/fixtures/api_sample.json`: casos de prueba, no catálogo. `data/examples/ejemplo_1921_einstein.json`: ficha semilla contrastada con NobelPrize.org.

Un premio puede ser compartido y un laureado puede ganar más de un premio: no confundimos los **633 premios concedidos entre 1901 y 2025** (más 6 de 2026) con el número de personas distintas (1 028 galardonados, de ellos 28 organizaciones). Ver [fuente oficial](https://www.nobelprize.org/prizes/list/all-nobel-prizes/).

## 7. Investigación y control de calidad

Antes de calificar un expediente como «revisado» deben existir: (a) al menos una fuente primaria localizable, (b) evidencia secundaria independiente y actual, (c) explicación por niveles, (d) actividades con respuestas o rúbricas, (e) discusión de límites, (f) autor, revisor, fecha y versión. Más información: `docs/investigacion/criterios-editoriales.md`.

Una pieza creada por IA queda marcada como **borrador pendiente de verificación humana** y nunca inventa citas. «Sin Nobel» no equivale a «sin mérito». Véase `docs/investigacion/lo-que-el-nobel-no-cuenta.md`.

## 8. Estado y hoja de ruta

Ver [ROADMAP.md](ROADMAP.md), [fases del programa](programa/FASES.md) y [CHANGELOG.md](CHANGELOG.md). Resumen: estructura, catálogo, programa por año, sitio y CI están completos; el trabajo editorial pendiente es desarrollar los 1 035 expedientes restantes, década por década, y revisarlos externamente.

## 9. Organización del repositorio

| Carpeta | Contenido |
|---|---|
| `premios/` | Una carpeta por disciplina, año y galardonado |
| `programa/` | Integración por año, década y conexiones, método y fases |
| `docs/` | Metodología, rutas por rol, disciplinas, criterios, glosario, FAQ, fuentes |
| `data/` | Catálogo oficial y matriz de cobertura |
| `assets/diagramas/` | Diagramas SVG generados desde los datos |
| `src/`, `scripts/`, `tests/` | Importador, generadores, validación y pruebas (Python sin dependencias) |
| `.github/` | CI, despliegue a GitHub Pages, plantillas de *issues* y PR |
| `proyectos/` | Propuestas interdisciplinarias |

Comandos: `nobel sync` (actualizar catálogo) · `nobel build-all` (carpetas + programa + diagramas + sitio) · `nobel check` (estructura, enlaces y cifras) · `nobel search <texto>` · `nobel stats`. Más en [INSTALL.md](INSTALL.md) y [arquitectura](docs/ARQUITECTURA.md).

## 10. Fuentes oficiales, licencias y gobernanza

- [API NobelPrize.org v2.1](https://www.nobelprize.org/about/developer-zone-2/) · [Listado histórico oficial](https://www.nobelprize.org/prizes/list/all-nobel-prizes/) · [Física 1921: Einstein](https://www.nobelprize.org/prizes/physics/1921/summary/)
- **Código:** MIT ([LICENSE](LICENSE)). **Contenido pedagógico:** CC BY-NC-SA 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)). **Datos:** [DATA_LICENSES.md](DATA_LICENSES.md). **Terceros:** [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). **Auditoría:** [LICENSING_AUDIT.md](LICENSING_AUDIT.md).
- No se relicencian obras literarias, fotografías, discursos, publicaciones ni material de terceros. Este proyecto es independiente y no está avalado ni afiliado a la Fundación Nobel ([marcas y descargos](TRADEMARKS.md)).
- [Estándar de desarrollo](AGENTS.md) · [Seguridad](SECURITY.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Ayuda](SUPPORT.md) · [Contribuir](CONTRIBUTING.md)
