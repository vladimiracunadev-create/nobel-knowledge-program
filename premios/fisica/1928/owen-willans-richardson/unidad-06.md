# Expediente Nobel Física 1928 · Richardson

## Unidad 06 — Fundamentos: barrera, temperatura y función de trabajo

Cuatro ideas bastan para entender la ley.

**Temperatura absoluta.** Se mide en kelvin. La energía térmica típica por partícula es del orden de kT, con k = 1,380649 × 10⁻²³ J/K. A 2 000 K, kT vale unos 0,172 eV.

**Función de trabajo, W.** Es la energía mínima para sacar un electrón del metal hasta el vacío cercano. Para los metales habituales es de algunos electronvoltios, decenas de veces mayor que kT incluso con el filamento al rojo blanco.

**Distribución de energías.** No todos los electrones tienen la energía media. Hay una cola de electrones muy energéticos, cada vez menos numerosos. Solo los que llegan a la superficie con energía suficiente en la dirección perpendicular escapan. Su proporción varía aproximadamente como e^(−W/kT).

**Corriente de saturación, J.** Es la carga que sale por unidad de área y de tiempo cuando ninguna vuelve.

Con estas piezas, la forma moderna es J = A_G·T²·e^(−W/kT). El factor exponencial expresa la rareza de los electrones capaces de escapar; el factor T² recoge cuántos golpean la superficie y cómo se reparten sus energías. A_G es una constante que depende del material; su valor ideal teórico es A₀ = 4πmk²e/h³ ≈ 1,2 × 10⁶ A·m⁻²·K⁻², que he recalculado con Python (1,20173 × 10⁶).

Un ejemplo con W = 4,5 eV y A_G = A₀: a 2 000 K resulta J ≈ 22 A/m²; a 2 200 K, unos 286 A/m²; a 2 500 K, cerca de 6 370 A/m² (cálculos propios). Un 25 % más de temperatura multiplica la corriente por casi 300.

Richardson usó en 1901 la potencia T^(1/2) en vez de T². La diferencia importa para la teoría, pero apenas para los datos, como se ve en la unidad 11.

La analogía de la evaporación, que él mismo empleó, ayuda: un líquido pierde primero sus moléculas más rápidas. Pero es una analogía; los electrones de un metal obedecen una estadística cuántica que la imagen clásica no recoge.

**Pregunta:** ¿por qué la corriente es apreciable si kT es mucho menor que W?

**Actividad:** calcula W/kT para W = 4,5 eV a 1 000, 2 000 y 3 000 K y el valor de e^(−W/kT) en cada caso. **Evidencia:** la tabla y una frase sobre cuántos órdenes de magnitud separa cada paso.

**Fuentes:** Wikipedia, «Thermionic emission»; Richardson (1921), cap. II; constantes del SI 2019; cálculos propios.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/owen-willans-richardson.md)
