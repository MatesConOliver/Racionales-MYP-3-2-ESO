# I6b · Encuentro inversos y divido

## Alcance
Objetivo interno 16; cinco familias existentes: inverse, divzero, divide, divcontext, diverror. Hallazgos B6 relativos a división, inverso y exploración. Sin objetivos, familias, investigaciones ni recompensas nuevos. I6c y posteriores quedan fuera de alcance.

## Implementación
- Inversos de racionales no nulos, incluidos enteros, negativos, fracciones y decimales exactos. Contraste explícito con opuesto. Se comprueba el producto 1.
- Casos 0/a (a no nulo), a/0 (a no nulo), 0/0 y el inverso de 0, con explicación por multiplicación inversa. No se genera división entre cero como cálculo válido.
- División de racionales con orden de operandos conservado, inversión del divisor y simplificación cruzada. Cuando los datos son decimales, multiplicar dividendo y divisor por una misma potencia de diez; si el cociente no tiene decimal exacto, se acepta una fracción. No se impone método de cálculo.
- Contextos de medida, cociente exacto no entero, porciones completas y reparto en partes iguales. Doce mundos a partir de medidas coherentes y modo directo con un contexto neutro en problemas de división. Representaciones de porciones y partes iguales después de comprobar; unidades correctas opcionales en la respuesta de reparto, unidades incompatibles como incidencia de formato.
- Diagnóstico de invertir dividendo o ambos términos, confundir opuesto e inverso, signos y efecto de dividir entre un positivo menor que 1.
- Investigación existente del objetivo 16: cinco predicciones (positivo menor que 1, entero positivo mayor que 1, negativo, ±1, cero) y transferencia numérica nueva. Una recta muestra el número original antes de comprobar; después muestra el inverso y la identidad de producto cuando existe. No concede evidencias de dominio. El ejemplo final evita los números y recíprocos mostrados durante las predicciones. Se conservan las sesiones históricas de tres preguntas y su progreso.
- Cinco destrezas, una evidencia autónoma por familia, rondas iniciales de 3 y 2 y posteriormente solo pendientes; práctica general prioriza las menos trabajadas. Progreso histórico conservado. Las firmas de datos estructurados anteriores se mapean cuando es posible; las opacas no se reinterpretan. Los inversos mostrados no se cuentan después como nuevos para el mismo número.
- Correcciones realizadas durante pruebas: validación de la sesión de exploración de seis preguntas, transición al objetivo siguiente, procedimiento decimal separado, unidades y ocultación del inverso antes de comprobar.

## Verificación realizada
- 11/11 pruebas lógicas I6b, con 2.600 generaciones distribuidas entre 5 familias y 13 configuraciones de mundo (incluido directo), oráculo por productos cruzados enteros, casos del cero, equivalencias, unidades, investigación, historial, progreso y borradores. DOM y almacenamiento simulados; no es una enumeración exhaustiva.
- 86/86 regresiones seleccionadas (I2b, I5c, I5d, I5e, I5f, I6a). Las funciones pkmCrc8, pkmCrc32 y generateRewardCode se compararon con main y permanecen idénticas.
- Preparado auditoria/scripts/i6b_navegador.py para iPad/PC/móvil, con diez capturas iPad. Pendiente ejecución Playwright y batería completa en Codespaces. Se esperan 251 pruebas lógicas si se conserva la batería anterior de 240 y se añaden las 11 nuevas.

## Estado
Rama chatgpt/i6b-division. No fusionar hasta revisión de resultados y capturas. No abrir una ronda cosmética sin motivo pedagógico o técnico relevante.

## Revisión visual localizada aprobada
La ejecución independiente anterior confirmó 251/251 pruebas lógicas y 3/3 recorridos de I6b e I6a. Las diez capturas fueron revisadas. Único ajuste aprobado: contextos de medida más naturales, porciones completas numeradas cuando hay espacio y sobrante diferenciado mediante color y borde discontinuo; leyenda con medida total, unidad del sobrante y fracción de una porción. No cambia la lógica de dominio, firmas, unidades originales ni navegación. Los enunciados ya guardados se conservan. Se comprobaron 12/12 pruebas I6b en entorno simulado, incluida la nueva comprobación de proporcionalidad y textos en 13 configuraciones y dos idiomas. Pendiente repetir la suite I6b en Codespaces tras el ajuste (solo hacen falta las dos capturas de medida y tramos completos). No se ha abierto un bloque I6b-R.
