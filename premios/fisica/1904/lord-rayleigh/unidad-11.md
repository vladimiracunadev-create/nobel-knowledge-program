# Expediente Nobel Física 1904 · Rayleigh

## Unidad 11 — Ejemplos: problemas graduados con números verificados

Todos los cálculos de esta unidad se comprobaron con Python. Son ejercicios nuestros con datos modernos, no reconstrucciones de lo que Rayleigh calculó.

**Ejemplo 1 (nivel inicial): diferencia de densidad.** Con 2,3103 (atmosférico, 1892) y 2,2990 (media del químico) el exceso relativo es (2,3103 − 2,2990)/2,3103 = 0,49 %. Con 2,3100 y 2,2990, 0,48 %; con 2,3103 y 2,3001, 0,44 %. Conclusión: del orden de medio por ciento.

**Ejemplo 2 (intermedio): ¿cuánto argón explica el exceso?** Fracción de argón en el «nitrógeno» del aire, con valores modernos: 0,934 / (78,084 + 0,934) = 1,18 %. Aumento de densidad: 1,18 % × (39,948/28,013 − 1) = 1,18 % × 0,426 = **0,50 %**. Coincide con lo observado. Error común: sumar los porcentajes sin ponderar por la masa molar.

**Ejemplo 3 (intermedio): dispersión λ⁻⁴.** Cociente de intensidades dispersadas (I ∝ λ⁻⁴): azul 450 nm frente a rojo 650 nm, (650/450)⁴ = 4,35; violeta 400 frente a rojo 700, (700/400)⁴ = 9,38; azul 450 frente a violeta 400, (400/450)⁴ = 0,62, es decir, el violeta se dispersa 1,6 veces más que el azul. Entonces, ¿por qué el cielo no es violeta? Porque el Sol emite menos violeta que azul y el ojo es menos sensible a él (Wikipedia, «Rayleigh scattering»).

**Ejemplo 4 (avanzado): orden de magnitud de la atenuación.** Wikipedia da para el N₂ una sección eficaz de 5,1 × 10⁻³¹ m² a 532 nm. Con una densidad numérica de 2,5 × 10²⁵ m⁻³ (aire cerca del suelo, tratado como N₂ puro), la longitud de atenuación es 78 km a 532 nm, 40 km a 450 nm y 175 km a 650 nm. Con una atmósfera homogénea de 8 km (modelo de juguete), transmitiría el 82 % del azul de 450 nm y el 96 % del rojo de 650 nm. Son estimaciones gruesas.

**Ejemplo 5: criterio de Rayleigh.** θ ≈ 1,22 λ/D. Ojo con pupila de 3 mm y λ = 550 nm: 2,24 × 10⁻⁴ rad ≈ 46″. Telescopio de 10 cm: 6,7 × 10⁻⁶ rad ≈ 1,4″. Microscopio (fórmula de Wikipedia, 1,22λ/(NA_cond + NA_obj)) con λ = 400 nm y aperturas 1,45 y 0,95: ≈ 203 nm.

**Errores comunes.** Confundir «inerte» con «inexistente»; suponer que el cielo es azul porque refleja el mar (falso: es dispersión en el aire); aplicar 1,22λ/D a objetos que no son fuentes puntuales; creer que el criterio es un límite físico duro.

**Pregunta:** en el ejemplo 2, ¿qué ocurriría con el resultado si el contaminante fuera neón (M ≈ 20 g/mol) con la misma fracción en volumen?

**Actividad:** repite el ejemplo 2 con helio (M ≈ 4,0 g/mol) y neón; interpreta el signo del resultado. **Evidencia:** los cálculos con signo y una frase de explicación. Referencia: helio −1,18 % × 0,857 = −1,0 %, neón −1,18 % × 0,28 = −0,33 % (cálculo propio, aproximando con M = 4,0 y 20,18). **Fuentes:** Wikipedia, «Rayleigh scattering» y «Angular resolution»; masas molares estándar (⚠️ IUPAC no abierto).

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/lord-rayleigh.md)
