# Expediente Nobel Física 1915 · Bragg (W. H.)

## Unidad 11 — Ejemplos: ángulos, órdenes e intensidades

Todos los cálculos se verificaron con Python. Usamos λ = 0,615 Å (rodio) y d = 2,81 Å (sal gema), valores del artículo de 1921.

**Ejemplo básico.** Primer orden de la cara 100: sen θ = λ/2d = 0,1094, θ = 6,28°. La cámara debe situarse a 2θ = 12,6°.

**Ejemplo intermedio.** Tercer orden: sen θ = 3 × 0,1094 = 0,3283, θ ≈ 19,2°, 2θ = 38,3°. La tabla del artículo anota la cámara en 38° 25′: coincide a pocos minutos.

**Ejemplo con otra familia.** Para la reflexión 311, con arista cúbica a = 5,62 Å y d = a/√11 = 1,69 Å, resulta θ = 10,46° y 2θ = 20,9°. El artículo anota 20° 50′.

**Cuidado con la notación.** El artículo llama «100» a planos separados 2,81 Å, la mitad de la arista cúbica. En la notación actual serían los (200). Mezclar convenciones duplica o divide distancias.

**Ejemplo avanzado.** La distancia puede estimarse sin rayos X: con masa molar 58,44 g/mol, densidad 2,165 g/cm³ y número de Avogadro, cada átomo ocupa un cubo de arista d = (M / 2ρN)^(1/3) = 2,82 Å (valores modernos; cálculo propio). Concuerda con el 2,81 del artículo.

**Ejemplo de intensidad.** Si la intensidad variara como 1/sen²θ, los órdenes 1, 2 y 3 darían 100, 25 y 11. Lo medido es 100, 18,7 y 6,25: cae más deprisa. Al añadir el factor de temperatura que usa el artículo (B = 4,12) se obtiene 100, 21,6 y 7,5, más cerca, aunque no igual.

**Errores comunes.** Medir θ desde la perpendicular; poner la cámara en θ en vez de 2θ; confundir el orden n con la familia de planos; creer que un pico más alto indica planos más separados.

**Pregunta:** ¿por qué no es raro que un modelo mejorado siga sin coincidir exactamente?

**Actividad:** Calcula θ y 2θ para el segundo orden de 100 y para la reflexión 111 (d = 3,24 Å). **Evidencia:** para el segundo orden θ ≈ 12,6° y 2θ ≈ 25,3°; para 111, θ ≈ 5,4° y 2θ ≈ 10,9°, con el desarrollo. **Fuentes:** Bragg, James y Bosanquet (1921); cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/william-bragg.md)
