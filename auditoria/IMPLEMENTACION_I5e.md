# I5e · Sumo y resto fracciones y decimales

## Alcance
Objetivo 12 (índice interno), tres familias originales add/sub/decadd; sin nuevos objetivos ni exploraciones con recompensa. B5-05, B5-08 y B5-09, más manifestaciones de B5-03/04. I5f conserva los problemas de cambios, estimación, paréntesis y estrategias.

## Implementación
- Datos i5e separados de textos, contexto y representación. Cálculo racional exacto, suma conmutativa y resta orientada. Las modalidades de denominador común y numerador intermedio comparten identidad con la operación, pero no conceden evidencia autónoma por sí solas. Se admite cualquier múltiplo común positivo y cualquier respuesta numérica equivalente cuando procede. Se acepta unidad correcta opcional en contexto; la incorrecta es formato.
- Banco de operandos con signos, cero, enteros, propias/impropias, denominadores iguales, múltiplos y otros, decimales hasta milésimas. Ejemplos iniciales más sencillos y distintos de la tarea. Laboratorio independiente 1/2+1/3 reservado, denominadores 6, 12 y 4. Barras de igual unidad y recta con escala para valores con signo; columnas decimales y explicación de llevadas/reagrupaciones. Pistas específicas sin adelantar el resultado final. Repaso independiente conserva borrador; ayuda con operandos actuales registra dos pistas; desafío sin esa ayuda salvo paso a práctica.
- Dominio: seis destrezas y dos rondas de tres; una evidencia nueva de cálculo por destreza, sin pista, primer intento. La destreza de mismo denominador puede acreditarse con suma o resta (ambas se trabajan en práctica); la de entero/fracción también. Las anteriores tres familias conservan progreso y el objetivo histórico completo. Las firmas históricas verificables se interpretan, las opacas no crean nuevas evidencias. No hay cambio en identificadores de recompensa ni generador PKM.
- Contextos de material, recorrido, duración y cambios con signo, simulados en ambos idiomas. Se mantienen cálculos directos para modalidades conceptuales.

## Verificación
- 12/12 casos nuevos ejecutados en un entorno JavaScript con DOM/almacenamiento simulados (mismo cuerpo de pruebas que i5e_logica.js). Sintaxis del script comprobada. Oráculo independiente para el banco de cálculo; ejemplos y 13 modos, formato, identidad, migración, ayudas, progreso, signo y representaciones.
- Añadido auditoria/scripts/i5e_navegador.py para navegador real emulado, captura, flujo de exportación/importación y regreso. Pendiente ejecución en Codespaces de la batería global y los recorridos I5e, I5d, I5c. No se afirma prueba física de iPad ni WebKit.
- La naturalidad de los 12 mundos en los dos idiomas requiere revisión visual humana; la comprobación de texto automatizada no reemplaza esa revisión. Los ejemplos de barras se limitan a magnitudes y denominadores legibles; la recta es alternativa para otros casos. Las equivalencias del ejercicio se consultan dentro de la ayuda, sin sustituir el explorador libre anterior.

## Estado
Rama chatgpt/i5e-suma-resta, pendiente validación independiente y aprobación de fusión.

## I5e-R — revisión de las 18 capturas

Aprobación docente expresa de R1–R6, sin reservas. La primera batería de Codespaces dio 210/211 en lógica y 9/9 en navegador (I5e, I5d, I5c). La única regresión, I2b, suponía que `add` carecía de pedagogía específica. Se conserva la prueba y se amplía: equivalencia histórica sin mathData, suma anterior con y sin mathData, suma nueva con pedagogía y familia no migrada. Las nueve pruebas I2b pasan en JavaScript con DOM simulado.

- R2: equivalencias en líneas separadas, sin punto de multiplicación entre igualdades.
- R3: justificar el múltiplo elegido por el alumno, mostrar las equivalencias correspondientes y después el denominador mínimo; preservar el aviso de repaso.
- R4: microlecciones decimales con dos operandos positivos no nulos, diferente precisión y hasta centésimas; ejemplos independientes.
- R5: recursos plegables, repaso independiente y ayuda específica con la misma política de acceso y dominio; prueba de navegador adaptada al desplegable.
- R6: resta como suma del opuesto; valores absolutos, signos iguales/distintos y cero, sin mostrar resultado numérico durante la pista.

Validación directa: 17/17 I5e y 9/9 I2b, con almacenamiento y DOM simulados; cinco pruebas nuevas R2–R6. Se esperan 216 pruebas en la batería general. Pendiente ejecución independiente de la batería completa y navegador, y revisión de capturas. No fusionar hasta entonces.
