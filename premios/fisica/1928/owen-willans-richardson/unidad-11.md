# Expediente Nobel Física 1928 · Richardson

## Unidad 11 — Ejemplos: tres problemas graduados

Los datos siguientes se **generan** con las constantes que Langmuir dio para tungsteno en 1913 (i = a·T^(1/2)·e^(−b/T), a = 34 × 10⁶ A/cm², b = 55 500 K). No son mediciones puntuales.

| T (K) | 1800 | 2000 | 2200 | 2500 | 3000 |
|---|---:|---:|---:|---:|---:|
| i (A/cm²) | 5,87 × 10⁻⁵ | 1,35 × 10⁻³ | 1,76 × 10⁻² | 0,388 | 17,2 |

**Nivel 1: leer la exponencial.** De 2 000 a 2 200 K la temperatura sube un 10 % y la corriente se multiplica por unas 13. *Error común:* suponer proporcionalidad.

**Nivel 2: obtener la barrera.** Calcula y = ln(i/T^(1/2)) y x = 1/T. Los puntos caen en una recta de pendiente −55 500 K. Entonces W = k·b ≈ 4,78 eV. *Errores comunes:* usar grados Celsius; confundir logaritmo natural con decimal (la pendiente cambiaría en un factor 2,303).

**Nivel 3: ¿T^(1/2) o T²?** Ajusta la forma C·T²·e^(−d/T) para que coincida a 1 800 y 2 200 K. Resulta d ≈ 52 520 K (W ≈ 4,53 eV) y C ≈ 85 A/cm²·K². A 2 000 K las dos leyes difieren un 0,7 %; a 2 500 K, un 3 %; a 3 000 K, un 11 %. Todo calculado con Python.

**Cómo interpretar el nivel 3.** Dos teorías con distinta potencia de T producen curvas casi idénticas en el intervalo medido, pero barreras que difieren en un cuarto de electronvoltio. Por eso Richardson decía que el experimento no podía elegir, y por eso un valor de W solo tiene sentido si se declara la fórmula con que se obtuvo.

**Representación recomendada.** Dibuja primero i frente a T: casi todos los puntos se aplastan contra el eje y el último domina. Dibuja luego ln(i/T^(1/2)) frente a 1/T: aparece la recta. El cambio de ejes no altera los datos; hace visible la hipótesis.

**Pregunta:** ¿qué necesitarías medir para distinguir las dos leyes sin apelar a la teoría?

**Actividad:** reproduce la tabla y los dos ajustes en una hoja de cálculo. **Evidencia:** los dos gráficos, las dos barreras y una frase sobre la precisión necesaria a 2 000 K.

**Fuentes:** Langmuir (1913), constantes resumidas al final del artículo; Richardson (1921), cap. III; cálculos propios.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/owen-willans-richardson.md)
