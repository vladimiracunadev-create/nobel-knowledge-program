<!-- cabecera:inicio -->
<div align="center">

# 🛣️ Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.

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
![Mapa de la página: Fases de desarrollo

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
![Mapa de la página: ](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.](../assets/diagramas/paginas/programa--fases.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Biografías** | Una biografía de 3 000+ palabras por galardonado, enlazada con su expediente | `biografias/` (1 028 fichas; 1 redactada) | 🟡 en curso |
| **5 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década, **después** de la biografía | Lotes de una década | ⬜ |
| **6 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **7 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **8 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

0. **Biografía antes que expediente**: cada galardonado se estudia primero como persona en su época.
1. **Por década, empezando en 1901**: el orden cronológico permite que cada expediente cite a los anteriores y evita anacronismos.
2. **Dentro de un año, de menor a mayor dificultad de fuentes**: primero las ediciones con fuentes primarias abiertas y bien documentadas.
3. **Un lote = un año completo**, para poder integrarlo apenas termine.
4. **Un commit por expediente** y un commit separado por síntesis anual.

## Definición de «expediente desarrollado»

Un galardonado cuenta como desarrollado cuando:

- existen `unidad-01.md` … `unidad-20.md` en su carpeta;
- cada unidad tiene pregunta guía, explicación, ejemplo, actividad y evidencia;
- las fuentes primarias y secundarias son reales y localizables;
- se declara qué no pudo verificarse;
- pasa `python scripts/nobel.py check`.

El estado **revisado** exige además revisión externa de especialistas. Hoy ningún expediente lo tiene.

## Capacidad y ritmo

El programa no fija fechas: la calidad de cada expediente manda sobre el calendario. Cobertura documental (carpetas, fichas) y completitud pedagógica (unidades escritas) se miden por separado y nunca se mezclan en una misma cifra.
