# Expediente Nobel Química 1920 · Nernst

## Unidad 11 — Ejemplos con cálculo

**Pregunta:** ¿cómo se usan en la práctica la ecuación de la pila y el teorema del calor?

Todos los datos de estos ejemplos son de ejercicio; los resultados se comprobaron con Python.

**Ejemplo 1, pila.** A 298,15 K, RT/F = 25,69 mV, y el factor para logaritmos decimales es 59,16 mV. Toma una pila de cinc y cobre con valor estándar 1,10 V y dos electrones: E = 1,10 − (RT/2F) · ln([Zn²⁺]/[Cu²⁺]). Con concentraciones iguales, E = 1,10 V. Con [Zn²⁺] = 0,001 y [Cu²⁺] = 1, E ≈ 1,189 V. Con las cifras invertidas, [Zn²⁺] = 1 y [Cu²⁺] = 0,001, E ≈ 1,011 V.

**Ejemplo 2, transformación entre dos sólidos.** Sea ΔH = 1500 + 0,01·T² (J/mol) para pasar de la forma A a la B. El teorema da ΔG = 1500 − 0,01·T². A 298,15 K: ΔH ≈ 2389 J/mol, ΔG ≈ 611 J/mol, ΔS = 0,02·T ≈ 5,96 J/(mol·K). Comprueba: ΔH − TΔS ≈ 611 J/mol. La forma A es la estable. La transición ocurre cuando ΔG = 0: T = √(1500/0,01) ≈ 387 K, donde ΔH = 3000 J/mol. Por encima de esa temperatura se favorece B.

**Errores comunes.** (a) Usar la ecuación de la pila mientras circula corriente. (b) Poner concentraciones altas como si fueran actividades. (c) Confundir ΔH con ΔG en la condición de equilibrio: a 387 K el calor no es cero. (d) Olvidar pasar de grados Celsius a kelvin.

**Representación.** Dibuja ΔH y ΔG frente a T: ambas parten de 1500 con pendiente cero; una sube y la otra baja, simétricas respecto de la horizontal.

**Actividad:** repite el ejemplo 2 con ΔH = 2000 + 0,02·T² y halla la temperatura de transición y ΔS en ella. **Evidencia:** T ≈ 316 K y ΔS = 0,04·T ≈ 12,6 J/(mol·K). **Fuentes:** [S3]; [S9].

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/walther-nernst.md)
