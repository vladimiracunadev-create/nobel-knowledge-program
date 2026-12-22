# Expediente Nobel Física 1909 · Braun

## Unidad 11 — Ejemplos: problemas graduados y errores comunes

**Ejemplo 1 (básico).** L = 20 µH, C = 2 nF. f = 1/(2π√(LC)) ≈ 796 kHz; longitud de onda ≈ 377 m. Con C = 8 nF, f ≈ 398 kHz y λ ≈ 753 m. Con C = 0,5 nF, f ≈ 1,59 MHz y λ ≈ 188 m. Más capacidad significa oscilación más lenta.

**Ejemplo 2 (intermedio).** ¿Cuántos ciclos dura una oscilación hasta que la amplitud cae a 1/e? Aproximadamente Q/π. Para Q = 5: 1,6; para Q = 50: 16. Entre un ciclo y el siguiente la amplitud se multiplica por e^(−π/Q): 0,53 con Q = 5 y 0,94 con Q = 50.

**Ejemplo 3 (avanzado).** Dos circuitos iguales a 796 kHz con k = 0,05 oscilan a unos 777 y 816 kHz. El batido es de unos 40 kHz: la energía va al secundario y vuelve en unos 25 µs por ciclo de intercambio completo. Con k = 0,2 el batido sube a unos 163 kHz.

**Representación.** Dibuja la amplitud frente al tiempo: una curva que decae (directo) frente a dos curvas que se alternan y decaen lentamente (acoplado). En el dominio de la frecuencia: una joroba ancha frente a dos picos estrechos.

**Errores comunes.**
1. «La chispa es la onda». La chispa inicia la oscilación; la frecuencia la fijan L y C y la antena.
2. «Más acoplamiento siempre es mejor». Separa más las dos frecuencias.
3. «El transformador crea energía». Solo la traslada, con pérdidas.
4. «Sintonizar elimina toda interferencia». Reduce la respuesta a frecuencias alejadas, no la anula.
5. «La antena y el circuito cerrado se tocan». En el acoplamiento inductivo, no.

**Pregunta:** ¿cuál de los errores te habría parecido verdadero antes de la unidad 06?

**Actividad:** resuelve el ejemplo 2 para Q = 200 (unos 64 ciclos; factor 0,984) y esboza ambas curvas.

**Evidencia:** cálculo escrito, gráfico rotulado y corrección de un error de la lista.

**Fuentes:** cálculos propios verificados con Python; modelo estándar de circuitos resonantes.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/ferdinand-braun.md)
