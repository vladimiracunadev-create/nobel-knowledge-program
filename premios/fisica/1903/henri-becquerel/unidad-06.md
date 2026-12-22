# Expediente Nobel Física 1903 · Becquerel

## Unidad 06 — Fundamentos: actividad, desintegración y unidades

Para razonar sobre la radiactividad hacen falta cuatro ideas que Becquerel no tenía en 1896, pero que dan sentido a su hallazgo.

**1. Núcleo inestable.** Un radionúclido es un tipo de átomo cuyo núcleo no es estable y se transforma emitiendo radiación. Cada transformación es un evento aleatorio individual; en conjunto, siguen una ley estadística.

**2. Ley exponencial.** Si hay *N* núcleos y cada uno tiene probabilidad λ por unidad de tiempo de desintegrarse, la actividad es A = λN y el número disminuye según N(t) = N₀·e^(−λt). La **semivida** T½ cumple λ = ln 2 / T½. Después de n semividas queda la fracción 1/2ⁿ.

**3. Actividad.** La actividad es el número de desintegraciones por segundo. Su unidad es el **becquerel** (Bq): 1 Bq = 1 s⁻¹. El curie, su antecesor, equivale a 1 Ci = 3,7 × 10¹⁰ Bq (en su definición de 1910, la emanación en equilibrio con un gramo de radio).

**4. Actividad no es dosis.** El becquerel mide cuántos eventos ocurren por segundo. El gray (Gy) mide energía absorbida por kilogramo; el sievert (Sv) pondera esa dosis por su efecto biológico. Una fuente de alta actividad puede dar poca dosis si está lejos o blindada.

**Verificación numérica.** Con T½(Ra-226) ≈ 1600 años y T½(U-238) ≈ 4,468 × 10⁹ años (valores de tablas habituales, `⚠️ pendiente de verificación` con una tabla actual), calculamos con Python la actividad específica: λ = ln 2 / T½ y A/m = λ·N_A/M. Resultados: Ra-226 ≈ 3,66 × 10¹⁰ Bq/g (≈ 0,99 Ci, consistente con la definición original del curie) y U-238 ≈ 1,24 × 10⁴ Bq/g. El cociente es ≈ 2,9 × 10⁶. Ese factor explica por qué el radio, aislado por los Curie, era millones de veces más activo que el uranio de Becquerel.

**Pregunta:** si un material tiene semivida de 4,468 × 10⁹ años, ¿por qué su actividad por gramo es mucho menor que la de otro con semivida de 1600 años?

**Actividad:** repite el cálculo de actividad específica para un tercer nucleido de tu elección usando datos de una tabla publicada, y compara. **Evidencia:** el cálculo paso a paso con unidades. **Fuentes:** Wikipedia, «Becquerel (unit)» y «Radioactive decay» (orientación); cálculo propio con constantes estándar.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/henri-becquerel.md)
