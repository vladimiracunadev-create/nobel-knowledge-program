# Expediente Nobel Química 1903 · Arrhenius

## Unidad 15 — Límites: electrolitos fuertes y el cálculo de 1896 frente a lo que hoy se sabe

**Pregunta:** ¿dónde falla la teoría de la disociación y qué tan lejos o cerca estuvo el cálculo climático?

**Límite 1: electrolitos fuertes.** La teoría de 1887 funciona para ácidos y bases débiles, donde α es pequeño y varía suavemente con la dilución. Falla en los electrolitos fuertes (NaCl, HCl): la ley de dilución de Ostwald no se cumple, y el «α» calculado con la conductividad no coincide con el de las propiedades coligativas [S4]. Arrhenius mismo dijo que la ley de acción de masas no valía en ellos ni siquiera muy diluidos [S4].

**La corrección.** En 1923, Debye y Hückel mostraron que los electrolitos fuertes están prácticamente disociados y que la desviación de la idealidad viene de la atracción electrostática entre iones, que forman una «atmósfera» de carga opuesta. En su ley límite, log γ± = −A·|z₊z₋|·√I, con A ≈ 0,509 (mol/kg)^−1/2 para agua a 25 °C [S6]. Cálculo en Python para un electrolito 1:1: a I = 0,001, γ± = 0,964; a I = 0,01, γ± = 0,889; a I = 0,1, γ± = 0,690. La ley límite solo es fiable en disoluciones muy diluidas (por debajo de unos 10⁻³ mol/L según la fuente), así que el valor a 0,1 solo ilustra la tendencia y no es una predicción confiable [S6]. Lo que cambia con la concentración es la actividad y la movilidad, no principalmente el número de iones.

**Límite 4: el cálculo de 1896.** Con la ley logarítmica moderna ΔF = α·ln(C/C₀), α ≈ 5,35 W/m² [S1], doblar el CO₂ da ΔF = 3,71 W/m² y cuadruplicarlo, 7,42 W/m² (Python). Arrhenius estimó en 1906/1908 que doblar el CO₂ elevaría la temperatura unos 4 °C [S1]; ese valor implica una sensibilidad de 1,08 K por W/m². Para comparar: el último informe del IPCC sitúa la sensibilidad climática en equilibrio, para una duplicación, con mejor estimación de unos 3 °C y rango probable de 2,5 a 4 °C (⚠️ verificar la cifra en el informe). La coincidencia de orden de magnitud es notable, pero no debe interpretarse como acierto del método: usó un modelo muy simplificado, datos de absorción imprecisos y sin realimentaciones como las del vapor de agua modernas. Ångström objetó los valores en 1900 [S1]. Su propósito era explicar las edades de hielo, no pronosticar el calentamiento [S4].

**Pregunta de razonamiento.** ¿Por qué un acierto de orden de magnitud no basta para validar un modelo? Propón dos pruebas que discriminarían un modelo correcto de uno afortunado.

**Actividad:** calcula γ± a I = 0,005 con la ley límite y explica por qué no usarías ese resultado a I = 0,5. **Evidencia:** el cálculo (log γ = −0,509·√0,005) y dos líneas de interpretación. **Fuentes:** [S1]; [S4]; [S5]; [S6]; [P6].

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/svante-arrhenius.md)
