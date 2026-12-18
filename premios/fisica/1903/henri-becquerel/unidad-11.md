# Expediente Nobel Física 1903 · Becquerel

## Unidad 11 — Ejemplos: actividad, semividas y órdenes de magnitud

Los ejemplos siguientes se calcularon con Python y se comprobaron a mano; los valores de semivida son los de tablas estándar (`⚠️ pendiente de verificación` con una tabla actual).

**Ejemplo 1: fracción que queda.** Tras n semividas queda 1/2ⁿ: 1 → 50 %; 2 → 25 %; 3 → 12,5 %; 5 → 3,125 %; 10 → 0,0977 %. Error común: creer que después de dos semividas «ya no queda nada».

**Ejemplo 2: actividad específica.** Con λ = ln 2 / T½ y A/m = λ·N_A/M: para Ra-226 (T½ ≈ 1600 años, M = 226 g/mol) se obtiene ≈ 3,66 × 10¹⁰ Bq/g, es decir ≈ 0,99 Ci/g. Para U-238 (T½ ≈ 4,468 × 10⁹ años, M ≈ 238,05 g/mol) se obtiene ≈ 1,24 × 10⁴ Bq/g. Cociente Ra/U ≈ 2,9 × 10⁶.

**Ejemplo 3: un miligramo.** 1 mg de Ra-226 tiene ≈ 3,66 × 10⁷ Bq (36,6 MBq). En 1 g de U-238 hay ≈ 12 400 desintegraciones por segundo. Esto ayuda a entender por qué una placa expuesta a uranio requería horas y por qué una pequeña cantidad de radio impresionaba tanto a los investigadores.

**Ejemplo 4: ¿se agota el uranio?** La fracción desintegrada de U-238 en 130 años es 1 − 0,5^(130/4,468×10⁹) ≈ 2,0 × 10⁻⁸: prácticamente nada. Por eso el uranio parecía emitir sin consumirse. Para el radio, tras 125 años queda ≈ 94,7 % de la cantidad inicial (0,5^(125/1600)): en 1901 un tubo con radio seguiría activo de forma apreciable hoy.

**Errores comunes.** (a) Confundir becquerel con hertz: ambos son 1/s, pero el becquerel se usa para eventos aleatorios. (b) Confundir actividad con dosis. (c) Pensar que mayor semivida implica mayor peligro: a masa igual, semivida larga significa menor actividad. (d) Suponer que el cociente de actividades es igual al cociente de semividas: depende también de la masa molar.

**Pregunta:** ¿cuántas semividas deben pasar para que una muestra tenga menos del 1 % de su actividad inicial?

**Actividad:** calcula la actividad específica del torio-232 (T½ ≈ 1,405 × 10¹⁰ años, M ≈ 232,04 g/mol; resultado de referencia ≈ 4,06 × 10³ Bq/g) y compárala con la del U-238. **Evidencia:** el cálculo con unidades y el cociente. **Fuentes:** cálculo propio con constantes estándar (N_A = 6,02214076 × 10²³ mol⁻¹); Wikipedia, «Becquerel (unit)».

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/henri-becquerel.md)
