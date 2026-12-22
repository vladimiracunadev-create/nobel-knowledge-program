# Expediente Nobel Física 1926 · Perrin

## Unidad 11 — Ejemplos: calcula el número de Avogadro

**Ejemplo 1: masa efectiva.** Con a = 0,212 μm y diferencia de densidad 206,7 kg/m³:

m* = (4/3)πa³ · 206,7 ≈ 8,25 × 10⁻¹⁸ kg

**Ejemplo 2: ajuste.** Con T = 293 K, ajustando por mínimos cuadrados el logaritmo de 100, 47, 22,6 y 12 frente a 5, 35, 65 y 95 μm, la pendiente es −2,36 × 10⁴ m⁻¹. Entonces:

N = −pendiente · RT / (m* g) ≈ 7,1 × 10²³

El resultado es cercano al 7,05 × 10²³ de Perrin y a la vez mayor que el valor actual, 6,022 × 10²³. La altura a la que la concentración se reduce a la mitad es unos 29 μm.

**Ejemplo 3: sensibilidad.** Como N es inversamente proporcional a a³, un radio 1 % mayor baja N un 3 %; uno 5 % mayor, casi un 14 %.

**Ejemplo 4: desplazamiento.** Para un grano de ese radio en agua (η ≈ 1,0 × 10⁻³ Pa·s, valor aproximado), la fórmula de Einstein en una dirección es ⟨x²⟩ = RT t / (3πηaN). En 30 s resulta un desplazamiento típico de unos 7,8 μm; en 120 s, 15,6 μm. Cuadruplicar el tiempo duplica la distancia, no la cuadruplica.

**Errores comunes:** usar la densidad del grano sin restar la del agua; mezclar micrómetros y metros; tomar logaritmo decimal cuando la fórmula pide natural; confundir radio y diámetro, que cambia el resultado ocho veces.

**Pregunta:** ¿qué dato de entrada domina la incertidumbre del resultado?

**Actividad:** repite el ejemplo 2 usando solo la primera y la última altura, y compara con el ajuste de los cuatro puntos.

**Evidencia:** hoja de cálculo o código con unidades en cada columna.

**Fuentes:** datos del extracto de Soddy; Wikipedia, «Avogadro constant»; cálculos propios verificados con Python (R = 8,314; g = 9,81).

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/jean-baptiste-perrin.md)
