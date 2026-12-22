# Expediente Nobel Química 1909 · Ostwald

## Unidad 11 — Ejemplos con cálculo

**Pregunta:** ¿cómo se traducen las ideas de velocidad y disociación en números que se puedan comprobar?

**Ejemplo 1: mismo destino, otro plazo.** Datos construidos: reacción de primer orden con c₀ = 0,100 mol/L; sin catalizador k = 0,010 min⁻¹ y con él k = 0,040 min⁻¹.

| t (min) | sin | con |
|---:|---:|---:|
| 0 | 0,1000 | 0,1000 |
| 20 | 0,0819 | 0,0449 |
| 40 | 0,0670 | 0,0202 |
| 80 | 0,0449 | 0,0041 |

La semivida pasa de 69,3 a 17,3 min. La tabla describe una reacción prácticamente irreversible; en una reversible las curvas acabarían en el mismo equilibrio.

**Ejemplo 2: ley de dilución.** Para un ácido débil, K = α²c/(1−α). Con K = 1,8·10⁻⁵ (orden de magnitud del ácido acético, usado aquí como dato de ejercicio):

| c (mol/L) | α |
|---:|---:|
| 0,1 | 1,33 % |
| 0,01 | 4,15 % |
| 0,001 | 12,5 % |
| 0,0001 | 34,4 % |

Diluir mil veces aumenta unas 26 veces la fracción disociada. La aproximación α ≈ √(K/c) da 42,4 % en la última fila en vez de 34,4 %: deja de servir cuando α no es pequeño.

**Errores comunes.** (a) Creer que más fracción disociada significa más iones por litro: a 0,0001 mol/L hay menos iones que a 0,1 mol/L. (b) Pensar que el catalizador aumenta K. (c) Aplicar la ley de dilución a un ácido fuerte. (d) Olvidar las unidades de k.

**Representación.** Dibuja c contra t para el ejemplo 1: dos exponenciales desde el mismo punto, una mucho más empinada. Si representas ln c contra t obtienes rectas de pendiente −k; es la forma habitual de comprobar el orden.

**Actividad:** calcula las concentraciones de iones (α·c) de las cuatro filas y explica el error (a). **Evidencia:** aproximadamente 1,33·10⁻³, 4,15·10⁻⁴, 1,25·10⁻⁴ y 3,44·10⁻⁵ mol/L. **Fuentes:** [S4]; cálculos propios verificados con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/wilhelm-ostwald.md)
