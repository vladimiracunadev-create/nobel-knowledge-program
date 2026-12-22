# Expediente Nobel Física 1927 · Wilson

## Unidad 06 — Fundamentos: adiabática, sobresaturación y núcleos

**Saturación.** El aire admite como máximo cierta presión de vapor de agua, que crece mucho con la temperatura. La sobresaturación es la razón entre la presión de vapor presente y la de saturación; si vale 4, hay cuatro veces más vapor del que correspondería.

**Expansión adiabática.** Si el volumen aumenta muy deprisa, el gas trabaja y se enfría sin recibir calor. Para un gas ideal, T₂ = T₁ (V₁/V₂)^(γ−1), y la presión de cada componente cae como (V₁/V₂)^γ. Con γ ≈ 1,4 para el aire y saturación inicial a 18 °C, un cálculo aproximado (hecho para este texto en Python) da:

| V₂/V₁ | Temperatura final | Sobresaturación |
|---:|---:|---:|
| 1,25 | −6,9 °C | 4,1 |
| 1,31 | −11,8 °C | 5,7 |
| 1,38 | −17,2 °C | 8,2 |

Son estimaciones: usan una fórmula empírica de saturación extrapolada bajo cero y desprecian el calor que libera la condensación. Aun así reproducen los órdenes «cuádruple, séxtuple y óctuple» que recoge la biografía enciclopédica.

**Núcleos.** Una gota muy pequeña se evapora porque su superficie curva favorece la salida de moléculas. Sobre una gota existe un radio crítico: por debajo se evapora y por encima crece. Con sobresaturación 4, la fórmula de Kelvin da para gotas sin carga un radio crítico de unas 9 diezmilésimas de micrómetro (0,9 nm), apenas unas moléculas de ancho.

**Iones.** Un ion atrae moléculas de agua, que son polares, y su campo compensa parte de la energía superficial. Por eso un ion baja la barrera y permite que la gota nazca con menos sobresaturación que en aire sin cargas.

Supuesto central del método: **cada ion atrapado produce una gota** allí donde estaba. Si las gotas se desplazan o se forman sobre otras cosas, la imagen deja de ser fiel.

**Pregunta:** ¿por qué hace falta a la vez enfriar el aire y ofrecer una semilla?

**Actividad:** calcula con la fórmula de T₂ la temperatura final para V₂/V₁ = 1,28 partiendo de 18 °C (291 K) y compara con las filas vecinas.

**Evidencia:** el cálculo escrito paso a paso (resultado esperado: cerca de −9 °C) y una frase sobre los supuestos usados.

**Fuentes:** Encyclopedia.com (Turner); cálculo propio con Python; termodinámica estándar.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/c-t-r-wilson.md)
