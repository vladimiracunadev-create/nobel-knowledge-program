# Expediente Nobel Química 1926 · Svedberg

## Unidad 19 — Práctica: proyecto integrador y rúbrica

**Desafío.** Actúa como revisor de un laboratorio que afirma que una proteína «X» es una sola especie de unos 64 000 g/mol. Solo trabajas con los datos de este ejercicio, que son **ficticios**: s = 4,40 S, D = 6,3·10⁻¹¹ m²/s, v̄ = 0,740 mL/g, ρ = 998,2 kg/m³, T = 293,15 K. En equilibrio a 10 000 rpm, concentraciones relativas 1,00 a 4,50 cm; 2,25 a 4,75 cm; 5,30 a 5,00 cm.

**Tareas.** (a) Calcula M con la ecuación de Svedberg. (b) Calcula la masa aparente entre 4,50 y 4,75 cm y entre 4,75 y 5,00 cm. (c) Decide si los datos apoyan una sola especie. (d) Escribe un informe de máximo 700 palabras que incluya las tres fechas del premio, un control que pedirías y un límite de cada método.

**Solución comprobada en Python.** (a) 1 − v̄ρ = 0,261; M = 4,40·10⁻¹³·8,3145·293,15 / (6,3·10⁻¹¹·0,261) ≈ 65 100 g/mol. (b) Con M_ap = 2RT ln(c₂/c₁)/[(1 − v̄ρ)ω²(r₂² − r₁²)], la primera zona da unos 59 600 g/mol y la segunda unos 59 800 (ω = 1 047,2 rad/s). (c) La masa aparente es casi constante y no crece hacia el fondo: no hay señal de agregados. Pero queda en torno a un 8 % por debajo del valor de (a), así que hay que revisar v̄, D o la no idealidad antes de firmar. (d) Respuesta libre.

**Ruta sin programación:** calculadora científica y papel. **Ruta técnica:** un guion corto; no hacen falta bibliotecas.

**Rúbrica (0–4 por criterio, máximo 20).** Exactitud y unidades; fundamentación de las fórmulas; interpretación de la discrepancia; contexto histórico y tres fechas; claridad y atribuciones. Se considera progreso suficiente con 15 o más y al menos 3 en exactitud y en interpretación. No es una acreditación.

**Autoevaluación.** ¿Puedes explicar sin mirar por qué en equilibrio no se necesita D? ¿Por qué *s* no basta? ¿Qué diría una masa aparente creciente con el radio?

**Seguridad.** No hay prácticas de laboratorio ni aparatos giratorios, caseros o de otro tipo: todo el proyecto es cálculo y lectura.

**Actividad:** entrega cálculos, informe y autoevaluación. **Evidencia:** trabajo reproducible y al menos 3/4 en exactitud e interpretación. **Fuentes:** [UD]; [SVU]; [B1].

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/the-svedberg.md)
