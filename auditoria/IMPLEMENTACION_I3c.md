# Implementación I3c · Divisores y figuras

Fecha: 1 de diciembre de 2026.
Base: fusión I3b, 5f33d3477a64de8647d792b33c8a39127bb6c84f.
Revisión probada por el profesor: e58fb56d38219828aa6c4b7037fed915c9b38b1a.
Blob HTML: b4a774d0cbf99adc23e5a8a35a782edc54c7f7a9.

## Alcance
- Divisores: 36 números hasta 180, con cuadrados perfectos y hasta tres factores primos distintos. Parejas sistemáticas, factorización prima, tabla de combinaciones de potencias, comprobador de parejas en aprendizaje/práctica, lista de divisores con separadores y feedback diferenciado para omisiones, repetidos y números que no dividen exactamente. No se exige ordenar la lista.
- Rectángulos: 36 orientaciones de cuadrículas de 2 a 7 columnas y filas (21 dimensiones distintas salvo rotación). Procedimiento coherente en ejemplos, pistas y soluciones: contar por tamaño y posición, incluyendo cuadrados. Explorador guiado con selectores accesibles y persistencia de tamaño/posición. Tabla resuelta después de comprobar; en desafío, cuadrícula sin solución ni controles de exploración.
- Las orientaciones intercambiadas no generan doble crédito. Firmas históricas y créditos previos conservados.
- 936 combinaciones de datos y temática verificadas, no revisión manual de cada traducción.
- Ajustes de lectura: enunciados divididos, lista de divisores en campo multilínea y errores separados visualmente.
- Se corrigió una regresión intermitente anterior de I2b: las microlecciones de amplificación seleccionan datos distintos de las actividades reservadas cuando quedan variantes disponibles, evitando colisiones entre ambas incógnitas. Se conservan las preguntas pendientes. Se amplió la prueba a las 90 variantes de práctica.
- Se corrigieron los selectores de rectángulos: valores visibles desde 1, coordenadas internas desde 0, controles estables y ajuste al cambiar dimensiones.

## Evidencias
- Revisión final e58fb56: 56/56 pruebas de lógica, cero fallos, ejecutadas por el profesor en Codespaces. Incluye nueve pruebas I3c y una nueva regresión I2b.
- Revisión final: 3/3 recorridos Chromium I3c, iPad emulado, móvil y escritorio. Comprueban posiciones, foco, persistencia, factorización, feedback, novedad y desafío.
- Los otros 27 recorridos Chromium habían pasado sobre la primera revisión de I3c, antes de los ajustes finales. No se han vuelto a ejecutar todos sobre e58fb56; se requiere esa regresión en el siguiente paquete antes de cerrar Conteo.
- Revisión visual docente aportada al chat: tres capturas de divisores en primera versión y tres capturas finales (feedback de divisores, explorador de rectángulos y solución). La cuadrícula 3×4 y su tabla muestran correctamente 60 rectángulos, incluidos 20 cuadrados. La selección 2×2 en columna 2, fila 3 coincide con el dibujo.
- Las pruebas de lógica originales no se han debilitado. Los selectores se comprueban con valores inequívocos, posición real, límites y restauración.

## Trazabilidad y límites
Avance de I3 / B2 en las familias factors y rect; quedan caminos y patrones para I3d. No se declaran resueltos todos los hallazgos transversales. Los selectores guían la exploración, no calculan automáticamente la cantidad de posiciones. Se acepta respuesta numérica/lista válida y explicación abierta opcional con autorrevisión, sin calificación automática de la explicación. Pendientes Safari/WebKit, iPad físico, lectores de pantalla reales y regresión completa en navegador de la última revisión. No se alteran umbrales de dominio ni generador PKM. No desplegar ni fusionar en main.

## Siguiente
I3d: caminos por llegadas y descubrimiento de patrones de saludos antes de formular la regla. Cerrar la trazabilidad del menú de diez ejercicios y repetir todos los recorridos de navegador.
