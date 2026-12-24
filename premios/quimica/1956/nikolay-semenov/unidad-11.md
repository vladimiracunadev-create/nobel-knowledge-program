# Expediente Nobel Química 1956 · Semenov

## Unidad 11 — Ejemplos: contar portadores sin química

Estos ejercicios usan un modelo abstracto: generaciones de portadores con un promedio k de sucesores. No representan ninguna reacción real.

**Nivel 1.** Con N0 = 100 y k = 1, tras cualquier número de generaciones hay 100. Es la cadena lineal: el producto se acumula y los portadores se mantienen.

**Nivel 2.** Con k = 0,5: 100, 50, 25, 12,5 (en promedio). La cadena se extingue. La suma de portadores de todas las generaciones tiende a 200, es decir, N0 dividido por 1 menos k. Cada portador inicial da lugar, en total, a dos actuaciones.

**Nivel 3.** Con k = 2: 100, 200, 400, 800. En diez generaciones se multiplica por 1 024. El crecimiento es multiplicativo, no aditivo.

**Nivel 4: longitud de cadena lineal.** Si en cada paso hay una probabilidad p de continuar, el número medio de pasos, contando el primero, es 1 dividido por 1 menos p. Con p = 0,9 son 10; con p = 0,99 son 100; con p = 0,999 son 1 000. Obsérvese que pasar de 0,99 a 0,999 parece un cambio mínimo y multiplica por diez la longitud. Por eso una traza de algo que capture portadores puede tener un efecto grande.

**Errores comunes.** Uno: creer que k mayor que 1 significa que cada portador deja exactamente k sucesores; es un promedio, y algunos no dejan ninguno. Dos: confundir propagación con ramificación; la primera produce mucho producto sin aumentar los portadores. Tres: suponer que el crecimiento exponencial dura para siempre; los reactivos se agotan y el modelo deja de valer. Cuatro: pensar que un catalizador y un portador de cadena son lo mismo; ambos se regeneran en un ciclo, pero un portador puede destruirse fácilmente y debe volver a generarse.

**Pregunta:** ¿por qué cerca de k = 1 o de p = 1 cambios muy pequeños tienen consecuencias tan grandes?

**Actividad:** calcula la suma para k = 0,9 y para k = 0,99 con N0 = 1 y compara. Explica qué ocurre con la fórmula cuando k se acerca a 1 y por qué deja de servir si k es mayor. **Evidencia:** cálculos escritos y una frase de interpretación. **Fuentes:** análisis propio; serie geométrica de matemática elemental.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1950s/nikolay-semenov.md)
