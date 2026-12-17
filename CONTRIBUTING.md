# Cómo contribuir

Las contribuciones no consisten en añadir 20 titulares vacíos: cada unidad debe permitir aprender con pasos, ejemplos y comprobación. Se aceptan expedientes graduales etiquetados como borrador.

## Flujo editorial
1. Propón una ficha `categoria-año` y verifica que exista en la fuente oficial.
2. Identifica laureados y colaboradores; no mezcles la persona con el premio.
3. Informa la **fuente primaria**, su URL/DOI/ISBN y si el material está accesible.
4. Completa la plantilla de 20 unidades adaptándola a la disciplina (no fuerces ecuaciones en Paz o Literatura).
5. Aporta progresión por seis niveles y evidencias de aprendizaje, con soluciones diferenciadas.
6. Documenta recepción contemporánea, controversias y revisión historiográfica sin presentarlas como consenso cuando no lo hay.
7. Etiqueta `borrador` → `en_revision` → `revisado` con autor, fecha, fuentes y evidencia de revisión.
8. Comprueba que los materiales externos se enlazan, no se copian sin autorización.

## Lista de verificación de una PR
- [ ] Año, categoría y laureados verificados contra NobelPrize.org.
- [ ] Fuentes primarias y secundarias diferenciadas.
- [ ] Aprendizaje accesible para principiantes y suficiente para expertos.
- [ ] Evidencias reproducibles o limitaciones documentadas.
- [ ] Correcciones históricas y éticas expresadas con fuentes.
- [ ] Ejercicios y rúbricas, sin respuestas inadvertidas enunciadas como preguntas.
- [ ] Sin atribución falsa ni citas generadas por IA.
- [ ] `PYTHONPATH=src python -m unittest discover -s tests -v` y `python scripts/nobel.py check` pasan.
- [ ] No se sobrescribió contenido escrito a mano (los generadores respetan lo que no tiene marca `generado:`).

### Protocolo de IA
La IA puede ayudar a buscar preguntas, explicar y revisar consistencia. Un revisor humano debe comprobar cada referencia. Nunca usar una cita textual inventada ni proporcionar evidencia sintética como si fuera histórica.
