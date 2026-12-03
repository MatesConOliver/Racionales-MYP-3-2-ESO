# F2 · Auditoría pedagógica de Level Up

**Recomiendo conservar la secuencia de aprendizaje y llevar cuatro correcciones acotadas a revisión antes de la entrega.** La más importante afecta a una pregunta de división que rechaza una explicación matemáticamente correcta. Las otras tres afectan al título de una actividad de potencias, al reconocimiento de una investigación ya terminada y al nombre accesible de cinco espacios. Hay nueve hallazgos documentados: uno de severidad alta, seis media y dos baja. [Hallazgos y pasos de reproducción](F2_HALLAZGOS.csv) · [Propuestas priorizadas](F2_PROPUESTAS.md)

## Versión y alcance

| Comprobación | Resultado |
| --- | --- |
| Repositorio y base | `MatesConOliver/Racionales-MYP-3-2-ESO`, `main` remoto y copia de trabajo en `2cd586e4d5c1470574177a97de6990c7a263c9ad` al iniciar la revisión |
| F1b | `12ab29f3af6dc4fe1e31e909aa4c2971953de17f`, ascendencia verificada con Git |
| Archivo | `racionalesMYP3.html` |
| SHA-256 al inicio y al cierre | `3d74db42e9f9a0d1edf5198f3820492c5a929a125bfbbd3f5016e395d5d47580` |
| Rama de entrega | `auditoria/f2-simplicidad` |
| Entorno principal | Chromium 156.0.8078.79, 820 × 1180 píxeles CSS, perfil de iPad vertical con entrada táctil. Contraste de escritorio a 1366 × 768 |
| Cobertura de interfaz | 6/6 espacios, 21/21 objetivos con actividad abierta, 9/9 investigaciones hasta su cierre, 18/18 preguntas de una ronda global |
| Lenguas y contextos | Español de España como lengua principal. Muestra inglesa de navegación, práctica con pista, feedback y global completo. Modo directo, favoritos y mixto |

La matriz separa cada objetivo, cada investigación y los recorridos transversales. En cada objetivo se leyó una actividad concreta. Las respuestas comprobadas, el perfil y las variantes pendientes constan en su fila. Una investigación o un ejercicio global puede aportar evidencia sobre un objetivo ya contado. Las cifras de cobertura no implican haber conseguido los 21 objetivos en una sola partida ni haber agotado las 67 familias. [Matriz de cobertura](F2_COBERTURA.csv)

## Cómo se obtuvo la evidencia

Los cuatro perfiles son perspectivas analíticas. Se utilizaron contextos de navegador independientes, inicialmente vacíos, y después las partidas que resultaron de sus acciones. Mediante Playwright se abrieron pantallas, se leyeron preguntas, ejemplos y representaciones, se eligieron controles y se enviaron respuestas calculadas a partir del enunciado. Se consultó el árbol de accesibilidad de Chromium para leer nombres y descripciones y se conservaron capturas para los casos donde la posición o la coexistencia de elementos importa. La prioridad fue comprobar qué pasa después de la decisión del alumno.

Los recorridos iniciales precedieron a la lectura de las decisiones docentes y del código. No se consultaron soluciones internas para resolver los ejercicios ni se editaron el DOM o las partidas. Hubo un único tipo de condición sintética: en el perfil D se adelantó 48 horas el reloj del navegador **después** de conseguir el objetivo. La oferta, las tres respuestas y el cierre del repaso espaciado se recorrieron en pantalla. El procedimiento verifica la experiencia de volver otro día; el recuerdo humano requiere observación diferida real.

Se repitieron casos acotados con contextos limpios para aislar el progreso de Equivalencias y contrastar la autorrevisión y la orientación por regiones. El guion reproduce esas tres observaciones y muestra los valores que ofrece el navegador. El alcance es pedagógico; la compatibilidad técnica de F1c, WebKit y las suites históricas de regresión quedan fuera de esta revisión. [Guion ejecutado](../scripts/f2_recorridos.py)

## Qué ocurrió en los cuatro recorridos

| Perspectiva | Decisión, respuesta y consecuencia |
| --- | --- |
| **A · Comprensión lectora** | Eligió Videojuegos y Música. En el árbol de Minecraft reconoció que faltaba lana roja en dos ramas y contó 3 × 2 × 2 = 12. La transición del ejemplo de ocho caminos a un árbol diferente exige interpretar las ramas. En el global, en cambio, «¿Qué debes corregir?» admite el diagnóstico preciso que el corrector rechaza. |
| **B · Atención y organización** | Desde una predicción sobre una tira que representaba 5/3 volvió a Inicio. Un único «Continuar» recuperó la fase 2 y los mismos datos. La selección de objetivo en el espacio 2 exige leer hasta cuatro familias y condiciones de acierto dentro de una sola fila. En densidad, incluso con el número escrito, hay que volver a una casilla anterior para habilitar la comprobación. |
| **C · Lagunas matemáticas** | En Equivalencias predijo que al amplificar aumentaría la longitud. Al pulsar ×2 pudo comparar 4/6 con 8/12 en barras de la misma longitud. En densidad, 0,4 recibió «Has elegido un extremo» y fue posible corregir a 0,45. En la pregunta sobre el sentido de una suma, la primera pista le devolvió la decisión que ya tenía delante. |
| **D · Dominio previo** | Entró directamente al desafío de patrones y raíces. Tras tres aciertos, la aplicación identificó dos destrezas concretas pendientes. La segunda ronda preguntó por √(144/25) y √((−2)²). Las respuestas 12/5 y 2 completaron el objetivo. El resumen permitió salir al espacio. |

La separación entre apoyo y dominio se pudo seguir en otra partida limpia del perfil C. En la lección, al escribir 4/12 en el hueco del denominador, recibió «Has escrito correctamente la fracción completa. Escribe solo el número que falta». Corrigió a 12 y pasó al desafío con letra grande activada y un ejemplo anterior distinto. Respondió 9, 1/4 y 6/9 a tres preguntas nuevas. El cierre indicó «3 al primer intento válido sin ayuda» y «¡Objetivo conseguido!». Esta secuencia conserva el valor del ejemplo, de la representación y de la adaptación visual.

## Qué enseñan las investigaciones

| Investigación | Evidencia de comprensión que pide la interfaz |
| --- | --- |
| Patrón de los saludos | De las parejas marcadas y la tabla 3, 6, 10 se pasa a una regla general y a 66 saludos para 12 personas. Se puede contar con las casillas o en el cuaderno. |
| La misma cantidad | Las dos barras hacen visible el invariante al amplificar y simplificar. El último numerador se deduce con datos distintos. La discrepancia aparece **después**, al consultar el progreso. |
| Cambia la unidad | Dos predicciones separan cantidad fija y fracción fija. Las dos aplicaciones finales piden una fracción y una longitud, respectivamente. |
| Reconstruye una unidad | Se obtiene primero una parte, se recompone el todo y se subdivide para otra fracción. La transferencia requirió construir 12 segmentos a partir de una figura de 9, sin copiar la construcción anterior. |
| Una cantidad, tres lenguajes | Se cambia una cuadrícula de 100 partes por otra de cuatro. Después, una cinta de 75 cm representa el 150 % de una referencia de 50 cm. La misma cantidad adquiere otra expresión. |
| ¿Siempre hay otro número? | El primer número elegido determina el intervalo siguiente. Se eligieron 0,45 y 0,42 y después se transfirió a negativos. La dificultad observada fue localizar el requisito de autorrevisión. |
| Deshacer un cambio | La recta y los valores inicial y final permiten invertir cambios negativos, positivos y cero. Nova formula la generalización antes del último caso, que exige aplicarla. |
| ¿Dónde se sitúan los inversos? | Comparar el inverso de −3 con −3 obliga a atender al orden. Se cubren también la fracción positiva, el entero positivo, uno y cero antes de calcular un inverso nuevo. |
| Potencias que crecen o disminuyen | Se alternan predicción y cálculo para 3/4 y 4/3. Tras los casos especiales se elige una regla y se calcula (3/5)³. Suprimir las fases de comprobación quitaría la ocasión de contrastar la predicción. |

## Orientación, lenguaje y contexto

**Las dos observaciones de F1b tienen distinto alcance.** Se reprodujo el par «Reconstruyo la unidad» y «Retoma la investigación: Reconstruye una unidad». En pantalla sitúa el objetivo y la investigación, ofrece un solo botón y devuelve a la fase correcta. No se encontró una decisión adicional que justificara modificar esa tarjeta. En Mi progreso, en cambio, un solo objetivo conseguido dio **1/21 en los dos primeros contadores**. Es una cuenta acumulativa cuya etiqueta puede leerse como “en curso”. Además, al terminar únicamente la investigación de Equivalencias en una partida nueva, la lista decía «Por empezar» y el primer contador seguía en cero. Este segundo caso sí contradice una actividad terminada y justifica corregir el estado visible. [Continuación de Nova](../capturas/F2/inicio-retomar.png) · [Contadores tras un objetivo](../capturas/F2/progreso-un-objetivo.png)

**La temática aporta más cuando da significado a la operación.** Maderas, lanas y patrones hacen distinguibles las decisiones de un árbol. Una altura relativa o una escala multiplicada cinco veces da sentido al signo o a la potencia. En la reconstrucción del triángulo apareció «En el diseño de un diseño de un sensor»; esa duplicación se puede acortar si se toca la plantilla. No se observó que impidiera completar la construcción. En matemáticas directas, el candado y la cuadrícula de calles conservaron la información necesaria para resolver los problemas.

**En inglés se pudo completar una ronda entera.** «I need a hint» abrió una pista pertinente sobre denominadores ya iguales; «Check» ofreció una recta y un desarrollo legible. En el global se alternaron lista de divisores, cuadrícula construida celda a celda, selección de una marca, cálculo y diagnóstico. El resultado fue 17/18 al primer intento, con 2/3 en el espacio 5 y 3/3 en los demás. El único rechazo fue el diagnóstico de inversión del dividendo. Se contrastó el mismo ejercicio en ambas lenguas. El cierre español mostró explícitamente «¡Desafío global superado!». [Diagnóstico rechazado y corrección ofrecida](../capturas/F2/division-respuesta-rechazada.png)

**Repasar ofrece una vía de recuperación.** Después del error de dirección, Nova ofreció «Reforzar». Un ejercicio de Marvel pedía identificar el error y otro de CapCut completar una igualdad. Tras dos aciertos nuevos dejó de aparecer el pendiente. En la partida de D, el repaso posterior preguntó por crecimiento, raíz de un área y signo exterior de una raíz. Después de 3/3, «¡Todavía lo recuerdo!» pasó a 1/21. La posibilidad de seguir, salir o volver al objetivo fue suficiente en estos recorridos.

## Lectura de los resultados

La dificultad más costosa aparece cuando la aplicación comunica dos cosas incompatibles sobre la misma acción: la división se explica bien después de rechazar el diagnóstico, una investigación acaba y sigue «Por empezar», o la región accesible nombra un espacio distinto del que se ha abierto. Cada propuesta identifica la pieza que conviene ajustar y cómo comprobarla. En la lista de objetivos, las pistas y Pokemáticos basta con reservar el detalle para quien lo necesita o usar palabras que el alumno pueda convertir en una acción. [Hallazgos](F2_HALLAZGOS.csv) · [Propuestas](F2_PROPUESTAS.md)

Las decisiones históricas explican por qué conviene conservar la novedad de las preguntas, las rondas cortas, la transferencia, la autorrevisión y la separación de esfuerzo y dominio. El antecedente B1-13 sobre Pokemáticos ya tiene una explicación en Mi progreso; F2-09 afecta al texto de la pantalla interior. B4-10 dio lugar a la secuencia de densidad que sí permitió descubrir y transferir. Los hallazgos F2 proponen conservar esas intenciones. [Decisiones aprobadas](../DECISIONES_APROBADAS.md) · [Auditoría histórica](../HALLAZGOS.md) · [I5b](../IMPLEMENTACION_I5b.md) · [I6b](../IMPLEMENTACION_I6b.md) · [I7a](../IMPLEMENTACION_I7a.md) · [F1a](F1a_IMPLEMENTACION.md) · [F1b](F1b_IMPLEMENTACION.md)

Quedan para observación real el lenguaje que utiliza el alumnado, qué partes de las explicaciones consulta, si descubre la casilla de densidad, qué interpretación da a los contadores y cuánto interfiere el número de toques en una construcción grande. No se midieron comprensión, atención, motivación, rapidez ni retención. La modificación de la aplicación queda pendiente de la revisión del profesor y ChatGPT.
