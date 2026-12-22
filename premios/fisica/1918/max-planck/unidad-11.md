# Expediente Nobel Física 1918 · Planck

## Unidad 11 — Ejemplos: calcular con la ley de Planck

**Pregunta:** ¿cuándo se puede usar una aproximación y cuándo se comete un error grande?

Constantes actuales (SI): h = 6,62607015 × 10⁻³⁴ J·s; k = 1,380649 × 10⁻²³ J/K; c = 299 792 458 m/s.

**Ejemplo 1: energía de una porción.** Para luz de 500 nm, E = hc/λ = 3,97 × 10⁻¹⁹ J = 2,48 eV. La energía térmica kT a 300 K es 0,0259 eV, unas cien veces menor: por eso un objeto a temperatura ambiente no brilla en el visible.

**Ejemplo 2: comparar leyes a T = 1500 K.** Cociente de cada aproximación respecto de Planck:

| λ (µm) | x = hν/kT | Wien / Planck | Rayleigh-Jeans / Planck |
|---:|---:|---:|---:|
| 1 | 9,59 | 0,9999 | 1527 |
| 2 | 4,80 | 0,992 | 25,0 |
| 5 | 1,92 | 0,853 | 3,03 |
| 10 | 0,959 | 0,617 | 1,68 |
| 24 | 0,400 | 0,329 | 1,23 |
| 51,2 | 0,187 | 0,171 | 1,10 |

Wien es excelente a ondas cortas y se desploma a ondas largas; Rayleigh-Jeans hace lo contrario. Las medidas a ondas largas eran precisamente las capaces de distinguir.

**Ejemplo 3: máximo.** Con la forma en longitud de onda, λ_máx = b/T, con b = 2,898 × 10⁻³ m·K: unos 502 nm para 5772 K (Sol), 1,93 µm para 1500 K y 9,9 µm para 293 K.

**Errores comunes.** (1) El máximo por unidad de longitud de onda no coincide con c dividido por el máximo por unidad de frecuencia: son distribuciones distintas. (2) «Cuantizado» no significa que todas las frecuencias estén prohibidas: la frecuencia varía de forma continua; lo discreto es la energía intercambiada en cada una. (3) Un cuerpo real no es negro: hay que multiplicar por su emisividad.

**Actividad:** calcula x y los dos cocientes para λ = 3 µm y T = 1500 K con x = 14 388 µm·K/(λT). **Evidencia:** x ≈ 3,20, Wien/Planck ≈ 0,96 y Rayleigh-Jeans/Planck ≈ 7,3. **Fuentes:** constantes del SI; Wikipedia, «Black-body radiation»; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/max-planck.md)
