# Expediente Nobel Física 1904 · Rayleigh

## Unidad 15 — Límites: qué explican y qué no explican sus resultados

**El argón: explicación cuantitativa, pero no teórica.** Rayleigh y Ramsay mostraron que existía un gas inerte que explicaba la diferencia de densidad; no explicaron *por qué* era inerte. Esa explicación requirió la teoría de las capas electrónicas, que llegó décadas después y de la que no hemos revisado fuentes. Otro límite es histórico: la hipótesis de Prout que motivó el programa de medidas no se confirmó como regla exacta de los pesos atómicos (⚠️ afirmación general, sin fuente abierta en esta sesión).

**La dispersión de Rayleigh.** Vale cuando las partículas son mucho menores que la longitud de onda; para gotas o partículas del tamaño de la luz, como en las nubes, la dispersión es de otro tipo y por eso las nubes son blancas (explicación estándar, ⚠️ sin fuente primaria abierta aquí). La ley λ⁻⁴ por sí sola predice un cielo violeta; se corrige con el espectro solar y la respuesta del ojo, como detalla Wikipedia («Rayleigh scattering»). Es un buen ejemplo de un modelo correcto que necesita factores adicionales para predecir lo que se ve.

**El criterio de Rayleigh.** Es una convención: 1,22 λ/D corresponde al primer mínimo de difracción de una abertura circular. Con buen contraste y procesamiento se pueden distinguir fuentes más próximas que ese valor, y con mal contraste se necesita más separación. Es una guía de diseño, no un límite físico absoluto. Se define para dos fuentes puntuales de igual intensidad.

**La ley de Rayleigh–Jeans.** Funciona a baja frecuencia y falla a alta frecuencia. Planck introdujo en 1900 la fórmula que reproduce ambos regímenes. Con Python verificamos la razón entre Rayleigh–Jeans y Planck: a 5 800 K y 500 nm, la ley clásica da 28,6 veces más; a 200 nm, ≈ 2 × 10⁴ veces más; a 10 μm, 1,13; a 100 μm, 1,01. Para 300 K: 25 veces a 10 μm, 1,28 a 100 μm y 1,02 a 1 mm. La ley es una buena aproximación solo cuando hν ≪ kT.

**Límites de las fuentes.** Gran parte de lo que aquí se dice se apoya en fuentes secundarias; los artículos originales de 1871, 1879, 1894–95, 1899 y 1900 no se abrieron. Las cifras de 1892–1893 provienen de una tabla vista en una búsqueda y no cotejada.

**Preguntas abiertas.** ¿Cuál fue exactamente la diferencia de densidad en cada serie, con su incertidumbre? ¿Cuál fue la reacción contemporánea al anuncio de 1894? ¿Quién propuso y quién respaldó el reparto de 1904? Quedan marcadas como pendientes.

**Cómo usar un modelo con límites.** Pregunta siempre por el régimen de validez (tamaño de partícula, frecuencia, contraste), por los factores que el modelo omite y por la evidencia que lo respalda en cada régimen.

**Pregunta:** ¿por qué un modelo que falla en un régimen (alta frecuencia) puede seguir siendo una herramienta útil en otro (baja frecuencia)?

**Actividad:** para cada uno de los cuatro resultados (argón, dispersión, criterio, ley de radiación) escribe una frase «funciona cuando…» y otra «falla cuando…». **Evidencia:** la tabla de 4 × 2 frases, con una fuente o la marca de pendiente en cada celda. **Fuentes:** Wikipedia, «Rayleigh scattering», «Angular resolution» y «Rayleigh–Jeans law»; cálculo propio con h, c y k estándar.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/lord-rayleigh.md)
