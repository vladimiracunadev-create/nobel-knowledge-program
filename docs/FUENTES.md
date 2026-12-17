# 📚 Fuentes

[🏠 Inicio](../README.md) · [🗃️ Licencias de datos](../DATA_LICENSES.md) · [📐 Estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md)

## Fuente oficial de datos

| Fuente | Uso | Enlace |
|---|---|---|
| NobelPrize.org — API 2.1 | Ediciones, galardonados, porciones, motivaciones | <https://www.nobelprize.org/about/developer-zone-2/> |
| Fichas de cada premio | Verificación de cada edición | `https://www.nobelprize.org/prizes/<categoría>/<año>/summary/` |
| Fichas de galardonados | Biografía oficial, discurso y conferencia Nobel | `https://www.nobelprize.org/laureate/<id>` |

El catálogo registra la fecha y hora de consulta (`meta.consultado_utc`). Para actualizarlo: `python scripts/nobel.py sync`.

## Jerarquía de fuentes para los expedientes

1. **Primarias**: artículos originales (con DOI), discursos y conferencias Nobel, cartas, obras literarias en lengua original, actas y tratados.
2. **Oficiales**: información avanzada del jurado (*Scientific Background*, *Presentation Speech*) y archivo de la Fundación Nobel.
3. **Secundarias**: historiografía, biografías académicas, revisiones. Se contrastan entre sí.
4. **Divulgación**: solo como apoyo, nunca como única prueba.

Plantilla de registro de fuentes: [PLANTILLA_FUENTES.yml](PLANTILLA_FUENTES.yml).
