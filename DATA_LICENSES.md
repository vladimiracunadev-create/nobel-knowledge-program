# 🗃️ Licencias de datos

[🏠 Inicio](README.md) · [📜 Contenido](LICENSE-CONTENT.md) · [📦 Terceros](THIRD_PARTY_NOTICES.md) · [🔎 Auditoría](LICENSING_AUDIT.md)

| Dato | Origen | Licencia | Dónde está |
|---|---|---|---|
| Ediciones, galardonados, porciones, motivaciones, fechas | [NobelPrize.org API 2.1](https://www.nobelprize.org/about/developer-zone-2/) | CC0 1.0 según la Fundación Nobel (verificar los términos vigentes antes de reutilizar) | `data/catalog/catalogo.json` |
| Matriz de cobertura (año × disciplina) | Derivada del catálogo | Igual que el contenido propio (CC BY-NC-SA 4.0) | `data/catalog/cobertura.csv` |
| Muestras de prueba | Escritas para este repositorio | MIT | `tests/fixtures/`, `data/examples/` |

## Reglas

1. Los datos oficiales se **citan y enlazan**; no se mezclan con texto propio sin marcar su origen.
2. Las motivaciones se conservan en su **idioma original (inglés)**; cualquier traducción se rotula como traducción propia.
3. Se registra la fecha de consulta en `catalogo.json` (`meta.consultado_utc`).
4. Ausencia de datos **no** significa ausencia de premio; ver la política en [data/catalog/README.md](data/catalog/README.md).
