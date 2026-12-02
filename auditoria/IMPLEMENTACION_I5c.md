# I5c — Opuesto, valor absoluto y distancia

## Base y alcance

Base: implementacion-level-up tras I5b (HTML validado de 3a781fb, blob 824f824206c8a85d1cbe5b8c1f9e638a231a6eef). Se revisaron HALLAZGOS.md (B4-13–B4-18), PLAN_IMPLEMENTACION.md y el HTML fusionado. Se sigue el alcance curricular aprobado; no se ha repetido la lectura íntegra de MathBits. Se mantienen el objetivo 10 y las tres familias opp, abs, dist; no se añade menú ni se implementan I5d–I5f.

## Cobertura

- B4-13: opuesto directo, simetría mediante marcas, razonamiento inverso, detección de mantener el signo y de invertir términos; valor absoluto directo, visual, dos posiciones simétricas, contraste con opuesto y comparación de orden/magnitud. Positivos, negativos, cero, enteros, fracciones, decimales y equivalentes. Las preguntas de contraste que cuentan para dominio usan valores positivos (evita coincidencia accidental entre opuesto y absoluto).
- B4-14: distancia entre posiciones del mismo signo, distinto signo, coincidentes y con cero; ambos sentidos. Desplazamiento orientado y comparación explícita de distancia y cambio. Para esta última destreza de desafío se pide seleccionar ambas cantidades cuando el desplazamiento es negativo. Se usan pares sobre una graduación común sencilla, sin exigir sumas complicadas de fracciones de denominadores no relacionados antes de I5e.
- B4-15: se reutilizan i5bLine, i5bAxis, i5bPosition e i4bSVG. Recta con cero, marcas, segmentos resaltados, simetría y flecha orientada. Representación presente antes de responder solo en modalidades que requieren interpretar la figura, o como ayuda específica; desafío directo sin figura resuelta.
- B4-16: feedback específico (signo, inversión, valor frente a magnitud, suma/resta indebida de magnitudes, coincidencia, dirección). Unidad visible junto a la entrada numérica contextual: acepta valor solo y valor con unidad correcta, sin exigir conversión. Unidad equivocada o formato no interpretable no consume intento. Error de valor sí.
- B4-17: tres microlecciones con ejemplos independientes, contraste conceptual y apoyos graduados. Exploración integrada en opp/abs: cinco posiciones, predicción del lado respecto al cero, comprobación y síntesis; guarda la selección y la predicción independientemente de los borradores. No se convierte en objetivo ni se concede dominio por explorar. La segunda pista visual no muestra el resultado numérico directamente.
- B4-18: signos tipográficos en enunciados y representaciones nuevas, equivalencias aceptadas por el parser existente.
- ES/EN, doce mundos y modo directo. Los cálculos y las identidades matemáticas son comunes. Los contextos de temperatura preguntan por diferencia o cambio de lectura, no por una distancia física. El contraste simbólico y las marcas de simetría se mantienen directos cuando es mejor.
- Rondas de práctica general de seis preguntas, con rotación de modalidades, en lugar de doce preguntas consecutivas. Casos de cero explícitos en algunas rondas; la práctica por familia y el refuerzo permiten seguir entrenando. No se exige contexto ni se adelantan ecuaciones de valor absoluto.

## Banco

| Familia | Filas de variantes | Firmas distintas |
| --- | ---: | ---: |
| opp | 2300 | 185 |
| abs | 2984 | 977 |
| dist | 25129 | 2352 |
| Total | 30413 | 3514 |

Se han eliminado escrituras decimales que eran idénticas a enteros. Las filas incluyen diferentes modalidades y representaciones, no se multiplican por idioma ni tema. Las firmas normalizan representaciones y orden de extremos cuando corresponde. Distancia y desplazamiento son tareas distintas; invertir extremos de una misma tarea de desplazamiento no da otra evidencia. Las preguntas de diagnóstico, el desplazamiento sin contraste, y las modalidades no destinadas a acreditar una de las seis destrezas no conceden dominio nuevo. Se reservan los valores del explorador/tabla como ejemplos formativos, incluido cero, que se practica pero no acredita evidencia nueva por repetición.

## Dominio y datos guardados

Seis destrezas: opuesto, valor absoluto, contraste, distancia mismo lado, distancia lados distintos, distancia frente a desplazamiento. Dos rondas iniciales de tres, con prioridad de las pendientes. Práctica, ejemplos, ayudas y repetición no conceden dominio autónomo. Se preserva objetivo histórico completo con bandera prospectiva symmetryLegacyMastered; la interfaz distingue el objetivo histórico conservado de las destrezas nuevas que efectivamente tienen crédito verificable. Se reconocen aciertos históricos parciales cuando sus firmas math2 permiten identificar la destreza; las firmas opacas no se reinterpretan. Se mantienen borradores históricos y el formato de respaldo versión 2 con migración de campos nuevos. Se valida la coherencia de las nuevas preguntas, respuestas terminadas, firmas y estado de exploración.

## Validación

- Banco completo comprobado: 30413 filas, oráculo independiente mediante productos cruzados; también opciones correctas de las modalidades de elección. 780 muestras de generación real de las tres familias en trece modos, traducción y representación.
- 147 cuerpos de pruebas de regresión I2a–I5b y 15 pruebas I5c ejecutados en V8 mediante sustitutos de node:test/assert/fs y DOM simulado: 162/162 en la versión anterior al último ajuste de presentación del dominio histórico. Tras ese ajuste se repitieron los 15 casos I5c: 15/15. Sintaxis JavaScript válida. Generador de códigos PKM literalmente idéntico al de la base (1082 caracteres); no se cambian source, Activity ID, umbrales ni identificadores.
- La prueba histórica b4_o2_validador.js no se ha modificado.
- Pendiente: ejecutar Node completo (178 pruebas esperadas, incluidos los 16 casos de I1), Playwright I5c y regresión visual I5a/I5b. Se preparan 22 capturas de iPad; no se afirma haber ejecutado Playwright, Safari físico ni lector de pantalla aquí. El móvil sigue sin ser bloqueante.

## Validación independiente

Desde la raíz, tras hacer checkout de chatgpt/i5c-opuesto-distancia:

    node --test auditoria/scripts/i*_logica.js
    .venv/bin/python auditoria/scripts/i5c_navegador.py
    .venv/bin/python auditoria/scripts/i5b_navegador.py
    .venv/bin/python auditoria/scripts/i5a_navegador.py

Capturas previstas en auditoria/capturas/i5c. No fusionar hasta revisión de resultados y capturas. No iniciar I5d.

## Revisión final de las 22 capturas

Tras la validación independiente comunicada por el profesor (178/178; I5a, I5b e I5c PASS en iPad, PC y móvil), se aprobaron siete ajustes: mantener decimales exactos y sus equivalencias, separar métodos de distancia, etiquetar respuestas dobles sin modificar las opciones persistidas, precisar el feedback de predicción y el cero, adaptar las pistas, eliminar lista duplicada y recta coincidente repetida, y mejorar notación y espaciado. Se aplicaron solo a I5c. Las 162 pruebas I2–I5c previas pasaron en V8 simulado; añadidas cuatro pruebas específicas, 19/19 I5c. Total comprobado por suites: 166/166. Pendiente Node completo (182 esperadas) y navegador de la versión revisada. Se mantiene el PR en borrador hasta validación. No se inicia I5d.
