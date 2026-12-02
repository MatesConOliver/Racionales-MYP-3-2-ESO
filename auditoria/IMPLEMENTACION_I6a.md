# I6a · Multiplico y comprendo el efecto

## Alcance
Objetivo interno 15, familias multiply, effect y signmul. Hallazgos B6-01 y B6-02 en lo relativo al producto. Se mantienen los 21 objetivos, 67 familias, generador PKM y navegación existente. División, inversos, fracción de cantidades y jerarquía se abordarán en sus paquetes correspondientes.

## Cambios
- Productos de dos o tres factores racionales, enteros, decimales finitos, signos y cero. Respuestas equivalentes admitidas. La explicación decimal muestra el cálculo sin coma y su colocación con el número de cifras correspondiente; los pasos usan valores absolutos y deciden el signo por separado. Simplificación cruzada con pasos explícitos, ecuación equivalente y diagrama accesible cuando hay dos fracciones positivas y cancelaciones. Multiplicar y simplificar al final también es válido.
- Efecto: comparación menor/igual/mayor antes del cálculo, con cantidad inicial positiva y factores 0, entre 0 y 1, 1, mayores que 1 y negativos en ejercicios directos. Doce contextos de medida compatibles con los factores no negativos. No se asignan longitudes negativas. Barras a escala tras responder, no antes del desafío.
- Explorador opcional integrado en Aprende con Nova: longitud 6 cm, cinco factores (0, 1/2, 1, 3/2, 2), predicción y comprobación, escala visual fija y resultado oculto hasta comprobar. Conserva factor, predicción, revelado y borrador al recargar; cinco ejemplos reservados, sin evidencia nueva por repetición. No añade investigación ni logro.
- Signo sin cálculo: dos/tres factores, casos con cero, número par/impar de negativos. Feedback breve.
- Tres destrezas con una evidencia nueva autónoma en cada una; tres preguntas iniciales, luego solo pendientes. No se deshacen objetivos previos. Firmas normalizadas por conmutatividad del producto y formato; se conservan registros y borradores antiguos. Las firmas históricas estructuradas se mapean cuando es posible; las opacas no se reinterpretan. Las preguntas históricas conservan su propia evaluación y explicación.
- Se ajusta una prueba de I2b que suponía que make('multiply') todavía producía preguntas sin pedagogía. Ahora usa el generador histórico explícito para conservar la misma comprobación de compatibilidad; las preguntas modernas se comprueban en I6a.

## Verificación
- 11/11 pruebas I6a ejecutadas con JS, DOM y almacenamiento simulados, incluidas 2.340 generaciones con oráculo de productos cruzados enteros y 27 ternas de signos. No es enumeración exhaustiva.
- 75/75 regresiones recientes I2b, I5c, I5d, I5e, I5f ejecutadas; I2b pasó después de actualizar su supuesto obsoleto. Funciones pkmCrc8, pkmCrc32 y generateRewardCode comparadas con main sin cambios.
- Script i6a_navegador.py preparado para iPad/PC/móvil, con nueve capturas de iPad, predicción de cinco factores, formato, pistas, guardado de borrador, idioma, exportación/importación y avance. No se ha ejecutado Playwright desde ChatGPT. Pendientes las pruebas completas en Codespaces (240 esperadas) y la revisión de capturas.

## Estado
Rama chatgpt/i6a-multiplicacion. No fusionar hasta comprobar navegador y regresión completa. Mantener el criterio de simplicidad: corregir errores reales y no abrir nuevas iteraciones cosméticas.
