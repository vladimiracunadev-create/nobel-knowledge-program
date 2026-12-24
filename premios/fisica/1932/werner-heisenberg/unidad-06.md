# Expediente Nobel Física 1932 · Heisenberg

## Unidad 06 — Fundamentos: estados, transiciones, matrices y conmutador

Cuatro conceptos bastan para seguir el argumento.

**Estado estacionario.** Un átomo puede permanecer en ciertos estados con energía definida E_n. El índice n los numera.

**Transición.** El paso del estado n al m se asocia a una frecuencia angular ω(n,m) = (E_n − E_m)/ħ, con ħ = h/2π ≈ 1,055 × 10⁻³⁴ J·s. Se cumple ω(n,k) + ω(k,m) = ω(n,m): es la regla de combinación.

**Matriz.** Una magnitud se representa por una tabla X(n,m), infinita en general. La fila indica un estado y la columna otro. Los elementos diagonales, X(n,n), no oscilan y se relacionan con promedios; los demás llevan la frecuencia de su transición, y su módulo se vincula a la intensidad de la línea.

**Producto.** (XY)(n,m) = Σ_k X(n,k) Y(k,m). Se recorre la fila n de X y la columna m de Y. Las frecuencias salen solas correctas gracias a la regla de combinación.

Un ejemplo de 2×2 muestra la sorpresa. Sean A con filas (0, 1) y (0, 0), y B con filas (0, 0) y (1, 0). Entonces AB tiene un único 1 arriba a la izquierda y BA un único 1 abajo a la derecha. AB ≠ BA.

**Conmutador.** Se escribe [X,P] = XP − PX. La teoría postula [X,P] = iħ (multiplicado por la matriz identidad). Este postulado, formulado por Born y Jordan, reemplaza la antigua condición de cuantización.

**Supuesto de linealidad y medida.** Los elementos son números complejos, y las magnitudes observables se representan por matrices hermíticas: el elemento (m,n) es el complejo conjugado del (n,m), lo que garantiza promedios reales.

Con matrices finitas la relación [X,P] = iħ no puede cumplirse: la suma de la diagonal de XP − PX es siempre cero, mientras que la de iħ por la identidad no lo es. Por eso la mecánica cuántica de una partícula necesita tablas infinitas. Es un buen ejemplo de cómo una línea de álgebra impone una estructura física.

**Pregunta:** ¿qué significa físicamente que dos magnitudes no conmuten?

**Actividad:** multiplica AB y BA a mano, y demuestra que la traza (suma diagonal) de AB − BA es cero para cualesquiera matrices 2×2. **Evidencia:** las dos cuentas escritas. **Fuentes:** Wikipedia, «Umdeutung paper» y «Uncertainty principle»; cálculo propio.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1930s/werner-heisenberg.md)
