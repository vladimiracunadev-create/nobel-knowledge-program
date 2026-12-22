# Expediente Nobel Física 1926 · Perrin

## Unidad 06 — Fundamentos: equipartición, exponencial y ley de Stokes

Cuatro ideas bastan.

**1. Energía térmica.** A temperatura T, cada partícula libre tiene en promedio una energía de traslación (3/2)kT, con k = R/N. No depende de su masa: un grano pesado se mueve más despacio, pero con la misma energía media.

**2. Peso efectivo.** En un líquido el grano está sometido a su peso menos el empuje: F = V (ρ_grano − ρ_líquido) g, con V = (4/3)πa³.

**3. Equilibrio de sedimentación.** La gravedad tira hacia abajo y la agitación reparte. En equilibrio la concentración cumple:

n(h) = n₀ · exp(−F h N / RT)

De aquí, midiendo concentraciones n₁ y n₂ separadas una altura Δh:

N = RT · ln(n₁/n₂) / (F · Δh)

Es la misma forma que la ley barométrica de una atmósfera isoterma. Para el oxígeno puro a 20 °C, la concentración se reduce a la mitad cada 5,4 km aproximadamente (cálculo propio). En los granos de Perrin, cada 30 μm: la misma ley, con una altura característica unas 180 millones de veces menor.

**4. Ley de Stokes.** Una esfera pequeña que cae despacio en un fluido de viscosidad η alcanza una velocidad límite v = 2a²(ρ_grano − ρ_líquido)g / 9η. Midiendo v se obtiene el radio a.

**Errores conceptuales frecuentes.** El equilibrio es dinámico: los granos suben y bajan sin parar; solo el promedio es estable. La exponencial no dice que arriba no haya granos, sino que son raros. Y el peso que entra en la fórmula es el efectivo, no el del grano en el vacío.

**Pregunta:** ¿por qué la fórmula contiene N aunque nadie cuente moléculas?

**Actividad:** verifica que el exponente F h N / RT no tiene unidades. Escribe las de cada factor.

**Evidencia:** el análisis dimensional completo.

**Fuentes:** extracto de la traducción de Soddy; De Broglie (1945); cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/jean-baptiste-perrin.md)
