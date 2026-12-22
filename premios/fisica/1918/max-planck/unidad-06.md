# Expediente Nobel Física 1918 · Planck

## Unidad 06 — Fundamentos: entropía, probabilidad y energía media

**Pregunta:** ¿qué conceptos mínimos hacen falta para seguir la deducción de 1900?

**Temperatura y entropía.** La entropía S mide, en la lectura de Boltzmann, de cuántas maneras microscópicas W puede realizarse un estado: S = k ln W. La temperatura se relaciona con ella mediante 1/T = dS/dU: indica cuánta entropía gana un sistema al recibir energía.

**Equipartición.** La física estadística clásica asigna a cada oscilador en equilibrio una energía media kT, sea cual sea su frecuencia. Con la relación de la unidad 5 eso da u = 8πν²kT/c³, la fórmula de Rayleigh-Jeans: buena a baja frecuencia, absurda a alta.

**Elementos de energía.** Planck supuso que, para contar, la energía total de N resonadores se divide en P porciones iguales de tamaño ε. El número de repartos es

W = (N + P − 1)! / [(N − 1)! P!].

Ejemplo comprobable: con N = 3 resonadores y P = 4 porciones hay 6!/(2!·4!) = 15 repartos.

**El tamaño de la porción.** La ley del desplazamiento exige que la entropía dependa de U/ν. Eso obliga a que ε sea proporcional a la frecuencia: ε = hν.

**Energía media resultante.** Aplicando las definiciones anteriores se obtiene

U = hν / (exp(hν/kT) − 1).

Fíjate en la variable x = hν/kT, que compara el tamaño de la porción con la energía térmica típica. Si x es pequeño, U ≈ kT: se recupera lo clásico. Si x es grande, U cae exponencialmente: a un resonador de alta frecuencia casi nunca le llega una porción entera. Cálculo propio: U/kT vale 0,995 para x = 0,01; 0,582 para x = 1; 0,034 para x = 5 y 0,00045 para x = 10.

**Actividad:** enumera a mano los 15 repartos de 4 porciones entre 3 resonadores y verifica la fórmula. **Evidencia:** la lista completa sin repeticiones. **Fuentes:** conferencia Nobel de Planck; Giulini y Straumann; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/max-planck.md)
