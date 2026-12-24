# Expediente Nobel Física 1953 · Zernike

## Unidad 11 — Ejemplos: calcular el contraste

Todos los números son cálculos propios con valores supuestos para practicar, no medidas.

**Nivel 1: el desfase.** Una estructura de espesor t = 2 µm tiene un índice que supera al del medio en Δn = 0,01. Con λ = 550 nm, la diferencia de camino es Δn·t = 20 nm, y φ = 2π × 20/550 ≈ 0,228 rad, unos 13 grados.

**Nivel 2: campo claro.** La amplitud de salida es e^(iφ), de módulo 1. La intensidad es 1, igual que el fondo. Contraste nulo, aunque el desfase no sea despreciable.

**Nivel 3: placa sin absorción.** Se gira un cuarto de vuelta solo la onda directa. La expresión exacta, para un objeto pequeño en un fondo amplio, es I = |±i·a + e^(iφ) − 1|² = 2 − 2cos φ ± 2a·sin φ + a². Con a = 1 sale I ≈ 1,50 en un sentido y 0,60 en el otro. El fondo vale 1. La aproximación lineal 1 ± 2φ daría 1,46 y 0,54.

**Nivel 4: placa absorbente.** Con a = 0,5 el fondo vale 0,25 y el objeto, 0,53 o 0,075. Respecto del fondo, el contraste pasa a ser de +111 % o −70 %. La imagen entera es más oscura, pero el objeto se distingue mejor. La fórmula lineal 2φ/a predice ±91 %: ya no es muy precisa.

**Cómo leer los resultados.** La asimetría entre los dos sentidos viene de los términos de orden φ², que la aproximación lineal desprecia.

**Errores comunes.** (1) Sumar intensidades en lugar de amplitudes. (2) Girar la onda entera: entonces nada cambia, porque solo importa la fase relativa. (3) Creer que más absorción siempre es mejor: con a muy pequeño el fondo se apaga, se pierde luz y la relación deja de ser lineal. (4) Usar 2φ/a con desfases grandes. (5) Olvidar convertir nanómetros y micrómetros.

**Pregunta:** ¿qué ocurre con la intensidad si la placa gira la onda directa media vuelta?

**Actividad:** repite los niveles 1 a 4 con t = 4 µm y el mismo Δn, y responde la pregunta con la expresión |−1 + e^(iφ) − 1|². Compara con las aproximaciones. **Evidencia:** los cálculos con unidades. **Fuentes:** cálculo propio a partir del modelo descrito en Ferwerda, «Frits Zernike: life and achievements», *Optical Engineering* 32 (1993), 3176-3181.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1950s/frits-zernike.md)
