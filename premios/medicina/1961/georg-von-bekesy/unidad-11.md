# Expediente Nobel Medicina 1961 · von Békésy

## Unidad 11 — Ejemplos: mapa de frecuencias, decibelios y palancas

Tres problemas graduados. Los valores anatómicos son aproximaciones de manual, y el resultado no sirve para juzgar ningún oído concreto.

**1. Ganancia del oído medio.** Supón un área efectiva de tímpano de 55 mm², una ventana oval de 3,2 mm² y una palanca de 1,3. La presión se multiplica por (55/3,2)×1,3 ≈ 22. En decibelios, 20·log₁₀(22) ≈ 27 dB. *Error común:* usar 10·log₁₀, que corresponde a potencias, no a presiones.

**2. Posición y frecuencia.** Una fórmula empírica posterior a Békésy, atribuida a Donald Greenwood, aproxima en humanos f = 165,4·(10^(2,1x) − 0,88), donde x es la fracción de longitud medida desde el ápice. No la verifiqué en el artículo original (`⚠️ pendiente de verificación`).

| x | Frecuencia aproximada |
|---:|---:|
| 0 (ápice) | 20 Hz |
| 0,25 | 415 Hz |
| 0,5 | 1,7 kHz |
| 0,75 | 6 kHz |
| 1 (base) | 20,7 kHz |

Observa que tramos iguales de membrana no cubren intervalos iguales en hercios: el mapa es aproximadamente logarítmico en buena parte de su recorrido. *Error común:* medir x desde la base.

**3. Extrapolar desde 140 dB.** De 0 a 140 dB la presión cambia en un factor 10^(140/20) = 10 millones. Si un sistema lineal moviera la membrana 1 micrómetro a 140 dB (valor hipotético, elegido para el cálculo), a 0 dB la movería 10⁻¹³ m, unas mil veces menos que el diámetro de un átomo. Si el oído vivo comprime, amplificando más lo débil, el movimiento real en el umbral es mayor que el extrapolado. *Error común:* creer que el cálculo lineal es una medición.

**Pregunta:** ¿por qué el tercer resultado debería despertar sospechas sobre el supuesto de linealidad?

**Actividad:** repite el segundo problema para x = 0,6 y comprueba que el valor cae entre 1,7 y 6 kHz. **Evidencia:** cálculo escrito (≈ 2,8 kHz). **Fuentes:** cálculos propios; valores de manual; Duke (2002) para los 140 dB.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1960s/georg-von-bekesy.md)
