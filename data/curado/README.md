# Datos curados

`laureados.csv` alimenta la tabla «Qué puedes leer hoy» del [README](../../README.md). Se mantiene a mano; al añadir años nuevos hay que añadir sus filas.

| Columna | Qué contiene | Origen |
|---|---|---|
| `pais_nacimiento` | País actual del lugar de nacimiento (código ISO) | API oficial `api.nobelprize.org/2.1` (CC0), campo `countryNow` |
| `entonces` | Estado o región al nacer, si difería | Misma API, campo `country` |
| `nacionalidades` | Nacionalidad o nacionalidades al recibir el premio | Curaduría a partir de las biografías y referencias generales. La API no la publica: **pendiente de verificación externa** |

Excepción: para Max Planck, nacido en Kiel, la API indica «Schleswig»; se corrige a Holstein, el ducado al que pertenecía la ciudad.

La edad no se guarda: se calcula a 10 de diciembre del año del premio con la fecha de nacimiento del catálogo.
