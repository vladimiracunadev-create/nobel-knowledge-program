# Expediente Nobel Física 1914 · Laue

## Unidad 11 — Ejemplos: tres problemas graduados

Los valores son de práctica: la línea Kα del cobre, λ = 0,15406 nm, y la distancia d = 0,282 nm entre planos de la sal común.

**Problema 1. ¿En qué ángulos refleja la sal?** De 2d sen θ = nλ se obtiene sen θ = nλ/2d. Para n = 1, θ ≈ 15,85°; para n = 2, θ ≈ 33,11°; para n = 3, θ ≈ 55,03°. Como 2d/λ ≈ 3,66, no hay orden 4: el seno sería mayor que uno.

**Problema 2. ¿Por qué no sirve la luz visible?** Con λ = 500 nm y la misma d, sen θ = nλ/2d supera la unidad ya para n = 1. No existe ningún máximo: la luz «no ve» la red y el cristal se comporta como un medio continuo.

**Problema 3. Figura de Laue en un cristal cúbico.** El haz entra a lo largo de un eje del cubo, de arista *a*. Una reflexión (h, k, l), con *l* tomado en valor absoluto y N = h² + k² + l², selecciona la longitud de onda λ = 2al/N y sale con cos 2θ = 1 − 2l²/N. Con a = 0,541 nm (blenda de zinc):

| (h k l) | λ (nm) | 2θ |
|---|---:|---:|
| (3 1 1) | 0,098 | 35,1° |
| (4 0 2) | 0,108 | 53,1° |
| (2 0 2) | 0,271 | 90,0° |

**Cómo leer la tabla.** Cada mancha usa una longitud de onda distinta del mismo haz. Permutar h y k o cambiar sus signos da manchas equivalentes, con igual λ e igual ángulo: de ahí la simetría cuádruple de la figura.

**Errores comunes.** Primero, medir θ desde la normal al plano, como en óptica; aquí se mide desde el plano. Segundo, confundir la desviación 2θ con θ. Tercero, creer que toda reflexión geométricamente posible aparece: la base puede anularla, y si el haz no contiene esa λ no habrá mancha. Cuarto, pensar que el orden n es un número de átomos: es el número de longitudes de onda de diferencia de camino entre planos vecinos.

**Pregunta:** ¿por qué con haz continuo aparecen muchas manchas y con una sola longitud de onda casi ninguna?

**Actividad:** añade a la tabla la reflexión (5 1 1) y comprueba tu resultado. **Evidencia:** λ ≈ 0,040 nm y 2θ ≈ 22,2°, con los pasos. **Fuentes:** ecuaciones de difracción de libro de texto; valores numéricos verificados con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/max-von-laue.md)
