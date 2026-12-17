# Expediente Nobel Medicina 1902 · Ross

## Unidad 11 — Ejemplos y lectura de datos: tasas, controles y razonamiento cuantitativo

Esta unidad entrena a leer cifras históricas. Un ejemplo citado en fuentes secundarias es el experimento de campo de Grassi en Capaccio (1899): de 112 voluntarios protegidos de los mosquitos enfermaron 5, y de 415 no protegidos enfermaron todos. Calculadas con Python, las proporciones son 5/112 = 4,5 % frente a 415/415 = 100 %. La diferencia es enorme, pero las cifras proceden de una fuente secundaria (Wikipedia), por lo que ⚠️ pendiente de verificación en el original.

Cómo razonar: una diferencia grande entre grupos sugiere un efecto; no demuestra por sí sola que la causa sea la que creemos, porque los grupos pudieron diferir en otras cosas (lugar, exposición, tratamiento). Aquí la fuerza del diseño es la comparación concurrente en el mismo lugar y época; su debilidad es la incertidumbre sobre cómo se asignó a las personas.

Un segundo ejemplo, esta vez de modelo: una versión esquemática de la fórmula de Ross–Macdonald, con parámetros **ilustrativos** (no medidos), da un número R0 = m·a²·b·c·e^(−g·n)/(r·g). Con m = 10 mosquitos por persona, a = 0,3, b = c = 0,5, r = 0,01, g = 0,1 y n = 10, el cálculo en Python da R0 ≈ 82,8; si la mortalidad diaria del mosquito sube de 0,1 a 0,4, R0 baja a ≈ 1,03. Son números de ejercicio, no estimaciones reales; sirven para ver que la longevidad del mosquito pesa mucho.

Errores comunes: tomar los números del ejemplo como datos históricos, confundir proporción con riesgo absoluto, y olvidar el tamaño muestral.

**Pregunta:** ¿Qué otras explicaciones, además del mosquito, podrían producir la diferencia 4,5 % frente a 100 %?

**Actividad:** Recalcula las dos proporciones y el R0 de ejemplo con tu propio script, y cambia un parámetro a la vez para ver su efecto.

**Evidencia:** Tus resultados deben coincidir con 4,46 %, 100 % y R0 ≈ 82,8 (ejemplo ilustrativo); explica qué parámetro tiene mayor efecto.

**Fuentes:** Fuentes del expediente: biografía enlazada arriba; [Wikipedia (en), Ronald Ross](https://en.wikipedia.org/wiki/Ronald_Ross); [Wikipedia (en), Giovanni Battista Grassi](https://en.wikipedia.org/wiki/Giovanni_Battista_Grassi); [Wikipedia (en), Alphonse Laveran](https://en.wikipedia.org/wiki/Alphonse_Laveran); Ross (1897), *BMJ* 2(1929): 1786–1788; Ross (1923), *Memoirs*.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/ronald-ross.md)
