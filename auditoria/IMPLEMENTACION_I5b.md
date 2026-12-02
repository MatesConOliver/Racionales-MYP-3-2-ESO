# I5b — Orden y densidad

## Base y alcance

Se parte de implementacion-level-up tras el merge de I5a: contiene 003d599 sin diferencias de contenido. Se mantienen los tres tipos compare, order y between y el objetivo 9. No se añaden objetivos, ni se implementan I5c–I5f. Se contrastaron el HTML, HALLAZGOS.md (B4-06–B4-12 y observaciones docentes) y PLAN_IMPLEMENTACION.md. No se ha repetido una lectura completa de los materiales curriculares originales; se sigue el alcance aprobado.

## Implementación y cobertura

- B4-06: banco de intervalos positivos, negativos, con cero interior, extremos de denominadores diferentes, cercanos y alejados, fracciones y decimales. Se enseñan subdivisión, equivalencias y media; los ejemplos de subdivisión y equivalencias pueden ser distintos de la media. Acepta cualquier racional estrictamente intermedio, sin exigir formato ni método.
- B4-07: comparación de negativos, signos, cero, referencia a 1, mismo numerador/denominador, equivalencias fracción–fracción y fracción–decimal. Igualdad real; tres relaciones equilibradas en generación; modalidades comparación, diagnóstico y argumento.
- B4-08: ordenaciones estrictas de 3–5 números distintos (positivos, negativos, cero y mixtos), ascendentes y descendentes. Construcción con tarjetas seleccionables, quitar y borrar. No se obliga a arrastrar; teclado mediante botones nativos. Los borradores antiguos de elección múltiple se conservan.
- B4-09: diagnóstico prudente y específico, con distinción entre extremos, inferior y superior. La ordenación señala un par adyacente incorrecto sin atribuir el razonamiento al alumno.
- B4-10: nueva investigación de cinco fases, cuatro casos, predicción conservada, ampliación de un intervalo que incluye el número real del alumno, subdivisión 2/10, otra respuesta, justificación mediante la media, reflexión opcional y autorrevisión, transferencia. La actividad antigua de tres preguntas a medias puede finalizarse sin sustituir sus datos. La nueva investigación tiene estado propio, se guarda independientemente y puede retomarse desde el objetivo o desde Nova. El reconocimiento de exploración no concede evidencia de dominio.
- B4-11: tres microlecciones con ejemplo independiente, banco inicial sencillo, explicaciones específicas y rectas tras la respuesta o con la segunda pista; ejemplos complementarios de estrategias. Las preguntas del desafío no muestran la recta resuelta. Eje reutilizado de I5a; agrupación visual de valores iguales y representación exacta de posiciones relativas.
- B4-12: mensaje de límites del parser (fracciones con términos de hasta 10 000 000, decimales de hasta 7 cifras); la solución de densidad conserva y representa la respuesta del alumno, aunque los ejemplos de otros métodos sean distintos.
- Se corrige singular/plural de «intervalo» en I5a.
- Contextos ES/EN en los doce mundos y modo directo: posiciones, alturas, temperatura, instantes, etc. Comparten lógica e identidad matemática. Situaciones simuladas y no datos reales.

## Banco y dominio

| Familia | Filas de variantes | Firmas distintas |
| --- | ---: | ---: |
| compare | 9153 | 605 |
| order | 540 | 135 |
| between | 1071 | 360 |
| Total | 10764 | 1100 |

Las cifras de filas incluyen representaciones y modalidades. No equivalen a 10764 evidencias diferentes. Las firmas normalizan el par de comparación, el conjunto ordenado de valores y los extremos del intervalo; ni el idioma, ni un cambio de temática, ni permutar tarjetas o invertir el sentido de ordenación otorgan novedad adicional. Las firmas históricas math2 verificables se normalizan como alias para reservar preguntas. Se reservan ejemplos fijos de las microlecciones y los intervalos de la investigación. Se conserva el progreso anterior (incluidos aciertos históricos por familia) y los borradores sin convertirlos en créditos adicionales. Las firmas históricas opacas no se reinterpretan por texto. El desafío solicita solo las destrezas pendientes (tres inicialmente); comparación directa, ordenación construida y número intermedio, al primer intento y sin ayuda específica. No se otorga dominio desde modalidades de argumento/diagnóstico, microlecciones o investigación. Se conservan las reglas de repaso y recompensas.

## Exactitud y decisiones técnicas

La validación de densidad usa productos cruzados con BigInt, también para preguntas históricas. No se cambia el parser. El banco usa racionales reducidos y representaciones de fracciones amplificadas o decimales exactos. El tipo orderbuild guarda una secuencia parcial de índices, no texto libre ni una opción completa predeterminada. Se validan los índices, las respuestas terminadas y la estructura de datos. Para la investigación se amplía automáticamente el hijo de mayor longitud (en caso de empate, el izquierdo), evitando un intervalo extremadamente pequeño si el alumno elige un punto cercano a un extremo. El SVG mantiene proporción local, no redondea extremos para calcular coordenadas, y distingue el tramo resaltado. No se introducen agrupaciones con igualdad en las ordenaciones estrictas: la equivalencia se trabaja en comparación. La autorrevisión no simula evaluar texto abierto.

## Pruebas ejecutadas

- Sintaxis JavaScript válida.
- 128 cuerpos de pruebas anteriores I2a–I5a y 15 casos nuevos I5b ejecutados en V8 mediante sustitutos de node:test/assert/fs y DOM simulado: 143 correctos, cero fallos. Las 15 nuevas se repitieron tras el último ajuste del mensaje de entrada y presentación de la respuesta.
- I5b: recorrido exhaustivo de 10764 filas, oráculo independiente por productos cruzados en límites seguros, 780 muestras temáticas reales, pruebas de equivalencia, exactitud cercana a los extremos, selección y reintentos, novedad/alias, ayudas, dominio, cuatro investigaciones, migración, persistencia y datos incoherentes.
- b4_o2_validador.js intacto, ejecutado con 6286313 comparaciones y 0 discrepancias (prueba histórica de flotante frente a exacto; las nuevas pruebas llaman al validador real de la app).
- Generador PKM idéntico literalmente al de 003d599. No se alteran source, Activity ID, umbrales ni sistema de recompensas.
- Pendientes de ejecución independiente: Node completo (159 casos esperados, incluidos 16 de I1), Playwright I5b, regresión visual I5a y revisión de capturas. No se afirma prueba física en iPad/Safari ni prueba con lector de pantalla.

## Validación independiente

Desde la raíz, tras hacer checkout de chatgpt/i5b-orden-densidad:

    node --test auditoria/scripts/i*_logica.js
    node auditoria/scripts/b4_o2_validador.js
    .venv/bin/python auditoria/scripts/i5b_navegador.py
    .venv/bin/python auditoria/scripts/i5a_navegador.py

Se generan 17 capturas previstas en auditoria/capturas/i5b. iPad y ordenador son bloqueantes; móvil se ejecuta al final y se registra separadamente. No se han generado capturas ficticias. Mantener PR en borrador hasta revisión y aprobación; no fusionar en main ni iniciar I5c.


## Validación independiente inicial y revisión de capturas

El profesor aportó el 2/12/2026 la ejecución de Codespaces y las 17 capturas previstas. Resultado de la versión inicial: Node 159/159, prueba histórica 6.286.269 comparaciones y cero discrepancias; Playwright I5a e I5b PASS en iPad, PC y móvil. El comando inicial copilotgit no se encontró, pero no impidió el cambio de rama ni las pruebas posteriores.

Ajustes derivados de la inspección de capturas, sin modificar las reglas de dominio ni las firmas históricas:
- Se excluyen del banco las comparaciones de igualdad que muestran exactamente la misma escritura (p. ej. -1 y -1). Se conservan las preguntas antiguas válidas. Banco actualizado: compare 9.111 filas/605 firmas; order 540/135; between 1.071/360; total 10.722 filas/1.100 firmas.
- La igualdad muestra las operaciones de simplificación o división; las conversiones de ordenación asocian cada número original con su equivalente. En ejemplos de ordenación se ven los valores antes del gráfico; las rectas muestran los valores directamente cuando caben, y mantienen leyenda de letras cuando podrían solaparse.
- Los huecos de ordenación dejan de mostrar números que podrían confundirse con respuestas, se separa el botón borrar y se conserva el contraste de la respuesta final.
- El zoom explica cómo desbloquear Continuar y distingue las marcas añadidas de la cantidad de racionales. Se escribe el intervalo como «De ... a ...».
- En densidad, la respuesta propia aparece antes de las otras estrategias. El mensaje de repaso de I5b evita el tecnicismo «evidencia».
- Se añaden cuatro casos de lógica y comprobaciones de navegador. En V8 con DOM simulado: 128 regresiones I2–I5a y 19 I5b, 147/147. La nueva ejecución independiente debe alcanzar 163 casos de Node (incluidos los 16 de I1), y repetir Playwright I5b/I5a. No se afirma que estas nuevas capturas ya se hayan revisado. PR #15 permanece sin fusionar.
