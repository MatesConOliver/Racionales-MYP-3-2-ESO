# I5f · Estrategias de cálculo y problemas de cambios

## Alcance
Objetivos internos 13 y 14. Se conservan las seis familias brackets, strategy, erroradd, balance, missing, estimate, los 21 objetivos y 67 familias de la aplicación. Hallazgos principales B5-07 y B5-10. No nuevas investigaciones, herramientas, menús ni recompensas. I6 no se modifica.

## Cambios
- Seis estructuras de paréntesis con signos, incluidas dos anidadas sencillas; enteros, fracciones y decimales. Solución breve con expansión y resultado.
- Estrategias: parejas de opuestos y parejas que suman enteros, en las tres posiciones. Modalidades de elección y cálculo; cualquier resultado numérico equivalente es válido. En elección se genera una única pareja que suma un entero.
- Cuatro errores: sumar denominadores, no amplificar numeradores, sumar un negativo como positivo, restar un negativo como positivo. Alterna identificar el error y corregir el resultado; conserva la escritura incorrecta cuando es necesaria para diagnosticar.
- Cambios: inicio, cambio o final desconocidos; positivos, negativos y cero. Esquema inicio/cambio/final en segunda pista y solución, no en desafío antes de responder. Contextos de las doce preferencias, unidades coherentes y modo directo. Unidad correcta opcional; incorrecta como formato. Los cálculos simbólicos no fuerzan narración.
- Estimación: comparar sumas y restas con 0, 1/2 y 1, con opciones menor/igual/mayor. Explicación por referencia a mitades, comparación de operandos o complemento; comprobación exacta posterior. No obliga a un procedimiento concreto ni pretende verificar automáticamente el razonamiento mental.
- Una pregunta a la vez; una explicación breve, sin nuevos controles. La reflexión opcional existente se conserva plegada en I5f, no es requisito de dominio. Microlecciones con ejemplos independientes. Desafío inicial de tres preguntas por objetivo, después solo las destrezas pendientes. Se conservan registros, borradores y objetivos ya conseguidos; no se cambia la regla histórica de dominio ni el generador PKM. La firma de estrategia ignora orden y modalidad; detección/corrección comparten firma por error; se ignora formato numérico y tema. Se reconocen firmas históricas estructuradas, no se inventan equivalencias para firmas opacas.

## Validación
- 13/13 pruebas nuevas ejecutadas en JavaScript con DOM/almacenamiento simulados: 2.730 generaciones con 13 preferencias, 1.200 comprobaciones adicionales por oráculo de productos cruzados enteros; variantes, novedad, ayudas, formato, migración, dominio y microlecciones. Son muestras generadas, no enumeración exhaustiva del banco.
- Regresiones directas I2b 9/9, I5c 19/19, I5d 17/17, I5e 17/17 antes de los retoques finales de explicación/reflexión de I5f. Pendiente batería completa independiente (229 pruebas esperadas) y navegador.
- Script i5f_navegador.py preparado para iPad/PC/móvil, nueve capturas de iPad, idioma/borrador, exportación/importación y ambos objetivos. No ejecutado todavía en navegador real por ChatGPT. Revisar naturalidad de los textos y presentación; iPad emulado no equivale a dispositivo físico.

## Estado
Rama chatgpt/i5f-estrategias-cambios. Pendiente validación independiente en Codespaces; no fusionar todavía. Mantener el criterio de simplicidad: corregir bloqueantes, no abrir otra revisión por detalles cosméticos.
