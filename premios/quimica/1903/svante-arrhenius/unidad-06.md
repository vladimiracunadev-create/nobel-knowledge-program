# Expediente Nobel Química 1903 · Arrhenius

## Unidad 06 — Fundamentos: α, Λ, i y la ley de dilución

**Pregunta:** ¿qué magnitudes necesitas para razonar con la teoría de la disociación y cómo se relacionan?

**1. Conductividad molar.** Λ (en S·cm²/mol) es la conductividad de la disolución dividida por su concentración molar. Mide cuánta corriente transporta cada mol de soluto. Λ₀ es el valor límite a dilución infinita, cuando los iones no se estorban.

**2. Grado de disociación.** En la teoría de 1887, α es la fracción de las unidades de soluto que están separadas en iones. Se estima con α ≈ Λ/Λ₀ [S4]. Es una aproximación: supone que la movilidad de los iones no cambia con la concentración, algo cierto solo a dilución muy alta.

**3. Factor de van 't Hoff.** *i* es el cociente entre el efecto coligativo medido y el que daría un no electrolito de igual concentración. Si cada unidad se disocia en *k* iones y una fracción α lo hace, *i* = 1 + (*k* − 1)α [S4]. Por tanto α = (*i* − 1)/(*k* − 1). Ejemplos calculados en Python: con *k* = 2 y α = 0,9, *i* = 1,9; con *k* = 3 y α = 0,9, *i* = 2,8; con *k* = 2 y α = 0,01, *i* = 1,01.

**4. Ley de dilución de Ostwald.** Para un electrolito débil 1:1, AB ⇌ A⁺ + B⁻ con concentración total *c*, la constante es K = α²c/(1 − α). De ella se despeja α resolviendo una ecuación de segundo grado. Para un ácido acético con K = 1,8×10⁻⁵ (valor de manual, ⚠️ verificar), el cálculo en Python da α = 0,42 % a 1 M, 1,33 % a 0,1 M, 4,15 % a 0,01 M, 12,5 % a 0,001 M y 34,4 % a 0,0001 M. Obsérvese que α crece al diluir, como pedía la teoría.

**5. Definiciones de ácido y base.** Un ácido libera H⁺ en agua; una base, OH⁻. Es la definición de Arrhenius [S1]. Sirve para disoluciones acuosas y falla fuera de ellas (el amoníaco no tiene OH⁻ en su fórmula).

**6. Supuestos de la teoría.** (a) Los iones se mueven de forma independiente. (b) La ley de acción de masas vale para el equilibrio de disociación. (c) La conductividad es proporcional al número de iones. Los tres supuestos son razonables para electrolitos débiles diluidos y fallan en los fuertes, como se verá en la unidad 15.

**Actividad:** calcula α para un ácido débil con K = 1,0×10⁻⁵ a c = 0,05 M y a c = 0,005 M, y explica con una frase el cambio. **Evidencia:** los dos cálculos con la ecuación de segundo grado y una comprobación sustituyendo en K. **Fuentes:** [S4]; [S1]; [P2]; [B2].

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/svante-arrhenius.md)
