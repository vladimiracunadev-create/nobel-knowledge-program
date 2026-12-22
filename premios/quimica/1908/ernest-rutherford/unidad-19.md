# Expediente Nobel Química 1908 · Rutherford

## Unidad 19 — Práctica: proyecto integrador y rúbrica

**Desafío principal.** Con datos publicados en 1900 sobre la emanación del torio [S6]:

| t (s) | 0 | 28 | 62 | 118 | 155 | 210 | 272 | 360 |
|---|---|---|---|---|---|---|---|---|
| I/I₀ | 1,00 | 0,69 | 0,51 | 0,23 | 0,14 | 0,067 | 0,041 | 0,018 |

(a) Representa ln(I/I₀) frente a t. (b) Ajusta una recta y obtén λ y la semivida. (c) Compara con 55,6 s [S12] y calcula la diferencia porcentual. (d) Con 4 días de semivida, construye las curvas de decaimiento y recuperación del torio X de 0 a 16 días, cada 4. (e) Escribe un informe de máximo 800 palabras: qué demuestra cada curva, qué no, y por qué Soddy debe aparecer en la historia.

**Solución comprobada (Python).** (b) Mínimos cuadrados sobre los ocho puntos: λ ≈ 0,01145 s⁻¹, T ≈ 60,6 s. (c) (60,6 − 55,6)/55,6 ≈ 9 %. (d) Decaimiento: 100; 50; 25; 12,5; 6,25 %. Recuperación: 0; 50; 75; 87,5; 93,75 %. (a) y (e) son de elaboración propia.

**Rutas.** Sin programación: papel milimetrado, calculadora y una recta trazada a ojo (se aceptan semividas entre 55 y 65 s). Técnica: hoja de cálculo o un guion de Python con el módulo `math`.

**Rúbrica (0–4 por criterio, máximo 20).**

1. Exactitud del cálculo.
2. Gráfica con ejes, unidades y puntos visibles.
3. Interpretación de residuos y límites.
4. Contexto: tres fechas y sin presentismo.
5. Claridad y atribución de fuentes.

Orientación formativa: 15 o más, con al menos 3 en exactitud y en límites, indica progreso suficiente. No es una acreditación.

**Preguntas de razonamiento.** ¿Por qué conviene ajustar el logaritmo y no la corriente? ¿Qué puntos pesan más en ese ajuste y es eso deseable? ¿Qué patrón en los residuos delataría una mezcla de dos sustancias?

**Autoevaluación.** ¿Puedes explicar sin mirar el equilibrio del torio X, la diferencia entre alfa y beta, el control de Royds y por qué el núcleo no estaba en la motivación?

**Seguridad.** No hay prácticas de laboratorio: todo se hace con datos publicados. No se manipulan fuentes radiactivas.

**Actividad:** entrega cálculos, gráfica, informe y autoevaluación. **Evidencia:** trabajo reproducible con al menos 3/4 en exactitud y límites. **Fuentes:** [S6]; [S12]; [S3]; [B1].

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/ernest-rutherford.md)
