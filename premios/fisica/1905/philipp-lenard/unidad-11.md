# Expediente Nobel Física 1905 · Lenard

## Unidad 11 — Ejemplos: energías, frecuencias y la recta de Millikan

Todos los valores se calcularon con Python y las constantes del SI 2019 (h = 6,62607015 × 10⁻³⁴ J·s, e = 1,602176634 × 10⁻¹⁹ C, c = 299 792 458 m/s).

**Ejemplo 1 — energía del fotón.** E = hc/λ. Para las líneas del ultravioleta y visible del espectro (254, 313, 365 y 436 nm, longitudes de onda de uso habitual con lámparas de mercurio) resulta 4,88; 3,96; 3,40 y 2,84 eV. A 546 nm, 2,27 eV.

**Ejemplo 2 — energía máxima de los electrones.** K_máx = hν − φ. Con un metal *hipotético* de función trabajo φ = 2,3 eV (valor ilustrativo, no un dato de Lenard), K_máx vale 2,58; 1,66; 1,10 y 0,54 eV para las cuatro líneas anteriores; la longitud de onda umbral es 539 nm. Con luz de 546 nm no hay emisión.

**Ejemplo 3 — la intensidad no cambia K_máx.** Una luz de 1 mW a 254 nm contiene 1,28 × 10¹⁵ fotones por segundo. Si duplicas la potencia, tienes 2,56 × 10¹⁵; el número de electrones se duplica (si cada fotón tiene probabilidad fija), pero cada uno tiene la misma K_máx. Es el hallazgo de 1902 en lenguaje cuántico.

**Ejemplo 4 — la pendiente.** El voltaje de frenado es V₀ = (h/e)ν − φ/e: una recta cuya pendiente es h/e = 4,1357 × 10⁻¹⁵ V·s, la misma para cualquier metal. Ajustando las cuatro frecuencias del ejemplo 2 con una recta se recupera exactamente esa pendiente, porque los datos son teóricos.

**Ejemplo 5 — Millikan.** Una fuente secundaria cita su pendiente para sodio como 4,128 × 10⁻¹⁵ V·s. Multiplicada por la carga que él usó (4,774 × 10⁻¹⁰ unidades electrostáticas, equivalentes a 1,5924 × 10⁻¹⁹ C), da h = 6,574 × 10⁻³⁴ J·s, un 0,8 % por debajo del valor actual. Estos dos números (pendiente y carga) provienen de una cita, no del original: `⚠️ pendiente de verificación`.

**Ejemplo 6 — velocidad de un electrón de la luz.** Un electrón de 1,10 eV tiene v ≈ 6,2 × 10⁵ m/s (no relativista).

**Errores comunes.** (a) Pensar que más intensidad da electrones más rápidos; da *más* electrones. (b) Confundir φ (propiedad del metal) con la energía del fotón (propiedad de la luz). (c) Olvidar que por debajo del umbral no hay emisión por mucho que se aumente la intensidad. (d) Usar la fórmula no relativista para haces de decenas de kV.

**Pregunta:** si con luz de 365 nm los electrones tienen K_máx = 1,10 eV, ¿qué voltaje de frenado hace falta y qué ocurre al triplicar la potencia?

**Actividad:** repite los ejemplos 1 a 3 con otra función trabajo ilustrativa (por ejemplo, 3,0 eV). **Evidencia:** tabla con λ, E_fotón, K_máx y umbral. **Fuentes:** SI 2019; cálculo propio con Python; Millikan (1916) vía arXiv:1611.04310; Wikipedia, «Photoelectric effect».

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/philipp-lenard.md)
