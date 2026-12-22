# Expediente Nobel Física 1920 · Guillaume

## Unidad 06 — Fundamentos: dilatación, coeficientes y elasticidad

**Dilatación lineal.** Para cambios de temperatura moderados, la variación de longitud se aproxima por ΔL = α · L₀ · ΔT, donde α es el coeficiente de dilatación lineal, L₀ la longitud inicial y ΔT el cambio de temperatura. Si α se expresa en millonésimas por kelvin y L₀ en metros, ΔL sale en micras. Un acero corriente tiene α entre 11 y 15; el invar 36, alrededor de 1,2.

**Término cuadrático.** La relación lineal es una aproximación. Con más precisión, L = L₀ (1 + αT + βT²). El coeficiente β describe la curvatura: cómo cambia la propia dilatación con la temperatura. En la mayoría de los metales es positivo y pequeño. Guillaume aprovechó que en ciertos aceros al níquel es negativo.

**Elasticidad.** El módulo elástico mide la rigidez de un material. En un muelle espiral, la constante de recuperación k es proporcional a ese módulo. En general, los metales se ablandan al calentarse.

**El oscilador del reloj.** El volante con espiral es un oscilador de torsión: el período es T = 2π √(I/k), donde I es el momento de inercia. Si al subir la temperatura k disminuye, T aumenta y el reloj atrasa. Si I disminuye en la misma proporción, se compensa. Si la elasticidad no cambia, no hay nada que compensar.

**Ferromagnetismo y temperatura de Curie.** El hierro y el níquel pueden ordenar sus momentos magnéticos. Por encima de una temperatura, llamada de Curie, el orden se pierde. La anomalía del invar está ligada a ese orden y desaparece al acercarse a ese límite.

**Supuestos.** Las fórmulas suponen un material homogéneo, temperatura uniforme y ausencia de deformaciones permanentes. En una aleación real, el tratamiento térmico y mecánico modifica α, y las dimensiones pueden variar lentamente con el tiempo. Por eso la estabilidad fue una pregunta de investigación por derecho propio.

**Pregunta:** ¿qué término de la fórmula explica que una compensación exacta en dos temperaturas falle entre ellas?

**Actividad:** calcula ΔL para una barra de 1 m con ΔT = 10 K, primero con α = 11,5 y después con α = 1,2 millonésimas por kelvin.

**Evidencia:** los dos resultados (115 µm y 12 µm, verificados con Python) y la razón entre ellos.

**Fuentes:** Wikipedia, «Invar» y «Balance wheel»; física elemental de osciladores; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/charles-edouard-guillaume.md)
