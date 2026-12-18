# Expediente Nobel Medicina 1904 · Pavlov

## Unidad 11 — Ejemplos y lectura de datos: de la proporción al modelo

Esta unidad practica el razonamiento cuantitativo con datos publicados y con un modelo ilustrativo. Distingue bien ambos.

**Ejemplo 1: proporciones de la conferencia.** Pavlov afirma que, con una cantidad dada de proteína, las glándulas gástricas producen de dos a cuatro veces más enzima si la proteína se da como pan que si se da como carne o leche. Si, como convención de ejercicio, a la carne se le asigna 100 unidades arbitrarias de enzima, el pan correspondería a un intervalo de 200 a 400 unidades. Los números son una convención didáctica, no datos de Pavlov: lo publicado es solo el factor «de dos a cuatro».

**Ejemplo 2: edades y plazos.** Con fechas verificadas (nacimiento 26-sep-1849 gregoriano; ceremonia 10-dic-1904; muerte 27-feb-1936), un cálculo en Python da 55,2 años en la ceremonia y 86,4 años en la muerte. La conferencia se leyó dos días después de la ceremonia. La cifra de 73 000 rublos de oro (≈36 000 dólares) procede de una sola fuente secundaria; el cociente es 0,49 dólares por rublo, sin verificar contra una tabla de cambio de la época.

**Ejemplo 3: modelo ilustrativo de adquisición y extinción.** Para ver cómo una señal gana o pierde fuerza, se usa una regla simple de aprendizaje, **muy posterior a Pavlov** (modelo de Rescorla y Wagner, 1972), con tasa 0,3 elegida solo para el ejemplo. La asociación V crece según V(n+1) = V(n) + 0,3·(1 − V(n)): tras 1 a 8 ensayos, 0,30; 0,51; 0,66; 0,76; 0,83; 0,88; 0,92; 0,94 (calculado con Python). En extinción, partiendo de 0,9 y sin refuerzo, V(n+1) = V(n) − 0,3·V(n): 0,63; 0,44; 0,31; 0,22; 0,15; 0,11; 0,07; 0,05. La curva cualitativa coincide con lo que Pavlov describe (la reacción decae hasta cero si se repite sin alimento), pero los valores no son datos históricos.

**Errores comunes.** (1) Confundir el modelo con el dato. (2) Creer que Pavlov «midió» una constante de aprendizaje. (3) Aplicar la regla a cualquier señal: la propia conferencia dice que la repetición con intervalos cortos acelera la extinción, algo que la regla simple no recoge. (4) Interpretar el factor «dos a cuatro» como valor exacto: es un rango.

**Pregunta:** ¿Qué parte del ejemplo 3 es observación de Pavlov y qué parte es herramienta moderna?

**Actividad:** Reproduce con una hoja de cálculo o Python las curvas de adquisición y extinción con tasa 0,2 y compara con 0,3. Indica en una frase qué cambia.

**Evidencia:** Con tasa 0,2 el primer ensayo da 0,20 y el octavo 0,83 (1 − 0,8⁸ = 0,832); tu tabla debe coincidir y rotularse como ilustrativa.

**Fuentes:** Fuentes del expediente: biografía enlazada arriba; Pavlov (1904), «Physiology of Digestion», conferencia Nobel, 12-dic-1904 (texto en [PDF](https://www.demenzemedicinagenerale.net/pdf/PavlovNobelLecture1904.pdf)); [PMC4451410, Cajal y Pavlov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4451410/); Rescorla y Wagner (1972), en [Wikipedia (en), Classical conditioning](https://en.wikipedia.org/wiki/Classical_conditioning) (solo como orientación).

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/ivan-pavlov.md)
