# Expediente Nobel Medicina 1924 · Einthoven

## Unidad 11 — Ejemplos: escalas, ritmo y proyecciones con datos inventados

Todos los números de esta unidad son **ficticios**, creados para practicar aritmética. No proceden de ninguna persona.

**Problema 1: tiempo.** En un trazado sintético a 25 mm/s, dos picos R están separados 20 mm. El intervalo es 20 ÷ 25 = 0,8 s. Un ritmo regular así repetiría 60 ÷ 0,8 = 75 ciclos por minuto.

**Problema 2: tensión.** Con 10 mm por milivoltio, una desviación de 12 mm equivale a 1,2 mV.

**Problema 3: coherencia.** En el mismo instante, I = +0,5 mV y III = +0,7 mV. Entonces II debe ser +1,2 mV. Si alguien informa otro valor para II, hay un error de lectura, de sincronía o de conexión.

**Problema 4: dirección.** En el modelo equilátero, sea M la longitud de la flecha y θ su ángulo. Las derivaciones son I = M cos θ, II = M cos(θ − 60°) y III = M cos(θ − 120°). La componente horizontal es I = 0,5. La vertical es (II + III) ÷ √3 = 1,9 ÷ 1,732 ≈ 1,10. Así, θ ≈ 65,5° y M ≈ 1,21 mV. Al sustituir se recuperan 0,5, 1,2 y 0,7: el cálculo se ha comprobado con Python.

**Errores comunes.** Confundir milímetros con milisegundos; sumar valores tomados en instantes distintos; aplicar II = I + III a los máximos de cada derivación, que no tienen por qué ocurrir a la vez; creer que la flecha es una estructura anatómica; y leer una altura sin conocer la calibración.

La representación útil es doble: la curva muestra cómo cambia una derivación en el tiempo; el diagrama de flechas muestra cómo se relacionan las tres en un instante. Ninguna sustituye a la otra.

Antes de dar un resultado, escribe siempre la unidad y el supuesto empleado.

**Pregunta:** ¿Por qué no basta sumar las alturas máximas de I y III para obtener la altura máxima de II?

**Actividad:** Repite el problema 4 con I = 0,8 y III = 0,2 mV (ficticios) y comprueba el resultado sustituyendo.

**Evidencia:** Solución: II = 1,0 mV; θ ≈ 40,9°; M ≈ 1,06 mV.

**Fuentes:** [Wikipedia (en), Einthoven's triangle](https://en.wikipedia.org/wiki/Einthoven%27s_triangle); [Encyclopedia.com, Einthoven (incluye el Complete Dictionary of Scientific Biography)](https://www.encyclopedia.com/people/medicine/medicine-biographies/willem-einthoven); [Burnett (1985), Medical History Suppl. 5](https://doi.org/10.1017/S0025727300070514).

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1920s/willem-einthoven.md)
