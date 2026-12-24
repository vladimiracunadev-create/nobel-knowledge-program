# Expediente Nobel Física 1956 · Shockley

## Unidad 11 — Ejemplos: calcular con uniones y portadores

Todos los datos son ilustrativos; se usa kT/q = 25,85 mV (unos 300 K).

**1. Ganancia.** Con α = 0,98, β = 0,98/0,02 = 49. Con α = 0,99, β = 99. Un cambio de un punto en α duplica aproximadamente β: pequeñas pérdidas en la base pesan mucho.

**2. Barrera interna.** V = (kT/q)·ln(N_A·N_D/n_i²). Con N_A = N_D = 10¹⁶ cm⁻³ y silicio (n_i ≈ 10¹⁰ cm⁻³): V ≈ 0,71 V. Con germanio (n_i ≈ 2,4 × 10¹³): V ≈ 0,31 V. El germanio, con intervalo menor, tiene más portadores intrínsecos y más corriente de fuga con la temperatura.

**3. Exponencial.** Para multiplicar por diez la corriente directa ideal basta aumentar la tensión en (kT/q)·ln 10 ≈ 60 mV.

**4. Tiempo de cruce.** t = W²/(2D). Para electrones en germanio, D ≈ 100 cm²/s. Con base W = 25 µm, t ≈ 31 ns; con W = 1 µm, t ≈ 50 ps. Reducir el espesor 25 veces acorta el tiempo 625 veces.

**5. Haynes-Shockley.** Un pulso de huecos recorre d = 0,5 cm con E = 10 V/cm en 26,3 µs. μ = d/(E·t) ≈ 1900 cm²/(V·s). Con D = μkT/q ≈ 49 cm²/s, el ensanchamiento típico √(2Dt) es de unos 0,5 mm.

**Errores comunes.** Creer que la base «fabrica» energía. Pensar que los huecos son partículas positivas independientes del cristal. Sumar dos diodos y esperar un transistor. Olvidar que la ecuación ideal deja fuera recombinación, resistencias y ruptura. Mezclar cm y µm.

**Comprobación dimensional.** En t = W²/(2D), cm²/(cm²/s) = s. Hazlo en cada cálculo.

**Pregunta:** ¿qué le ocurre a β si la recombinación en la base se duplica y todo lo demás permanece igual, partiendo de α = 0,99 con pérdidas solo en la base?

**Actividad:** reproduce los cinco cálculos y responde la pregunta. **Evidencia:** operaciones con unidades; respuesta esperada: α = 0,98 y β ≈ 49. **Fuentes:** fórmulas estándar de semiconductores; valores de n_i y D redondeados de manual, sin fuente abierta aquí (⚠️ pendiente de verificación).

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1950s/william-b-shockley.md)
