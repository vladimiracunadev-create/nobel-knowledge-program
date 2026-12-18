# Expediente Nobel Química 1903 · Arrhenius

## Unidad 11 — Ejemplos: tres problemas graduados con solución comprobada

**Pregunta:** ¿cómo se aplican α, *i* y la ecuación de Arrhenius a datos concretos?

Todos los cálculos se ejecutaron en Python; los datos de entrada son ilustrativos o de manual (⚠️ verificar), no mediciones de Arrhenius.

**Ejemplo 1 (nivel básico): α de un ácido débil.** Ácido acético, K = 1,8×10⁻⁵. Para *c* = 0,1 M: α²c/(1 − α) = K → x = [H⁺] se obtiene de x²/(c − x) = K, con x = 1,33×10⁻³ M, α = 1,33 % y pH = 2,88. Para *c* = 0,001 M: α = 12,5 %, pH = 3,90. Al diluir 100 veces, α se multiplica por unas 9,4 y el pH sube solo en 1,03 unidades. Comprobación: sustituir en K reproduce 1,8×10⁻⁵.

**Ejemplo 2 (nivel intermedio): α desde la conductividad.** Si Λ₀ = 390,5 S·cm²/mol y a 0,1 M se mide Λ = 5,2 S·cm²/mol (valores de manual, redondeados, ⚠️), entonces α = Λ/Λ₀ = 0,01332 y K = α²c/(1 − α) = 1,80×10⁻⁵, coherente con el ejemplo 1. Aquí dos caminos independientes (un equilibrio de pH y una conductividad) dan la misma K, que es el tipo de contraste que usó Arrhenius.

**Ejemplo 3 (nivel intermedio): Eₐ y su efecto.** Con k = 1,0×10⁻⁴ s⁻¹ a 300 K y 4,0×10⁻⁴ s⁻¹ a 320 K: Eₐ = R·ln(k₂/k₁)/(1/T₁ − 1/T₂) = 55,3 kJ/mol. Con la regla de manual de «doble por cada 10 °C», comprueba: para Eₐ = 50 kJ/mol, la razón entre 308,15 K y 298,15 K es 1,92; para 30 kJ/mol, 1,48; para 75 kJ/mol, 2,67; para 100 kJ/mol, 3,70. La regla es solo orientativa.

**Ejemplo 4 (nivel avanzado): recuperar parámetros con una recta.** Se generaron en Python datos sintéticos con Eₐ = 60 kJ/mol y A = 1×10⁹ s⁻¹ a 290, 300, 310, 320 y 330 K. Al ajustar ln k frente a 1/T se obtiene pendiente −7216 K, es decir, Eₐ = 60,0 kJ/mol, y A = 1,0×10⁹. Un ajuste que no reproduce lo que se puso es una señal de error de código.

**Errores comunes.** (1) Usar °C en lugar de K en la ecuación. (2) Confundir ln con log₁₀ (la pendiente cambia por un factor 2,303). (3) Tratar α como constante al cambiar la concentración. (4) Aplicar la fórmula *i* = 1 + (*k* − 1)α a un electrolito fuerte y creer que α ≈ 0,9 es una fracción física. (5) Extrapolar Eₐ fuera del intervalo de temperaturas medido.

**Actividad:** resuelve el ejemplo 2 con otros datos de tu elección (Λ y Λ₀ de una tabla de manual, que cites) y compara K con la tabulada. **Evidencia:** el cálculo paso a paso con unidades y la comparación. **Fuentes:** [S4]; [S5]; [P2]; [P3].

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/svante-arrhenius.md)
