# Expediente Nobel Física 1902 · Zeeman

## Unidad 11 — Ejemplos: problemas graduados con la fórmula de Lorentz

Estos problemas usan Δν = eB/(4πm) y Δλ ≈ λ²Δν/c. Los resultados de referencia se comprobaron con Python usando constantes modernas (e = 1,602 176 634 × 10⁻¹⁹ C; m = 9,109 383 7 × 10⁻³¹ kg; c = 299 792 458 m/s).

**Problema 1 (inicial).** ¿Cuánto vale Δν para B = 1 T? *Referencia:* ≈ 1,40 × 10¹⁰ Hz.

**Problema 2 (intermedio).** Para la línea roja del cadmio, λ = 643,8 nm, y B = 1 T, ¿cuál es Δλ? *Referencia:* ≈ 0,019 nm, es decir, Δλ/λ ≈ 3 × 10⁻⁵. Con B = 0,5 T el valor se reduce a la mitad (≈ 0,0097 nm).

**Problema 3 (intermedio).** Para λ = 589 nm (amarillo del sodio) y 1 T, el mismo cálculo da ≈ 0,016 nm. La separación entre las dos líneas D es de unos 0,6 nm (valor conocido de tablas; `⚠️ pendiente de verificación` en fuente del expediente): el cociente es cercano a 1/37, del mismo orden que la estimación de «1/40» de Zeeman. Es una coincidencia de orden de magnitud: el sodio es un caso anómalo y su patrón real es más complejo.

**Problema 4 (avanzado).** Con el valor moderno e/m ≈ 1,76 × 10¹¹ C/kg, ¿cuántas veces es mayor que la carga específica del ion de hidrógeno (≈ 9,6 × 10⁷ C/kg)? *Referencia:* ≈ 1,8 × 10³ veces, de acuerdo con la descripción de «unas mil veces más ligero».

**Errores comunes.** (1) Usar gauss con la fórmula en SI sin convertir. (2) Calcular Δν y olvidar pasar a Δλ. (3) Creer que el patrón de tres líneas vale para todo átomo. (4) Atribuir a Zeeman el valor moderno de e/m: él dio una primera aproximación.

**Representaciones.** Dibuja el espectro con y sin campo: una línea central y dos laterales de igual separación (caso normal), señalando con flechas la polarización en observación transversal (la central lineal paralela al campo; las laterales lineales perpendiculares).

**Pregunta:** ¿por qué, al duplicar B, el cociente Δλ/λ se duplica pero no cambia la forma del patrón?

**Actividad:** resuelve los problemas 1 a 3 con tu calculadora y compara con las referencias; explica toda diferencia mayor a 1 %. **Evidencia:** los cálculos paso a paso, con unidades, y la comparación con las referencias. **Fuentes:** cálculos propios verificados con Python; constantes CODATA modernas; Zeeman (1913) para la estimación de 1/40.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/pieter-zeeman.md)
