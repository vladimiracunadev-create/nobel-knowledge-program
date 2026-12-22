# Expediente Nobel Física 1920 · Guillaume

## Unidad 11 — Ejemplos: barras, hilos, péndulos y volantes

Todos los cálculos se verificaron con Python y usan α = 11,5 millonésimas por kelvin para el acero y 1,2 para el invar.

**Nivel 1: una regla.** Barra de 1 m, ΔT = 10 K: acero, ΔL = 115 µm; invar, 12 µm. La razón es cercana a 9,6.

**Nivel 2: un hilo geodésico.** Hilo de 24 m, ΔT = 10 K: acero, 2,76 mm; invar, 0,29 mm. En una base formada por muchos tramos, un error de temperatura que se repite en el mismo sentido se acumula. Una fuente cita una base de más de 10 km medida con hilo de invar con error inferior a 19 mm, es decir, menos de 2 partes por millón (aproximadamente 1 en 526 000).

**Nivel 3: un péndulo.** El período es proporcional a √L, de modo que la variación relativa del período es la mitad de la de la longitud. En un día de 86 400 s con ΔT = 10 K: péndulo de acero, unos 5,0 s; de invar, unos 0,52 s. El cálculo ignora la lenteja, el aire y la suspensión.

**Nivel 4: el error secundario (modelo ilustrativo).** Supón que, tras compensar, la marcha conserva un término cuadrático: r(τ) = r₀ + c τ², con τ medida desde la temperatura media. Si ajustas r = 0 en τ = ±15 K y el coeficiente residual equivale a una diferencia de 2,5 × 10⁻⁷ K⁻² entre los términos cuadráticos de rigidez e inercia, el desfase en τ = 0 es 43 200 × 2,5 × 10⁻⁷ × 225 ≈ 2,4 s al día. Los números son inventados para ilustrar, pero del orden de «unos segundos» que se citan para este error.

**Errores comunes.** Creer que el invar no se dilata en absoluto; usar α del invar fuera de su intervalo; confundir dilatación con cambio de elasticidad; sumar errores aleatorios como si fueran sistemáticos; pensar que el péndulo varía tanto como su longitud y no la mitad.

**Pregunta:** ¿por qué en el péndulo aparece un factor un medio que no aparece en la regla?

**Actividad:** repite los niveles 1 a 3 con ΔT = 25 K y dibuja en barras los resultados.

**Evidencia:** tus seis valores, las unidades y la explicación del factor un medio.

**Fuentes:** Wikipedia, «Invar» y «Balance wheel»; EBSCO (base de 10 km); cálculos propios con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/charles-edouard-guillaume.md)
