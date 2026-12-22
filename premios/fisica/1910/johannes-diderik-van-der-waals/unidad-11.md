# Expediente Nobel Física 1910 · Van der Waals

## Unidad 11 — Ejemplos resueltos, del cálculo directo a los estados correspondientes

**Nivel 1. Presión de un gas real.** CO₂, 1 mol, 1 L, 300 K, *a* = 0,36 Pa·m⁶/mol², *b* = 4,267 × 10⁻⁵ m³/mol. p = RT/(V − b) − a/V² = 26,06 − 3,60 = 22,46 bar. El gas ideal daría 24,94 bar.

**Nivel 2. Constantes críticas.** *T_c = 8a/27Rb* = 300,7 K y *p_c = a/27b²* = 7,32 MPa; los valores tabulados son 304,19 K y 7,38 MPa. La coincidencia es casi obligada porque *a* y *b* se obtienen de esos datos (unidad 7).

**Nivel 3. Volumen de las moléculas.** Si *b* = (2π/3)·N_A·d³, para CO₂ resulta un diámetro *d* ≈ 0,32 nm; para N₂, 0,31 nm (cálculo propio, suponiendo esferas).

**Nivel 4. Estados correspondientes.** Con variables reducidas la ecuación es universal: p_r = 8T_r/(3V_r − 1) − 3/V_r². Para T_r = 0,95, 0,90 y 0,85 las presiones de vapor reducidas son 0,812, 0,647 y 0,504. Es decir, el modelo predice que *todas* las sustancias, al 90 % de su temperatura crítica, hierven al 65 % de su presión crítica. Para CO₂ el valor experimental cercano a 0 °C ronda 0,47 (`⚠️ pendiente de verificación` del dato): la regularidad cualitativa funciona, la cifra no.

**Errores comunes.** Usar litros con *a* en unidades SI; creer que *b* es el volumen propio de las moléculas (es unas cuatro veces mayor en el caso diluido); interpretar el tramo inestable como datos reales; olvidar que *T* va en kelvin.

**Pregunta:** ¿qué ejemplo pone realmente a prueba la teoría y cuál solo la reformula?

**Actividad:** resuelve los niveles 1 y 2 para el argón (*a* = 0,1355; *b* = 3,201 × 10⁻⁵, SI). **Evidencia:** cálculos con unidades y comparación con 150,8 K y 4,87 MPa. **Fuentes:** Wikipedia, «Van der Waals constants» y «Critical point»; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/johannes-diderik-van-der-waals.md)
