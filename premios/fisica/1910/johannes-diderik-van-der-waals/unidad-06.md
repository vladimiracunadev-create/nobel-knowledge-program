# Expediente Nobel Física 1910 · Van der Waals

## Unidad 06 — Fundamentos: volumen excluido, atracción y ecuación de estado

Una **ecuación de estado** relaciona presión *p*, volumen *V* y temperatura *T* de una sustancia en equilibrio. La del gas ideal supone partículas puntuales que no se atraen. Van der Waals corrige ambas cosas.

**Volumen excluido.** Las moléculas no pueden solaparse. El volumen libre es *V − b*. Como hay menos espacio, chocan con la pared más a menudo y la presión sube. En el modelo de esferas duras diluidas, *b* es cuatro veces el volumen propio de las moléculas de un mol, y disminuye al comprimir.

**Atracción.** Una molécula del interior es atraída por igual en todas direcciones; una junto a la pared es frenada hacia dentro. La corrección es proporcional a las moléculas que están cerca de la pared y a las que tiran de ellas; ambas son proporcionales a la densidad 1/*V*, de donde *a/V²*. La presión baja.

La ecuación:

> (p + a/V²)(V − b) = RT, o bien p = RT/(V − b) − a/V².

**Supuestos.** Fluido homogéneo; atracción de corto alcance tratada como promedio; *a* y *b* constantes (aproximación que el autor nunca consideró exacta).

**Comprobación de unidades.** *a/V²* debe ser una presión, así que *a* se mide en Pa·m⁶/mol²; *b* en m³/mol.

**Ejemplo.** Para CO₂ a 350 K y 0,2 L/mol: RT/(V − b) = 185,0 bar; a/V² = 90 bar; p = 95,0 bar. El gas ideal daría 145,5 bar. La repulsión por volumen sube la presión y la atracción la baja más.

**Pregunta:** ¿cuál de las dos correcciones domina a volumen grande y cuál cuando *V* se acerca a *b*?

**Actividad:** repite el ejemplo con *V* = 1 L/mol y *V* = 0,06 L/mol, separando cada término. **Evidencia:** tabla con los dos términos y el signo de la desviación respecto del gas ideal. **Fuentes:** conferencia Nobel (1910); Wikipedia, «Van der Waals constants»; cálculo propio con Python.

---

[Volver al índice](README.md) · [Biografía](../../../../biografias/1910s/johannes-diderik-van-der-waals.md)
