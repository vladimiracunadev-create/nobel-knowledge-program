# Expediente Nobel Física 1909 · Braun

## Unidad 06 — Fundamentos: circuito LC, amortiguamiento y acoplamiento

**Circuito LC.** Un condensador (capacidad C) y una bobina (inductancia L) intercambian energía: campo eléctrico, campo magnético, y vuelta. La frecuencia natural es f = 1/(2π√(LC)). Con L = 20 µH y C = 2 nF, f ≈ 796 kHz y la longitud de onda correspondiente es c/f ≈ 377 m. Si C se multiplica por cuatro, f se divide por dos.

**Energía.** El condensador almacena E = ½CV². Con 2 nF cargados a 30 kV son 0,9 J. Es un dato de ejercicio, no una receta: no se debe construir nada así.

**Amortiguamiento.** Toda pérdida (calor, chispa, radiación) reduce la amplitud. El factor de calidad Q mide cuántas oscilaciones sobreviven: la amplitud cae a 1/e tras unos Q/π ciclos. Con Q = 5 son 1,6 ciclos; con Q = 50, unos 16; con Q = 200, unos 64.

**Ancho de banda.** Cuantos menos ciclos dura una oscilación, más frecuencias contiene: la anchura relativa es del orden de 1/Q.

**Acoplamiento.** Dos bobinas próximas comparten campo magnético; el coeficiente k va de 0 (independientes) a 1. Para dos circuitos iguales y sin pérdidas, las frecuencias propias del conjunto son f₀/√(1+k) y f₀/√(1−k). Con f₀ = 796 kHz y k = 0,2 resultan 726 y 890 kHz; con k = 0,05, 777 y 816 kHz. La energía pasa de un circuito a otro y vuelve con una frecuencia de batido igual a la diferencia: más rápida cuanto mayor es k.

**Supuestos.** Estas fórmulas suponen componentes concentrados y lineales y pérdidas pequeñas. El explosor no es lineal, y una antena es un sistema distribuido. El modelo orienta, no sustituye la medida.

**Pregunta:** ¿qué ventaja y qué coste tiene reducir k?

**Actividad:** calcula las dos frecuencias para k = 0,6 (resultado esperado: unos 629 y 1258 kHz) y explica qué le pasa a un receptor sintonizado a f₀.

**Evidencia:** la tabla de frecuencias para k = 0,05; 0,2 y 0,6 con la diferencia entre ambas.

**Fuentes:** física estándar de circuitos resonantes; Russer (2009) sobre los dos modos del transmisor de Braun; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1900s/ferdinand-braun.md)
