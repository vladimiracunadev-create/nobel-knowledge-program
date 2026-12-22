# Expediente Nobel Física 1918 · Planck

## Unidad 07 — Métodos: interpolar la entropía y contar repartos

**Pregunta:** ¿cómo se pasa de unas medidas a una fórmula, y de la fórmula a una explicación?

Planck usó dos métodos distintos en dos momentos distintos. Conviene separarlos.

**Primer método: interpolación (octubre de 1900).** Trabajaba con la segunda derivada de la entropía del resonador respecto de su energía. La ley de Wien equivale a que d²S/dU² sea proporcional a −1/U. El comportamiento medido a longitudes de onda largas (energía proporcional a T) equivale a que sea proporcional a −1/U². Planck propuso la expresión más sencilla que contiene ambos límites:

d²S/dU² = −k / [U (U + hν)],

escrita aquí con las constantes actuales. Si U es mucho menor que hν, domina el término de Wien; si es mucho mayor, el clásico. Integrando dos veces y usando 1/T = dS/dU se obtiene la ley de radiación. Es un método legítimo para hallar una forma, pero no la explica.

**Segundo método: conteo estadístico (diciembre de 1900).** Planck buscó una entropía S = k ln W cuyo resultado fuese el anterior. Contó los repartos de porciones entre resonadores (unidad 6), aplicó la aproximación de Stirling para números muy grandes y obtuvo

S/N = k [(1 + U/ε) ln(1 + U/ε) − (U/ε) ln(U/ε)].

Comprobación propia: con U/ε = 2 la fórmula límite da S/Nk = 1,9095; el conteo exacto da ln W/N = 1,612 para N = 10, 1,868 para N = 100 y 1,9089 para N = 10 000. La aproximación mejora al crecer N.

**Cómo se evaluó.** El criterio fue el acuerdo con las medidas de Rubens, Kurlbaum y otros, y la coherencia de las constantes obtenidas con datos independientes (carga elemental, número de Avogadro).

El método de diciembre no es el de una estadística moderna de fotones: según Giulini y Straumann, para Planck se trataba de un conteo clásico, sin partículas indistinguibles en sentido actual.

**Actividad:** deriva dS/dU a partir de la expresión de S/N e iguala a 1/T para despejar U. **Evidencia:** el desarrollo que termina en U = ε/(exp(ε/kT) − 1). **Fuentes:** Giulini y Straumann; conferencia Nobel; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/max-planck.md)
