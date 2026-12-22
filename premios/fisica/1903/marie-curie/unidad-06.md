# Expediente Nobel Física 1903 · Curie

## Unidad 06 — Fundamentos: actividad, vida media y unidades

Para razonar con la radiactividad hacen falta cuatro conceptos, expuestos con las ideas de hoy y marcando qué sabían los Curie.

**Actividad.** Es el número de desintegraciones por segundo de una muestra; se mide en becquerel (Bq, una desintegración por segundo). La unidad histórica, el **curie**, se definió en 1910 como la cantidad de emanación (radón) en equilibrio con un gramo de radio, y hoy equivale a 3,7 × 10¹⁰ Bq. En 1898 se medía una cantidad proporcional (la corriente de ionización), no un número de desintegraciones.

**Vida media.** Es el tiempo en que la actividad de una cantidad de un isótopo se reduce a la mitad. Es una propiedad de cada isótopo. Los Curie no disponían de una teoría de la vida media (llegaría con Rutherford y Soddy); sí observaban que la actividad del polonio disminuía con el tiempo. Datos modernos: radio-226 ≈ 1 600 años, polonio-210 ≈ 138 días, uranio-238 ≈ 4,47 × 10⁹ años.

**Cálculo de control.** Con N = 6,022 × 10²³ / 226 átomos por gramo de radio-226 y λ = ln 2 / T½, la actividad de un gramo resulta A = λN ≈ 3,66 × 10¹⁰ Bq, dentro del 1 % del valor de la definición histórica (3,7 × 10¹⁰). El cálculo se verificó con Python y usa datos modernos.

**Equilibrio secular.** En un mineral de uranio antiguo, el radio se produce por la cadena de desintegración del uranio y se desintegra a su vez; con el tiempo, ambos alcanzan un equilibrio en que sus actividades son iguales. De eso se sigue que la relación entre átomos de radio y de uranio es T½(Ra)/T½(U) ≈ 1 600 / 4,468 × 10⁹ ≈ 3,6 × 10⁻⁷. Por masa (226/238), unos 3,4 × 10⁻⁷ g de radio por gramo de uranio. Es un cálculo moderno: los Curie no conocían la cadena.

**Ionización.** La radiación arranca electrones de las moléculas del aire; el aire ionizado conduce una corriente minúscula. Es el principio del instrumento de Marie.

**Pregunta:** ¿por qué el polonio, aun siendo mucho más activo por gramo que el radio, es más difícil de estudiar en un laboratorio de 1900?

**Actividad:** calcula la fracción de polonio-210 que queda tras 8 meses (tomando 243,5 días y T½ = 138,4 días) y compárala con la del radio-226 en el mismo lapso. **Evidencia:** los dos resultados (≈ 29,5 % y ≈ 99,97 %) con la fórmula usada. **Fuentes:** Wikipedia, «Radium» y «Polonium» (curie, definiciones); constantes modernas estándar (`⚠️ pendiente de verificación` contra tablas oficiales).

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/marie-curie.md)
