# 🛣️ Fases de desarrollo

[🏠 Inicio](../README.md) · [📅 Programa](README.md) · [🧭 Método](METODO-DE-INTEGRACION.md) · [🗺️ Hoja de ruta](../ROADMAP.md)

## Fases

| Fase | Objetivo | Entregable | Estado |
|---|---|---|:---:|
| **0 · Catálogo** | Importar todas las ediciones y galardonados desde la fuente oficial | `data/catalog/catalogo.json`, matriz de cobertura | ✅ |
| **1 · Estructura** | Una carpeta por edición y por galardonado, con ficha y mapa de 20 unidades | `premios/` completo (688 ediciones) | ✅ |
| **2 · Programa por año** | Página de integración por año, década y conexiones | `programa/` completo (126 años) | ✅ |
| **3 · Piloto** | Un expediente completo con laboratorio y evaluación | Einstein, Física 1921 | ✅ (pendiente de revisión externa) |
| **4 · Expedientes por lote** | Desarrollar expedientes de 20 unidades, década por década | Lotes de una década | ⬜ en curso |
| **5 · Integración anual** | Síntesis transversal por año, a medida que sus expedientes se completan | `programa/anios/AAAA.md` completados | ⬜ |
| **6 · Revisión** | Revisión por especialistas de cada disciplina y corrección pública | Estado `revisado` por expediente | ⬜ |
| **7 · Cierre de década** | Lectura de tendencias de cada década | `programa/decadas/*.md` completados | ⬜ |

## Orden de trabajo recomendado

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
