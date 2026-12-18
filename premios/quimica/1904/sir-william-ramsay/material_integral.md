<!-- generado:nobel-recursos -->
# Química 1904 · Ramsay: material integral

> Compilación **automática** de las 20 unidades (mismo texto, en un solo archivo, para leer de corrido o imprimir), con el índice de fuentes por unidad y la lista de puntos que siguen **pendientes de verificación**. No añade contenido nuevo; si una unidad cambia, se regenera con `nobel build-recursos`.

[Volver al índice del expediente](README.md) · [Guía de evaluación](evaluaciones/guia_y_rubrica.md)

---

## Unidad 01 — Introducción: el medio por ciento que reveló una familia

**Pregunta:** ¿cómo puede una diferencia del 0,5 % en la densidad de un gas cambiar la tabla periódica?

**Resultado esperado.** Al terminar el expediente deberás poder explicar cómo se descubrieron el argón, el helio terrestre, el neón, el criptón y el xenón entre 1892 y 1898; por qué la motivación oficial habla de «elementos gaseosos inertes del aire» y de su «lugar en el sistema periódico»; qué aportó Ramsay frente a Rayleigh; y dónde se equivocó o fue discutido.

**El caso en tres frases.** Lord Rayleigh midió con balanzas finísimas que el nitrógeno extraído del aire pesaba cerca de un 0,5 % más que el nitrógeno obtenido de compuestos químicos. Ramsay, químico de UCL, sospechó que el aire contenía un gas desconocido, lo aisló en 1894 y lo llamó argón. Ese hallazgo abrió la búsqueda de otros gases de la misma familia, y Ramsay y Travers añadieron en 1898 neón, criptón y xenón; antes, en 1895, Ramsay había obtenido helio de un mineral.

**Tres fechas distintas.** El trabajo reconocido va de 1892 (la anomalía) a 1898 (los tres gases del aire líquido). El premio es el de **1904**, no compartido, aunque Rayleigh recibió el de Física el mismo año por el argón. La ceremonia fue el **10 de diciembre de 1904** `⚠️ pendiente de verificación` en la fuente oficial, y la conferencia Nobel, el 12 de diciembre.

**Diagnóstico previo.** Antes de seguir, responde sin consultar: ¿qué significa que un gas sea monoatómico? ¿Por qué un gas que no reacciona es difícil de detectar? ¿Qué es una columna de la tabla periódica? Anota tus respuestas; las revisarás en la unidad 20.

**Mapa de preguntas.** Unidades 2 a 5: de dónde viene el problema. Unidades 6 y 7: conceptos y métodos. Unidades 8 a 11: la cronología, la contribución, el documento primario y el taller de cálculo. Unidades 12 a 15: recepción, premio, debates y límites. Unidades 16 a 18: aplicaciones, conexiones y ética. Unidades 19 y 20: práctica y síntesis.

**Cómo se estudia.** Esta es ciencia experimental: en cada unidad se te pide razonar con datos publicados. No se te pide reproducir experimentos; todas las actividades usan cifras tabuladas y cálculos con papel o con un guion de Python. Lo no verificado se marca `⚠️ pendiente de verificación`: eso también es una lección, porque distingue lo que se sabe de lo que se repite.

**Una regla de lectura.** Cuando una fuente dé un dato (una fecha, una cifra), pregúntate si es primaria (el artículo original), oficial (la Fundación Nobel) o secundaria (una enciclopedia o un resumen). En este expediente las páginas oficiales de la Fundación devolvieron error de acceso automático, de modo que las fechas se apoyan en fuentes secundarias y se señalan cuando discrepan.

**Actividad:** escribe en cinco líneas qué esperas aprender y qué crees que hizo Ramsay que Rayleigh no podía hacer. **Evidencia:** las cinco líneas y las tres respuestas del diagnóstico, para compararlas en la unidad 20. **Fuentes:** [N1]; [N2]; [S1]; [B1].

## Unidad 02 — Contexto: Londres, el aire líquido y la química de 1890

**Pregunta:** ¿qué condiciones científicas y materiales hicieron posible buscar un gas nuevo en el aire?

**La química británica de fin de siglo.** En 1887 Ramsay ocupó la cátedra de química del University College de Londres (UCL), institución laica que atraía a estudiantes de la ciudad y que mantenía contactos intensos con Alemania. Ramsay se había formado en Glasgow y Tübingen: conocía la tradición alemana de preparar sustancias puras y la británica de medir con instrumentos hechos a medida. Era un buen momento para un químico con manos de mecánico.

**El aire era un asunto «cerrado».** Desde Lavoisier el aire se describía como una mezcla de nitrógeno y oxígeno con trazas de dióxido de carbono y vapor de agua. Henry Cavendish había comentado, a finales del siglo XVIII, que un residuo del aire no reaccionaba; durante cien años la observación quedó sin explotar. En 1882 Newall y Hartley vieron líneas espectrales en el aire que no coincidían con ningún elemento conocido (dato de la Wikipedia en inglés; el detalle de sus trabajos no se verificó). La idea de que el aire estaba completamente analizado era una creencia, no un resultado.

**La carrera del frío.** La licuefacción de gases avanzaba con máquinas regenerativas. James Dewar, en la Royal Institution, licuó hidrógeno en 1898. Con aire líquido en cantidades de litros se podía hacer una destilación fraccionada: calentar despacio y recoger primero lo más volátil. Sin esa técnica, los gases presentes en millonésimas del aire no se habrían podido aislar.

**La física de las densidades.** Rayleigh, en Cambridge y luego en su laboratorio privado, medía densidades de gases con un cuidado que otros no empleaban: llenaba globos de vidrio, los pesaba, repetía con distintas muestras. Su problema no era buscar elementos, sino comprobar la proporción de masas de hidrógeno y oxígeno; el nitrógeno apareció como un subproducto incómodo.

**Cálculo de contexto (verificado con Python).** El aire contiene hoy cerca de 0,934 % de argón en volumen. Ese porcentaje implica que hay unos 107 L de aire por cada litro de argón, y unos 16,6 g de argón por metro cúbico de aire en condiciones de gas ideal a 0 °C y 1 atm. Con los otros gases la escasez es mayor: con 1,14 ppm de criptón (valor de manual `⚠️ pendiente de verificación`) hay unos 877 000 L de aire por litro de criptón. Esto explica por qué hacía falta aire líquido.

**Lo que no se sabía.** No existía la idea de «familia inerte»; no se conocía el número atómico; y la regla de agrupar los elementos por propiedades dependía de las masas atómicas. Un gas sin reactividad no tenía un lugar prediseñado en la tabla.

**Actividad:** explica con tus palabras por qué una anomalía de 0,5 % en una balanza fue más importante que una reacción espectacular. **Evidencia:** un párrafo de seis líneas y el cálculo de litros de aire por litro de argón con tu calculadora. **Fuentes:** [S1]; [S2]; [S4]; [S8]; [B1].

## Unidad 03 — Galardonado: Ramsay y la red humana del argón

**Pregunta:** ¿quién fue Ramsay y con quién trabajó para que el hallazgo fuese posible?

**El hombre.** William Ramsay nació el 2 de octubre de 1852 en Glasgow y murió el 23 de julio de 1916 en High Wycombe, de cáncer nasal. Hijo de un ingeniero y agrimensor, sobrino del geólogo Andrew Ramsay, estudió en la Glasgow Academy, trabajó un periodo en el astillero de Robert Napier y se doctoró en Tübingen con Wilhelm Fittig. En 1876 sintetizó piridina a partir de acetileno y cianuro de hidrógeno. Fue profesor en Bristol desde 1879, rector del colegio desde 1881 y profesor en el UCL desde 1887 hasta 1913. La biografía de este programa desarrolla su vida: [Biografía](../../../../biografias/1900s/sir-william-ramsay.md).

**La red.** Un descubrimiento experimental es un trabajo de equipo:

- **Lord Rayleigh** (1842–1919): físico, medidor de precisión; planteó la anomalía de la densidad y la sostuvo durante años. Premio de Física 1904 ([expediente](../../../fisica/1904/lord-rayleigh/README.md)).
- **Morris Travers** (1872–1961): colaborador en el aire líquido de 1898; apodado «Rare Gas Travers», escribió *A Life of Sir William Ramsay* (1956) y dirigió el Indian Institute of Science desde 1906.
- **Emily Aston**: colaboró con Ramsay de 1893 a 1902 en minerales, pesos atómicos y energías superficiales moleculares.
- **Frederick Soddy**: trabajó con él en 1903 sobre el helio del radio.
- **Lockyer y Crookes**: confirmaron en 1895 que el gas de la cleveíta era helio por su espectro.
- **Cleve y Langlet** (Uppsala): aislaron helio de forma independiente en 1895.

**Condiciones institucionales.** El UCL daba un laboratorio, estudiantes y una red de contactos con la Real Sociedad. Sin embargo, la competencia con Dewar, la Royal Institution y otros laboratorios era real. La cooperación con Rayleigh fue un acuerdo explícito de reparto de métodos: el 19 de abril de 1894, según Wikipedia, después de una conferencia, ambos decidieron investigar el problema.

**Lo que no sabemos.** Conocemos las fechas y las obras, pero no se ha verificado, en las fuentes abiertas consultadas, el contenido de la correspondencia entre Rayleigh y Ramsay ni el detalle del trabajo de cada ayudante. Se marca como `⚠️ pendiente de verificación`.

**Cómo leerlo.** Un perfil biográfico no sustituye al análisis del trabajo: sirve para entender las condiciones (formación orgánica, destreza instrumental, acceso a aire líquido) y los límites (entusiasmo por interpretaciones que no se sostuvieron, como veremos en la unidad 14).

**Actividad:** dibuja un esquema de red con Ramsay al centro y flechas rotuladas hacia cada colaborador, indicando qué aportó cada uno. **Evidencia:** el esquema y dos líneas que expliquen quién aportó la medida y quién el aislamiento. **Fuentes:** [S1]; [S8]; [S3]; [S7]; [B1].

## Unidad 04 — Antes del avance: lo que se creía del aire

**Pregunta:** ¿qué teorías y observaciones explicaban el aire antes de 1892, y qué dejaban sin explicar?

**El modelo vigente.** A finales del siglo XIX el aire se consideraba una mezcla de dos gases principales, nitrógeno (cerca del 78 % en volumen) y oxígeno (cerca del 21 %), más dióxido de carbono y vapor de agua. Los métodos de análisis eran químicos: se absorbía el oxígeno con fósforo o cobre caliente, el dióxido de carbono con álcali, el agua con un desecante, y lo que quedaba se llamaba «nitrógeno». Si tras quitar todo lo reactivo quedaba un resto, se asumía que era nitrógeno.

**Pistas ignoradas.** Hay al menos tres: la observación de Cavendish sobre un pequeño residuo inerte (finales del siglo XVIII, citada por Wikipedia como 1784 o 1785), las líneas espectrales de Newall y Hartley en 1882, y el comportamiento del nitrógeno atmosférico, que en la balanza de Rayleigh pesaba más que el procedente de compuestos. La historia de la ciencia muestra con frecuencia que la información estaba ahí; faltaba la pregunta.

**La física pendiente.** La teoría cinética de los gases ya relacionaba la masa molecular con la densidad a igual presión y temperatura (hipótesis de Avogadro). Con ella, un gas más pesado en una mezcla aumentaría la densidad media. La razón entre los calores específicos γ = Cp/Cv distinguía además gases monoatómicos (5/3 ≈ 1,667) de diatómicos (7/5 = 1,4): cálculo verificado. Era una herramienta disponible, no usada con ese fin hasta 1894.

**La tabla periódica en 1890.** Mendeléyev había ordenado los elementos por masa atómica y predicho elementos faltantes (galio, escandio y germanio ya se habían descubierto). Pero la tabla tenía siete grupos y ninguno de gases sin reactividad; no preveía una columna de elementos que casi no formaban compuestos. Un gas con masa 40 y sin valencias no se ajustaba.

**El obstáculo conceptual.** La palabra «elemento» se asociaba a lo que formaba compuestos: la química definía a un elemento por su comportamiento. Un gas totalmente inerte es, en cierto sentido, invisible para la química: no deja huella. Por eso Mendeléyev dudó, según resúmenes divulgativos, y propuso que el argón podría ser nitrógeno triatómico N₃, una hipótesis que habría sido coherente con la densidad (3 × 14,007 = 42,02, no 39,95; cálculo verificado) pero no con la inercia, y que no explicaba el espectro.

**Actividad:** calcula cuánto debería pesar una molécula N₃ y compárala con la masa del argón; di qué evidencia permite rechazar la hipótesis. **Evidencia:** el cálculo (42,02 frente a 39,95) y una frase sobre el espectro y la inercia. **Fuentes:** [S2]; [S4]; [S8]; [P1]; [B1].

## Unidad 05 — Problema original: ¿por qué pesa más el nitrógeno del aire?

**Pregunta:** ¿cómo se formula con precisión un problema que empieza como un error de balanza?

**La anomalía.** Rayleigh preparó nitrógeno de dos modos: quitando oxígeno, humedad y dióxido de carbono al aire («nitrógeno atmosférico») y descomponiendo compuestos nitrogenados («nitrógeno químico»). El primero era cerca de un 0,5 % más pesado (cifra de la Wikipedia en inglés sobre el argón). Cambió métodos de preparación, globos y balanzas y la diferencia persistió.

**Tres hipótesis.** (1) El nitrógeno químico es más ligero porque contiene un gas ligero, como el hidrógeno, mal eliminado. (2) El nitrógeno atmosférico es más pesado porque contiene un gas pesado y desconocido. (3) Una forma alotrópica del nitrógeno, como N₃, es más densa. Cada hipótesis predice algo distinto: la primera, que el nitrógeno químico cambie al purificarlo; la segunda, que el residuo atmosférico concentrado muestre una densidad muy superior; la tercera, que el gas pueda convertirse en nitrógeno ordinario.

**Cálculo de plausibilidad (verificado con Python).** Si el gas pesado fuera argón (39,948 g/mol) mezclado con nitrógeno (28,013 g/mol), la fracción molar necesaria para un exceso de 0,50 % es f = 0,005 × 28,013 / (39,948 − 28,013) = 1,17 %. En volumen de aire corresponde a 0,93 %, cifra muy próxima a la composición real (0,934 %). Para un exceso de 0,40 % el argón del aire resultaría 0,74 %; para 0,60 %, 1,12 %. La anomalía observada estaba, pues, en el orden de magnitud de un componente menor del aire, y ni el cero ni un 5 % encajaban.

**El problema bien planteado.** No era «¿hay otro gas?», sino «¿qué experimento distingue las tres hipótesis?». Ramsay eligió la segunda y la sometió a una prueba de sustracción: eliminar todo el nitrógeno posible y estudiar el residuo, midiendo su densidad y su espectro. Rayleigh siguió, por su parte, otras vías de consumo del nitrógeno (los detalles de su método `⚠️ pendiente de verificación`).

**Condiciones del momento.** Los volúmenes eran minúsculos: del orden de un centímetro cúbico, sin posibilidad de ensayos masivos. Cada medida de densidad requería un aparato a medida. Por eso el problema no era resoluble por teoría: dependía de la destreza experimental.

**Actividad:** usa la fórmula f = e × M_N₂ / (M_Ar − M_N₂) con e = 0,0030 y e = 0,0070 y comenta si esos excesos seguirían siendo compatibles con la composición del aire. **Evidencia:** los dos resultados (f ≈ 0,70 % y 1,64 %; calcúlalos) con una frase que los compare con 1,18 %. **Fuentes:** [S2]; [S3]; [P1]; [S8]; [B1].

## Unidad 06 — Fundamentos: gas ideal, masa molar, espectros y periodicidad

**Pregunta:** ¿qué cuatro ideas hay que dominar para entender cómo se identificó un gas nuevo?

**1. Densidad y masa molar.** Para gases ideales a igual presión y temperatura, la densidad es proporcional a la masa molar: ρ = PM/RT. Por eso la razón de densidades entre dos gases es la razón de sus masas molares. Con valores modernos: argón/nitrógeno = 39,948/28,013 = 1,426; argón/hidrógeno diatómico = 39,948/2,016 = 19,8 (cálculo verificado con Python).

**2. Gas monoatómico y calores específicos.** Un gas monoatómico solo almacena energía en el movimiento de traslación: Cv = 3R/2 y Cp = 5R/2, de donde γ = Cp/Cv = 5/3 = 1,667. Un gas diatómico a temperatura ambiente tiene γ = 7/5 = 1,40. Medir γ (por ejemplo, con la velocidad del sonido) permite saber cuántos átomos tiene la molécula. El cociente √(γ_mono/γ_di) = 1,09 muestra que la diferencia en la velocidad del sonido es pequeña (≈ 9 %), exigiendo medidas cuidadosas.

**3. Espectros de emisión.** Cada elemento, al excitarse en una descarga eléctrica, emite luz en longitudes de onda propias. Un espectro con líneas que no corresponden a ningún elemento conocido es una huella de algo nuevo. La línea amarilla del helio en 587,49 nm es el ejemplo clásico. El espectro permite identificar, no cuantificar: por sí solo no distingue un elemento nuevo de una impureza de otro, como lo muestra el error del «metargón» (unidad 15).

**4. Periodicidad.** Los elementos con propiedades químicas parecidas aparecen a intervalos regulares al ordenarlos por masa atómica. Una columna agrupa elementos con la misma valencia. Los gases nobles forman una columna en la que la valencia es cero: es el «grupo 0» de la época, hoy grupo 18.

**Supuestos y límites.** El gas ideal es una aproximación: a baja presión y temperatura ambiente funciona razonablemente para argón o nitrógeno, pero falla cerca de la licuefacción. La masa atómica deducida de la densidad supone que el gas es monoatómico; sin esa información, M no se obtiene de ρ solo.

**Comprobación mental.** Si un gas desconocido tiene ρ = 1,43 veces la del nitrógeno y γ ≈ 1,67, es monoatómico y su masa atómica es cercana a 40. Si fuese diatómico, tendría masa molar 40 y sus átomos pesarían 20: la medida de γ resuelve la ambigüedad.

**Errores comunes.** Confundir inerte con inexistente; creer que la densidad identifica por sí sola; olvidar que la masa atómica de un gas monoatómico y su masa molar coinciden, pero no las de un gas diatómico.

**Actividad:** calcula la razón de densidades entre neón (20,180) y nitrógeno, y entre criptón (83,798) y nitrógeno. **Evidencia:** 0,720 y 2,991 con tres cifras (verifícalos). **Fuentes:** [S2]; [S3]; [P1]; [S4]; [B1].

## Unidad 07 — Métodos: sustracción química, densidades, espectros y aire líquido

**Pregunta:** ¿qué métodos usó Ramsay y qué hace creíble cada uno?

**Método 1: sustracción.** Para aislar un gas inerte se eliminan todos los demás. La versión habitual de la historia, que aquí se da como orientación y no se ha contrastado con el artículo original `⚠️ pendiente de verificación`, usa magnesio caliente, que reacciona con el nitrógeno y forma un nitruro, mientras el gas inerte pasa sin cambio. Criterio de verificación: repetir hasta que la densidad del residuo deje de cambiar.

**Método 2: densidad.** Se llena un globo de volumen conocido con el gas a presión y temperatura medidas, y se pesa. La diferencia con un globo vacío da la masa. Precisión necesaria: la anomalía de 0,5 % exige medir mejor que 0,1 %.

**Método 3: espectroscopia.** Una descarga eléctrica en un tubo con el gas a baja presión produce líneas de emisión. El criterio: líneas nuevas y reproducibles, no explicadas por impurezas (nitrógeno, hidrógeno, hidrocarburos, mercurio).

**Método 4: calores específicos.** La razón γ distingue gases monoatómicos de diatómicos (5/3 frente a 7/5). Es una prueba independiente de la masa.

**Método 5: aire líquido y destilación fraccionada (1898).** Al calentar aire líquido, cada componente hierve a su temperatura. Con puntos de ebullición modernos (K): nitrógeno 77,4, argón 87,3, oxígeno 90,2, criptón 119,9, xenón 165,0, neón 27,1, helio 4,2 `⚠️ pendiente de verificación` (valores de manual, no de la fuente histórica). El neón se evapora primero, mucho antes que el nitrógeno; criptón y xenón quedan en el residuo. Para separar el argón del oxígeno hay que lidiar con una diferencia de solo 2,9 K, lo que exige varias destilaciones.

**Por qué es creíble.** Cada gas se caracteriza por al menos tres propiedades independientes (densidad, espectro y comportamiento químico). Una sola podría engañar; las tres juntas, no. El error del metargón (unidad 15) ocurrió cuando una de las propiedades (espectro) dominó sin comprobar la contaminación con CO.

**Seguridad y alcance.** Este expediente no incluye procedimientos operativos: la manipulación de aire líquido, de gases a presión y de descargas eléctricas exige formación y es un riesgo. El estudio se hace con datos publicados.

**Actividad:** ordena por temperatura de ebullición los gases del aire y marca cuál se recogería primero, segundo y último al calentar aire líquido. **Evidencia:** la lista ordenada (helio, neón, nitrógeno, argón, oxígeno, criptón, xenón) con las temperaturas. **Fuentes:** [S5]; [S2]; [P2]; [S4]; [B1].

## Unidad 08 — Cronología: de la anomalía de 1892 al radón de 1910

**Pregunta:** ¿en qué orden ocurrió cada paso y qué dependía de qué?

**Tabla de pasos.**

| Año | Hecho | Fuente |
|---|---|---|
| 1784–85 | Cavendish observa un residuo del aire sin reactividad | [S4] |
| 1868 | Línea solar amarilla; Lockyer propone el helio | [S3] |
| 1882 | Newall y Hartley ven líneas espectrales del aire desconocidas | [S2] |
| 1892 | Rayleigh mide el exceso de densidad del nitrógeno atmosférico | [S2] |
| 1894-04-19 | Rayleigh y Ramsay acuerdan investigarlo | [S1] |
| 1894-08 | Ramsay aísla el nuevo gas; primer anuncio | [S1] |
| 1895-01-31 | Comunicación a la Real Sociedad (otra fuente: 18 de enero) | [S10] |
| 1895-03-26 | Helio terrestre de la cleveíta | [S3] |
| 1898 (mayo-julio) | Criptón, neón, xenón | [S5] |
| 1900 | Dorn: «emanación del radio» | [S6] |
| 1902 | Mendeléyev acepta el grupo 0 | [S4] |
| 1903 | Ramsay y Soddy: helio desde la emanación del radio | [S7] |
| 1904 | Premios Nobel de Física (Rayleigh) y Química (Ramsay) | [N1] |
| 1910 | Ramsay y Whytlaw-Gray aíslan la emanación (niton, radón) | [S6] |

**Dependencias.** El argón no podía descubrirse sin la anomalía de la balanza; el helio terrestre sin el argón (Ramsay buscaba compuestos de argón en minerales); los gases del aire líquido sin la tecnología de licuefacción y sin la expectativa de que existía una familia; la emanación del radio, sin radiactividad y con las técnicas de microanálisis de gases que Ramsay venía desarrollando.

**Avances acumulativos y callejones.** El «metargón» de 1898 fue una dificultad; también lo fue la dificultad de colocar el argón en la tabla, cuya masa (39,95) supera la del potasio (39,10) que lo sigue, una inversión de 0,85 unidades. La cuenta se verifica con Python.

**Discrepancias de fecha.** Un mismo evento suele tener dos fechas según la fuente: la Real Sociedad en enero de 1895 (31 o 18); el xenón (12 de julio de 1898 según una página y septiembre según otra). El método: citar ambas, no elegir sin evidencia.

**Qué falta.** No se ha verificado el artículo original de 1895 con sus fechas de recepción y lectura; hay que mirar los *Philosophical Transactions* `⚠️ pendiente de verificación`.

**Actividad:** construye una línea de tiempo dibujada a mano con los 14 hitos, marcando en colores distintos «observación», «aislamiento» y «interpretación teórica». **Evidencia:** la línea de tiempo con cada hito clasificado. **Fuentes:** [S1]; [S2]; [S3]; [S5]; [S6]; [S7]; [S10]; [B1].

## Unidad 09 — Contribución: aislar, caracterizar y ordenar una familia

**Pregunta:** ¿qué aportó Ramsay que no estaba en las observaciones previas?

**1. Argón (1894–1895).** Pasar de una anomalía de densidad a un gas nuevo exigía aislarlo y caracterizarlo con propiedades independientes: densidad alta, espectro propio, ausencia de reacción química y, según la lectura de los autores, comportamiento monoatómico. La masa atómica, cercana a 40 (hoy 39,948), obligaba a colocar un elemento sin valencia entre el cloro y el potasio. Que el argón pese más que el potasio, 39,948 frente a 39,098, es la primera irregularidad de la tabla ordenada por masa.

**2. Helio terrestre (1895).** Ramsay recogió el gas desprendido por la cleveíta con ácidos y comprobó que su espectro tenía la línea amarilla del Sol (D₃). Es una prueba de identidad: un elemento visto en el Sol en 1868 existe en la Tierra. Cleve y Langlet lo lograron de forma independiente y midieron su masa atómica.

**3. Neón, criptón y xenón (1898).** Con Travers, la destilación fraccionada del aire líquido produjo tres gases más. Las masas atómicas modernas, 20,180; 83,798 y 131,293, completan la serie con helio (4,003), argón (39,948) y el posterior radón (≈ 222). Las diferencias entre vecinos (16,2; 19,8; 43,9; 47,5; verificadas con Python) son comparables a los saltos entre periodos.

**4. El lugar en el sistema.** La contribución conceptual no fue solo descubrir, sino proponer que esos gases forman un grupo, con valencia cero, situado entre los halógenos y los metales alcalinos. Wikipedia indica que Mendeléyev colocó el grupo 0 en 1902; la fuente de Linda Hall dice que Ramsay publicó en 1904 una tabla con una columna adicional para los cinco gases.

**5. Emanaciones radiactivas (1903–1910).** Con Soddy mostró que la emanación del radio produce helio. Con Whytlaw-Gray aisló y midió la densidad de la propia emanación, y la propuso como el sexto gas noble (radón).

**Por qué importa.** Une medida precisa, análisis químico por sustracción, espectroscopia y periodicidad. Y muestra que una anomalía pequeña puede revelar una familia entera de elementos.

**Qué no hizo.** No explicó por qué eran inertes (la explicación electrónica llegó entre 1913 y 1916 con Bohr y Lewis, según Wikipedia), ni predijo con anticipación los gases del aire, ni descubrió por sí solo la emanación (Rutherford, Owens y Dorn la observaron antes).

**Actividad:** calcula las diferencias de masa entre gases nobles sucesivos y explica con una frase qué periodo de la tabla representa cada salto. **Evidencia:** la tabla de diferencias (16,18; 19,77; 43,85; 47,50) y la frase. **Fuentes:** [P1]; [P2]; [S2]; [S3]; [S4]; [S5]; [S10]; [B1].

## Unidad 10 — Evidencia primaria: leer los informes de 1895 y 1898

**Pregunta:** ¿qué debe tener un informe experimental para convencer de que existe un gas nuevo?

**Los documentos.** (1) Lord Rayleigh y William Ramsay, «Argon, a new constituent of the atmosphere», *Philosophical Transactions of the Royal Society* (1895) `⚠️ pendiente de verificación` en volumen y páginas; no se leyó el texto completo. (2) Ramsay y Travers, «On a new constituent of atmospheric air», citado por Wikipedia en el artículo sobre el criptón, relativo a 1898. (3) Cameron y Ramsay, *Journal of the Chemical Society* 91 (1907) 1593, sobre la acción de la emanación del radio en disoluciones de cobre (resumen en la página de la Royal Society of Chemistry). Para las tres, este expediente solo usó resúmenes y páginas de resultados.

**Qué buscar en un informe así.** Una lista de verificación, que puedes aplicar a cualquier artículo:

- Datos de partida y método de preparación, incluida la pureza de los gases.
- Magnitudes medidas con su incertidumbre (densidades, espectros, γ).
- Controles: ¿se probó con otras fuentes de nitrógeno? ¿se descartó la contaminación?
- Alternativas consideradas: N₃, hidrógeno residual, impurezas.
- Reproducibilidad: ¿quién más lo ha repetido? (Cleve y Langlet repitieron el helio en 1895).
- Lenguaje: separación entre lo observado y lo interpretado.

**Lectura crítica del caso del litio.** El informe de 1907 afirmaba haber encontrado litio tras la acción de la emanación sobre sales de cobre, con controles de nitrato de plomo y de agua sin litio. Según un resumen secundario, Curie y Gleditsch repitieron el experimento en platino y no hallaron litio, atribuyéndolo a litio disuelto del vidrio. Lección: un control correcto debe cambiar solo una variable; si la contaminación depende del recipiente, hay que cambiar el recipiente. La refutación no se consultó en su fuente original (`⚠️ pendiente de verificación`).

**Qué no se puede hacer con una fuente resumida.** No se deben citar cifras concretas del artículo si solo conoces el resumen. Por eso las cifras de densidad y de γ del informe de 1895 no se reproducen aquí.

**Cómo verificar a distancia.** Los *Philosophical Transactions* de 1895 están digitalizados por la Royal Society; la tarea de un revisor es contrastar fecha de lectura, valores y firmas.

**Actividad:** elige uno de los tres informes, localízalo en un catálogo (Royal Society, RSC) y rellena la lista de verificación con lo que puedas confirmar y lo que no. **Evidencia:** la lista rellena, con los puntos «no verificado» marcados. **Fuentes:** [P1]; [P2]; [P3]; [S5]; [S11]; [B1].

## Unidad 11 — Ejemplos: taller de cálculos con gases nobles

**Pregunta:** ¿puedes reproducir con aritmética los razonamientos de 1894–1898?

Todas las soluciones se verificaron con Python; las masas molares son valores modernos.

**Problema 1 (anomalía).** El nitrógeno atmosférico contiene argón en fracción molar f = 0,934/(78,084 + 0,934) = 1,18 %. Calcula la masa molar de la mezcla y el exceso respecto al N₂ puro. *Solución:* M = (1 − f)·28,013 + f·39,948 = 28,154 g/mol; exceso = 0,50 %.

**Problema 2 (despeje).** Si el exceso medido fuera 0,50 %, ¿qué fracción de argón se infiere? *Solución:* f = 0,005 × 28,013/11,935 = 1,17 %, que corresponde a 0,93 % del aire.

**Problema 3 (monoatómico o no).** Un gas desconocido tiene una densidad 1,43 veces la del nitrógeno y γ ≈ 1,67. ¿Qué masa atómica tiene? *Solución:* γ = 5/3 indica monoatómico; M = 1,43 × 28,013 = 40,06 ≈ 40.

**Problema 4 (cuánto aire).** ¿Cuántos litros de aire hay por litro de xenón, con 0,087 ppm? *Solución:* 1/8,7 × 10⁻⁸ ≈ 1,15 × 10⁷ L (valor de manual `⚠️ pendiente de verificación`). Por eso Ramsay y Travers necesitaron litros de aire líquido.

**Problema 5 (inversión).** Compara argón y potasio. *Solución:* 39,948 − 39,098 = 0,850: el argón es más pesado que el potasio, aunque va delante.

**Problema 6 (diferencias).** Calcula las diferencias entre masas sucesivas de He, Ne, Ar, Kr, Xe, Rn. *Solución:* 16,18; 19,77; 43,85; 47,50; 90,71.

**Errores comunes.** (a) Mezclar fracción molar con fracción másica: la densidad de una mezcla de gases ideales se promedia con fracciones molares. (b) Tomar la masa del N₂ como 14 (olvidar que es diatómico). (c) Usar masas antiguas con resultados modernos y creer que es un error.

**Representaciones.** Es útil dibujar un eje de masas con los seis gases y marcar con flechas las diferencias; las dos diferencias mayores (43,85 y 90,71) anticipan los periodos largos de la tabla.

**Actividad:** repite el problema 1 con una composición ficticia de 2 % de argón en la fracción de «nitrógeno» y compara el exceso con 0,50 %. **Evidencia:** exceso ≈ 0,85 % (verifícalo) y una frase sobre por qué ese valor contradiría la experiencia de Rayleigh. **Fuentes:** [S2]; [S4]; [P1]; [B1].

## Unidad 12 — Recepción: del escepticismo de Mendeléyev al grupo 0

**Pregunta:** ¿cómo recibió la comunidad científica la idea de una familia de gases inertes?

**Reacciones documentadas.** Según un resumen divulgativo de la historia de los gases nobles, el anuncio del argón provocó reacciones mixtas. Mendeléyev negó al principio que fuese un elemento y sugirió que era nitrógeno triatómico (N₃); cambió de opinión al aparecer los otros gases. James Dewar se opuso al concepto de una clase de gases inertes y sostuvo que el argón era una forma de nitrógeno. Por el contrario, Lockyer y Crookes confirmaron espectroscópicamente el helio en 1895, y Cleve y Langlet, en Uppsala, aportaron aislamiento independiente.

**Pruebas que inclinaron la balanza.** (1) La hipótesis N₃ predecía una masa de 42,0 y un compuesto reconvertible en N₂ (el cálculo de la unidad 4); no se observó. (2) Henri Moissan intentó en 1895 hacer reaccionar el argón con flúor, el elemento más reactivo, sin éxito (Wikipedia). (3) El hallazgo de cuatro gases más con propiedades análogas hacía implausible una explicación particular para el argón.

**Transformación del lenguaje.** Hugo Erdmann empleó el término *Edelgas* («gas noble») a partir de 1900, y la tabla de Mendeléyev de 1902 incluyó el grupo 0, según Wikipedia. La palabra «inerte», de la motivación oficial de 1904, convive con «noble».

**Lo que no se verificó.** No se encontró en las fuentes abiertas consultadas información sobre la recepción industrial o editorial de 1895–1904; queda `⚠️ pendiente de verificación`.

**Resultados de recepción posteriores.** La explicación electrónica llegó entre 1913 y 1916 (Bohr, Lewis), y en 1962 Neil Bartlett obtuvo el hexafluoroplatinato de xenón: la «inercia» era una cuestión de grado, no absoluta.

**Cómo leer una controversia.** Un escepticismo razonable no es una oposición de mala fe: Mendeléyev defendía una teoría con éxitos previos (predicción de elementos), y pedía que lo nuevo encajara en ella. El conflicto se resolvió por acumulación de evidencia, no por autoridad.

**Un contraste.** La recepción del helio fue casi inmediata porque había una línea solar que lo respaldaba; la del argón fue lenta, porque no había expectativa previa. Esto ilustra que la aceptación depende del marco existente.

**Actividad:** redacta un diálogo imaginario de ocho líneas (marcado como ficción) en el que un seguidor de Mendeléyev y un químico británico discuten la hipótesis N₃, usando solo argumentos de las unidades 4 y 12. **Evidencia:** el texto, con una línea al final indicando que es ficticio y los datos reales que usa. **Fuentes:** [S4]; [S2]; [S3]; [S8]; [S12]; [B1].

## Unidad 13 — Reconocimiento: qué premió realmente el jurado en 1904

**Pregunta:** ¿qué reconoció la Fundación Nobel y qué dejó fuera?

**El texto oficial.** La motivación de Química 1904 dice, en inglés: «in recognition of his services in the discovery of the inert gaseous elements in air, and his determination of their place in the periodic system». Dos partes: el descubrimiento de gases inertes **del aire** y su ubicación sistemática. Nótese el límite: el helio terrestre se obtuvo de un mineral, y las emanaciones del radio vienen después; la motivación no los cita.

**Dos premios para un hallazgo.** El premio de Física de 1904 fue para Lord Rayleigh por sus estudios de densidades de gases y por el descubrimiento del argón. Se reconoció, pues, el trabajo en dos categorías: la medida de precisión y el análisis químico. Según un resultado de búsqueda de la Fundación Nobel, Max Planck propuso en Física a Rayleigh y Ramsay conjuntamente, o a Rayleigh solo.

**Nominaciones.** El mismo resumen indica que la nominación química de Ramsay en 1904 procedió de personalidades como Adolf von Baeyer, Emil Fischer y Jacobus van 't Hoff y de miembros del comité. No se pudo consultar el archivo oficial por el bloqueo del servidor; se señala `⚠️ pendiente de verificación`. La biografía de Fischer en este programa muestra el vínculo de los dos Nobel: [Fischer 1902](../../1902/emil-fischer/README.md).

**Fechas.** Trabajo: 1892–1898. Premio: 1904. Ceremonia: 10 de diciembre de 1904, con la conferencia Nobel el 12 de diciembre (la fecha de conferencia se tomó de Wikipedia; `⚠️ pendiente de verificación`).

**Lo que el premio no dice.** No resuelve quién tuvo la idea (la anomalía era de Rayleigh; el aislamiento, de Ramsay), ni juzga los trabajos posteriores sobre transmutación. No hay en las fuentes consultadas información sobre cómo se repartieron el prestigio o el dinero; no se afirma nada al respecto.

**Contexto del año.** El conjunto de premios de 1904 y su lectura comparada están en la síntesis [Año 1904](../../../../programa/anios/1904.md).

**La pregunta de fondo.** ¿Premio por descubrimiento o por interpretación? La motivación incluye ambos: el descubrimiento (aislar) y la determinación del lugar (interpretar). Es una combinación típica del Nobel de Química de principios de siglo.

**Actividad:** compara las dos motivaciones de 1904 (Física y Química) y explica con una tabla de dos columnas qué parte del trabajo premia cada una. **Evidencia:** la tabla de comparación. **Fuentes:** [N1]; [N2]; [S12]; [S3]; [B1].

## Unidad 14 — Debates: Mendeléyev, Dewar, el litio y el oro del mar

**Pregunta:** ¿qué debates rodearon a Ramsay y cómo se pueden evaluar con evidencia?

**Debate 1: ¿el argón es un elemento?** Mendeléyev propuso N₃; Dewar, que era una forma de nitrógeno. Se resolvió con tres pruebas: la masa 39,95 frente a 42,02 de N₃ (cálculo verificado), la ausencia de reacción incluso con flúor (Moissan, 1895) y la aparición de una familia. Se analiza como un caso de escepticismo razonable.

**Debate 2: ¿transmutación del cobre?** En 1907 Cameron y Ramsay informaron de litio tras la acción de la emanación del radio sobre cobre. Según un resumen secundario (Atomistry), Curie y Gleditsch no lo reprodujeron en platino y lo atribuyeron al vidrio. Un tercer intento, de Perman, con sales sólidas de cobre durante cuatro meses, tampoco halló litio. Conclusión provisional: el resultado no se considera aceptado; la lectura primaria de la refutación queda `⚠️ pendiente de verificación`.

**Debate 3: la empresa del oro en el mar.** En 1905 Ramsay respaldó a la Industrial and Engineering Trust, que afirmaba extraer oro del agua de mar; nunca produjo oro. Es un ejemplo de lo que la sociología de la ciencia llama «prestigio prestado»: la autoridad en un campo (gases) se usa para avalar un negocio en otro (extracción). No se conoce con certeza su grado de participación.

**Debate 4: prioridad sobre las emanaciones.** Rutherford y Owens estudiaron en 1899 la emanación del torio; Dorn publicó en 1900 la del radio; Rutherford y Harriet Brooks demostraron en 1901 que eran radiactivas. Ramsay y Whytlaw-Gray aislaron la emanación y midieron su densidad en 1909–1910 y propusieron «niton». En 1923 se adoptó «radón». Aquí «descubrir» significa cosas distintas: observar una propiedad, aislar una sustancia, determinar su lugar. Ver los expedientes de [Rutherford](../../1908/ernest-rutherford/README.md) y [Soddy](../../1921/frederick-soddy/README.md).

**Debate 5: el reparto del reconocimiento entre Rayleigh y Ramsay.** No se encontró documentación verificable y no se afirma nada.

**Método para evaluar un debate.** Separa: (a) qué se observó, (b) cómo se interpretó, (c) quién lo reprodujo, (d) qué se concluyó después. Si falla (c), la interpretación queda en suspenso.

**Pregunta de razonamiento sin respuesta única.** ¿Hasta qué punto un científico debe ser responsable de las empresas que usan su nombre? ¿Cambia tu respuesta si el científico recibe dinero?

**Actividad:** elige uno de los cuatro debates con fuente y escribe una tabla con las columnas observado, interpretado, reproducido, concluido. **Evidencia:** la tabla completa, con las casillas sin fuente marcadas como pendientes. **Fuentes:** [P3]; [S4]; [S6]; [S8]; [S13]; [S1]; [B1].

## Unidad 15 — Límites: errores, correcciones y preguntas abiertas

**Pregunta:** ¿qué estaba equivocado o incompleto en la obra de Ramsay, y qué se corrigió?

**Errores corregidos.** (1) El «metargón» de 1898 resultó ser argón contaminado con monóxido de carbono (Wikipedia, artículo sobre el neón). La espectroscopia detectaba líneas, pero no distinguía impureza de elemento sin controles. (2) La transmutación del cobre en litio (1907) no fue confirmada. (3) La idea de «inerte» absoluto cayó en 1962 con el compuesto de xenón de Bartlett, y hoy se conocen compuestos de criptón, de radón y, desde 2000, de argón.

**Límites conceptuales.** Ramsay explicó dónde ponerlos, no por qué. La razón (capas electrónicas completas, octeto) llegó entre 1913 y 1916. Su tabla ordenada por masa tuvo la inversión argón–potasio (39,948 frente a 39,098); el orden por número atómico, que la resuelve, llegó con la física del átomo (trabajos de Moseley hacia 1913–1914, `⚠️ pendiente de verificación`), cuando Ramsay ya estaba cerca del final de su vida.

**Límites de método.** Los volúmenes eran pequeños; los gases se manejaban con aparatos a medida; las medidas de densidad dependían de la pureza. Sin acceso al texto completo de los informes, aquí no se pueden evaluar los márgenes de error de 1895, algo que un lector crítico debe señalar.

**Qué pregunta sigue abierta.** El radón se identificó como el sexto gas noble, pero su manejo plantea riesgos distintos de los de los otros; la historia de su descubrimiento sigue siendo, en parte, un debate de atribuciones.

**Un cálculo de límites (verificado).** La diferencia de punto de ebullición entre el argón (87,3 K) y el oxígeno (90,2 K) es de 2,9 K, lo que hace que la separación por destilación sea trabajosa y deje trazas cruzadas. Entre neón y nitrógeno hay 50,3 K y el neón se separa con facilidad. Esa diferencia explica por qué las contaminaciones eran más frecuentes entre argón y oxígeno que entre neón y nitrógeno.

**Cómo corregir un error en ciencia.** Con repetición independiente, con controles distintos y con una teoría que dé una razón; el caso del metargón muestra la versión modesta (se repite y desaparece), el del litio, una versión incompleta (se refuta sin una explicación única).

**Lo que no se debe concluir.** Que un error invalide una obra: el argón, el helio, el neón, el criptón y el xenón siguen en pie. Ni que el éxito la proteja de todo error.

**Actividad:** clasifica cada límite de la unidad como error experimental, error de interpretación, límite de la teoría de la época o pregunta abierta. **Evidencia:** una tabla con ocho filas clasificadas, con una frase de justificación en cada una. **Fuentes:** [S5]; [P3]; [S4]; [S13]; [B1].

## Unidad 16 — Aplicaciones: del argón en bombillas al neón en tubos

**Pregunta:** ¿qué usos tienen los gases nobles y cuáles son hechos frente a inferencias?

**Distinción necesaria.** Ramsay y Rayleigh hicieron ciencia básica: identificar y caracterizar. Las aplicaciones vinieron de otros, décadas después. Cuando se dice que «el argón se usa en bombillas», se afirma algo sobre la tecnología, no sobre el descubrimiento de 1894.

**Usos documentados en las fuentes consultadas.** El Science History Institute recuerda que, por su baja reactividad, el helio se emplea en aeronaves más ligeras que el aire y el argón en lámparas incandescentes. La página de Wikipedia sobre el neón describe su resplandor rojo-anaranjado en descarga eléctrica, base de la iluminación de neón. En criogenia, el helio líquido (licuado por primera vez por Kamerlingh Onnes en 1908) enfría imanes superconductores; es una aplicación derivada, no una consecuencia directa de 1895.

**Cálculos de sentido.** El argón es un 0,934 % del aire: cada metro cúbico contiene unos 16,6 g (gas ideal a 0 °C y 1 atm). Ese tonelaje explica por qué se obtiene hoy como subproducto de la destilación del aire líquido, el mismo principio que usó Ramsay en 1898, a escala industrial.

**Inferencias y cuidado.** No se afirma aquí que una industria concreta naciera por una decisión de Ramsay, ni se han verificado las fechas de los primeros usos comerciales; eso queda `⚠️ pendiente de verificación`. Sí se puede afirmar que las propiedades que Ramsay midió (inercia, baja densidad del helio, emisión luminosa del neón) son las que se aprovechan.

**Aplicaciones científicas.** El helio de las desintegraciones permite datar minerales por acumulación de gas, y el radón es un trazador natural; no se desarrollan aquí por no haberse verificado fuentes `⚠️ pendiente de verificación`. Lo que sí está documentado: la partícula alfa es un núcleo de helio (Rutherford y Royds, 1907), y el hallazgo de helio del radio con Soddy fue una pista para la teoría de la transmutación.

**Riesgos.** El helio en grandes cantidades desplaza el oxígeno; el radón es un gas radiactivo cuyos riesgos se tratan en la unidad 18. No hay instrucciones de manipulación en este expediente.

**Ciencia, tecnología e inferencia.** Una forma de ordenar: (1) hecho científico (el argón es monoatómico y no reactivo), (2) propiedad aprovechable (no oxida un filamento caliente), (3) tecnología (la bombilla), (4) inferencia histórica (que el descubrimiento causara la tecnología). Solo (1) y (2) las respalda 1894–1898.

**Actividad:** completa una tabla de cinco usos con cuatro columnas (propiedad, uso, quién lo desarrolló, fuente), dejando «pendiente» donde no puedas verificar. **Evidencia:** la tabla con al menos tres fuentes citadas. **Fuentes:** [S9]; [S5]; [S3]; [S2]; [B1].

## Unidad 17 — Conexiones: Rayleigh, Rutherford, Soddy, Moissan y Bohr

**Pregunta:** ¿con qué se conecta el trabajo de Ramsay antes y después?

**Antes.** (1) Cavendish y su residuo del aire. (2) Janssen y Lockyer: la línea D₃ del helio en el Sol (1868). (3) Newall y Hartley (1882). (4) La tabla de Mendeléyev, que dio el marco de agrupar por valencia y predecir lo que falta.

**En la misma época.** (1) **Lord Rayleigh** (Física 1904): el socio del argón; ver su [expediente](../../../fisica/1904/lord-rayleigh/README.md) y su [biografía](../../../../biografias/1900s/lord-rayleigh.md). (2) **Henri Moissan**, que intentó hacer reaccionar el argón con flúor en 1895; ver su [biografía](../../../../biografias/1900s/henri-moissan.md). (3) **James Dewar**, rival en el frío. (4) **Marie y Pierre Curie**, que observaron en 1899 que el gas del radio seguía radiactivo; ver [Marie Curie](../../../../biografias/1900s/marie-curie.md).

**Después.** (1) **Ernest Rutherford** ([biografía](../../../../biografias/1900s/ernest-rutherford.md), [expediente de Química 1908](../../1908/ernest-rutherford/README.md)): emanación del torio con Owens en 1899, alfa como helio con Royds en 1907. (2) **Frederick Soddy** ([biografía](../../../../biografias/1920s/frederick-soddy.md), [expediente de Química 1921](../../1921/frederick-soddy/README.md)): colaboró con Ramsay en 1903 y obtuvo después su propio Nobel por los isótopos. (3) **Niels Bohr** ([biografía](../../../../biografias/1920s/niels-bohr.md)): explicación electrónica de la tabla. (4) **Neil Bartlett** (1962): primer compuesto de gas noble.

**Cruces entre disciplinas.** El caso mezcla física (medidas de densidad, teoría cinética), química (aislamiento, periodicidad), astronomía (el helio solar) y, desde 1903, física nuclear. Un caso así justifica los premios de Física y de Química de 1904 para el mismo hallazgo.

**Una línea causal con cautela.** Helio observado en el Sol (1868) → helio en un mineral de uranio (1895) → helio como producto de la emanación del radio (1903) → partícula alfa = núcleo de helio (1907). La cadena es histórica, no necesaria: cada paso tuvo sus propios protagonistas, y no se debe atribuir la última conclusión a Ramsay.

**Conexión metodológica.** La destilación fraccionada del aire líquido es el antecedente directo de la separación industrial de gases del aire, mientras que el método de «anomalía → hipótesis → prueba por sustracción» es una herramienta general de la investigación.

**Qué no se conecta.** Que Ramsay haya influido en la teoría atómica de Bohr no se ha documentado en las fuentes consultadas. No se afirma.

**Actividad:** dibuja un mapa de conexiones con Ramsay al centro y tres flechas hacia atrás y tres hacia adelante, cada una con una frase de justificación y una fuente. **Evidencia:** el mapa con las seis flechas justificadas. **Fuentes:** [S3]; [S4]; [S6]; [S7]; [S8]; [B1].

## Unidad 18 — Ética e impacto: prestigio, empresas y emanaciones radiactivas

**Pregunta:** ¿qué responsabilidades y riesgos plantea el caso de Ramsay?

**Beneficios.** Una familia de elementos y una tabla periódica más completa; gases con usos técnicos (unidad 16); una técnica de separación de gases que se volvió industrial; y un ejemplo de colaboración entre disciplinas (física y química) y entre generaciones (Ramsay, Travers, Soddy, Aston).

**Responsabilidad pública del prestigio.** En 1905 Ramsay avaló una empresa que afirmaba extraer oro del mar. Que nunca produjera oro no es el único problema: personas que invirtieron pudieron fiarse del nombre de un premio Nobel. No sabemos, con las fuentes consultadas, el grado de su implicación económica; se marca `⚠️ pendiente de verificación`. El principio ético aplicable: quien presta su nombre a una empresa asume parte de su riesgo ante el público.

**Responsabilidad de la afirmación extraordinaria.** El informe de 1907 sobre la transmutación del cobre pudo inducir a error a quienes veían en la radiactividad un camino hacia el «oro artificial». Una afirmación extraordinaria exige verificación extraordinaria antes de publicarse; en caso contrario, la corrección cuesta más que la prudencia.

**Riesgos de la sustancia estudiada.** El radón es un gas radiactivo. Hoy se sabe que acumularse en espacios cerrados es un riesgo para la salud; no se desarrollan aquí cifras de exposición por no haberse verificado una fuente `⚠️ pendiente de verificación`, ni se describe ninguna manipulación. Un principio: el estudio histórico se hace con datos publicados, no con material.

**Distribución del crédito.** La atribución del argón a «Rayleigh y Ramsay» es razonable; en cambio, los créditos de colaboradores como Travers (que hizo gran parte del trabajo experimental de 1898, según la bibliografía citada) y de Emily Aston están menos presentes en el relato popular. Un criterio para el análisis: preguntar quién hizo qué, y cuántos nombres aparecen.

**Acceso y poder.** La licuefacción de gases requería máquinas costosas; el acceso a ellas estaba en pocos laboratorios, lo que contribuyó a rivalidades como la de Dewar. Las desigualdades de recursos influyeron en qué se pudo descubrir y quién.

**Impacto internacional.** Ramsay aconsejó sobre la creación del Indian Institute of Science, en Bangalore, y recomendó a Travers como director (1906); el conflicto de este con la familia Tata muestra que la cooperación científica puede chocar con intereses locales.

**Lo que no se afirma.** No se ha verificado la actitud política de Ramsay ni los contenidos de sus cartas de 1915 sobre fabricación de bombas, conservadas en el UCL; se indican como pendientes, sin conjeturas.

**Actividad:** escribe un breve «código de conducta» de cinco puntos para una investigadora que recibe una propuesta de aval comercial, con un ejemplo de este caso en cada punto. **Evidencia:** los cinco puntos con su ejemplo. **Fuentes:** [S1]; [S8]; [S13]; [S6]; [B1].

## Unidad 19 — Práctica: proyecto integrador y rúbrica

**Desafío principal.** (a) Calcula el exceso de densidad del «nitrógeno atmosférico» con 0,934 % de argón en volumen. (b) A partir de un exceso observado de 0,50 %, infiere el porcentaje de argón en el aire. (c) Calcula la razón de densidades Ar/H₂ y Ne/N₂. (d) Calcula las diferencias de masa entre gases nobles sucesivos. (e) Compara los puntos de ebullición de argón y oxígeno con los de neón y nitrógeno y di qué par es más difícil de separar. (f) Escribe un informe de máximo 800 palabras que distinga las tres fechas, describa una dificultad y un error de Ramsay, y explique qué se puede y qué no se puede concluir.

**Solución comprobada (Python).** (a) f = 0,934/79,018 = 1,18 %; M = 28,154 g/mol; exceso 0,504 %. (b) f = 1,174 %; en el aire, 0,927 % de argón. (c) Ar/H₂ = 39,948/2,016 = 19,8; Ne/N₂ = 20,180/28,013 = 0,720. (d) 16,18; 19,77; 43,85; 47,50; 90,71. (e) Ar–O₂: 2,9 K; Ne–N₂: 50,3 K; el primero es más difícil. (f) Respuesta libre; ver rúbrica.

**Rutas diferenciadas.** *Ruta básica:* calculadora y papel para (a) a (e). *Ruta intermedia:* un guion de Python con una función `exceso(f)` y una tabla de fracciones del 0 % al 3 %. *Ruta avanzada:* revisa en la Royal Society de Londres el artículo de 1895 y contrasta tus cálculos con las cifras de los autores; si no puedes acceder, indícalo.

**Rúbrica (0–4 por criterio, máximo 20).** (1) Exactitud de los cálculos. (2) Fundamentación: de dónde sale cada fórmula (densidad ∝ masa molar, γ). (3) Interpretación de supuestos y límites (gas ideal, valores modernos frente a datos de 1894). (4) Contexto histórico correcto, con las tres fechas y sin presentismo. (5) Claridad y atribuciones, con fuentes y marcas de lo no verificado. Orientación formativa: ≥ 15 con al menos 3 en exactitud y en límites indica progreso suficiente. No es un título ni una acreditación.

**Preguntas de razonamiento (sin respuesta única).** ¿Por qué un exceso del 0,5 % era creíble como anomalía y uno del 0,05 % no? ¿Qué habría pasado si el argón fuera diatómico? ¿Por qué la inversión argón–potasio no invalidó la tabla?

**Autoevaluación.** Marca lo que podrías explicar sin mirar: la anomalía de Rayleigh, la sustracción de nitrógeno, γ = 5/3, destilación del aire líquido, el error del metargón, el cobre y el litio, y el grupo 0.

**Seguridad.** El proyecto es de cálculo y lectura; no se realiza ningún experimento con gases ni con material radiactivo.

**Actividad:** entrega cálculos, informe y autoevaluación. **Evidencia:** al menos 3/4 en exactitud y en límites, con el trabajo reproducible. **Fuentes:** [S2]; [S4]; [S5]; [P1]; [B1].

## Unidad 20 — Síntesis: de un decimal incómodo a una columna de la tabla

**Integración.** Una anomalía de 0,5 % en la densidad del nitrógeno, sostenida por la desconfianza metódica de Rayleigh, llevó a Ramsay a aislar en 1894 un gas inerte y pesado; con el helio terrestre (1895) y los gases del aire líquido (1898) la familia quedó definida; el sistema periódico ganó una columna. El Nobel de Química de 1904 reconoció ese descubrimiento y su ubicación sistemática. La obra tiene límites: un error (metargón), una afirmación no sostenida (cobre a litio), un aval imprudente (oro del mar) y una explicación del «porqué» que llegó después.

**Respuesta modelo a las preguntas de diagnóstico.** (1) Monoatómico: la molécula consta de un solo átomo; su γ es 5/3. (2) Un gas que no reacciona no deja huella química, por lo que solo lo delatan su masa y su espectro. (3) Una columna agrupa elementos con valencia común; el grupo de los gases nobles tiene valencia cero. Compara con lo que anotaste en la unidad 1.

**Ejercicio de síntesis.** Explica en 300 palabras, para un lector sin formación química, por qué el aire que respiramos contiene un gas que no usamos, cómo se descubrió y qué cambió. Distingue las tres fechas (trabajo, premio, ceremonia).

**Rúbrica corta.** Exactitud, uso de al menos dos fuentes, distinción de hechos y interpretaciones, y mención de un límite.

**Nuevas investigaciones posibles.** (1) Leer en la Royal Society el artículo de 1895 y completar los datos pendientes de las unidades 6, 8 y 10. (2) Consultar el archivo de nominaciones de la Fundación Nobel para 1904. (3) Comparar con la revisión histórica de Travers (1956). (4) Estudiar el caso de la refutación de Curie y Gleditsch sobre el litio en la fuente primaria. (5) Reconstruir cuánto dependió el trabajo de 1898 de la tecnología de licuefacción.

**Bibliografía comentada.** Primaria: [P1] Rayleigh y Ramsay (1895); [P2] Ramsay y Travers (1898); [P3] Cameron y Ramsay (1907). Oficial: [N1], [N2]. Secundaria: [S1] a [S13], resumidas en el índice. Biografía de este programa: [B1].

**Qué quedó sin verificar.** La fecha exacta de la ceremonia en la fuente oficial; la conferencia Nobel (rechazo HTTP 403); los datos numéricos del artículo de 1895; el año del doctorado en Tübingen; la fecha del xenón; el reparto de reconocimiento entre Rayleigh y Ramsay; los detalles de la refutación del litio. Esto no es una falla del expediente, sino parte de la ciencia: lo que no se pudo verificar se declara.

**Para seguir.** El hilo continúa en [Rayleigh](../../../fisica/1904/lord-rayleigh/README.md), [Rutherford](../../1908/ernest-rutherford/README.md) y [Soddy](../../1921/frederick-soddy/README.md).

**Actividad:** entrega la explicación de 300 palabras y compara tus respuestas del diagnóstico inicial con las finales. **Evidencia:** el texto, las respuestas comparadas y una lista de dos dudas que aún tienes. **Fuentes:** [P1]; [P2]; [P3]; [S1]; [S2]; [S4]; [N1]; [B1].

## Bibliografía y claves de cita

Fuentes que cada unidad declara (los detalles y límites están en cada unidad):



## Puntos pendientes de verificación

- **Unidad 01** — La ceremonia fue el **10 de diciembre de 1904** `⚠️ pendiente de verificación` en la fuente oficial, y la conferencia Nobel, el 12 de diciembre.
- **Unidad 01** — Lo no verificado se marca `⚠️ pendiente de verificación`: eso también es una lección, porque distingue lo que se sabe de lo que se repite.
- **Unidad 02** — Con los otros gases la escasez es mayor: con 1,14 ppm de criptón (valor de manual `⚠️ pendiente de verificación`) hay unos 877 000 L de aire por litro de criptón.
- **Unidad 03** — Se marca como `⚠️ pendiente de verificación`.
- **Unidad 05** — Rayleigh siguió, por su parte, otras vías de consumo del nitrógeno (los detalles de su método `⚠️ pendiente de verificación`).
- **Unidad 07** — La versión habitual de la historia, que aquí se da como orientación y no se ha contrastado con el artículo original `⚠️ pendiente de verificación`, usa magnesio caliente, que reacciona con el nitrógeno y forma un nitruro, mientras el gas inerte pasa sin cambio.
- **Unidad 07** — Con puntos de ebullición modernos (K): nitrógeno 77,4, argón 87,3, oxígeno 90,2, criptón 119,9, xenón 165,0, neón 27,1, helio 4,2 `⚠️ pendiente de verificación` (valores de manual, no de la fuente histórica).
- **Unidad 08** — hay que mirar los *Philosophical Transactions* `⚠️ pendiente de verificación`.
- **Unidad 10** — **Los documentos.** (1) Lord Rayleigh y William Ramsay, «Argon, a new constituent of the atmosphere», *Philosophical Transactions of the Royal Society* (1895) `⚠️ pendiente de verificación` en volumen y páginas;
- **Unidad 10** — La refutación no se consultó en su fuente original (`⚠️ pendiente de verificación`).
- **Unidad 11** — **Problema 4 (cuánto aire).** ¿Cuántos litros de aire hay por litro de xenón, con 0,087 ppm? *Solución:* 1/8,7 × 10⁻⁸ ≈ 1,15 × 10⁷ L (valor de manual `⚠️ pendiente de verificación`).
- **Unidad 12** — queda `⚠️ pendiente de verificación`.
- **Unidad 13** — se señala `⚠️ pendiente de verificación`.
- **Unidad 13** — `⚠️ pendiente de verificación`).
- **Unidad 14** — la lectura primaria de la refutación queda `⚠️ pendiente de verificación`.
- **Unidad 15** — el orden por número atómico, que la resuelve, llegó con la física del átomo (trabajos de Moseley hacia 1913–1914, `⚠️ pendiente de verificación`), cuando Ramsay ya estaba cerca del final de su vida.
- **Unidad 16** — eso queda `⚠️ pendiente de verificación`.
- **Unidad 16** — no se desarrollan aquí por no haberse verificado fuentes `⚠️ pendiente de verificación`.
- **Unidad 18** — se marca `⚠️ pendiente de verificación`.
- **Unidad 18** — no se desarrollan aquí cifras de exposición por no haberse verificado una fuente `⚠️ pendiente de verificación`, ni se describe ninguna manipulación.
