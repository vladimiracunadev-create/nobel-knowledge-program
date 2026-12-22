# Expediente Nobel Física 1914 · Laue

## Unidad 19 — Práctica: reconstruir una estructura a partir de máximos

**Proyecto.** A partir de posiciones de máximos, deduce la distancia entre planos y el tipo de red de un cristal cúbico. Se trabaja solo con números; no se usan fuentes de radiación.

**Datos de práctica.** Radiación λ = 0,15406 nm. Primeros cinco máximos de una muestra en polvo, expresados como ángulo 2θ: 27,37°; 31,70°; 45,45°; 53,87°; 56,47°. Son valores calculados para un modelo de sal común con arista a = 0,564 nm; no son una medida real.

**Paso 1.** Calcula sen² θ para cada máximo.

**Paso 2.** En un cubo, sen² θ = (λ²/4a²)(h² + k² + l²). Divide cada valor por el primero, multiplica por 3 y busca enteros.

**Paso 3.** Identifica las ternas (h k l) e indica qué regla cumplen.

**Paso 4.** Calcula *a* con cada máximo y compara.

**Paso 5.** Explica qué no puedes concluir solo con las posiciones.

**Solución de referencia.** Los enteros son 3, 4, 8, 11 y 12, que corresponden a (111), (200), (220), (311) y (222). En cada terna los tres índices son todos pares o todos impares: es la firma de una red centrada en las caras. La arista resulta a ≈ 0,564 nm, y la distancia entre planos (200), 0,282 nm. Las posiciones no dicen qué ion ocupa cada sitio: para eso hacen falta intensidades.

**Variante avanzada.** Explica por qué en una red cúbica simple aparecería el valor 1 y por qué el 7 no puede salir en ningún cubo (no es suma de tres cuadrados).

**Variante de conceptos.** Sin cálculos, explica a alguien de secundaria por qué la luz visible no sirve.

**Rúbrica.**

| Criterio | Inicial | Logrado | Destacado |
|---|---|---|---|
| Cálculo | ángulos sin dividir por dos | enteros correctos | estima la dispersión de *a* |
| Red | la adivina | la justifica por paridad | compara con la cúbica simple |
| Límites | no los menciona | separa posición e intensidad | añade el problema de la fase |

**Autoevaluación.** ¿Usaste θ y no 2θ? ¿Declaraste que los datos son de modelo? ¿Podría otra persona repetir tus pasos?

**Actividad:** completa el proyecto en una página. **Evidencia:** tabla de cálculo, asignación de índices y un párrafo de límites. **Fuentes:** ley de Bragg de libro de texto; datos generados y comprobados con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/max-von-laue.md)
