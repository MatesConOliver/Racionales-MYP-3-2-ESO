# Cierre de I3 · Conteo (I3a–I3d)

## I3d
- Rutas: 12 orientaciones (156 combinaciones con 13 modos/contextos), recuento por llegadas, tabla de anotación opcional persistente y cuadrícula sin resultados en desafío. Identidad matemática compartida al intercambiar dimensiones.
- Saludos: 10 tamaños de grupos (130 combinaciones con 13 modos/contextos); investigación de cinco fases con grupos de 3, 4 y 5, selección justificada de regla y aplicación a 12 personas. No se adelanta la regla general durante los tres casos iniciales. Las marcas de parejas se conservan; las exploraciones históricas de tres preguntas siguen siendo válidas.
- Corrección de fixture de I3a e I3d: elegir un desafío realmente nuevo frente al historial, incluidos ejemplos retirados. La regla de dominio permanece intacta.
- Ajustes visuales posteriores a revisión: commit af682be, texto blanco de A/B sobre fondo oscuro y etiquetas de parejas sin salto de línea. Pruebas visuales añadidas en af6b71e.

## Trazabilidad del menú de diez ejercicios
Fuente: Menú Ejercicios de Conteo MYP3 🇪🇸🇬🇧.pdf, páginas 1–3 (ES) y 4–6 (EN). Se cubren las ideas matemáticas, no se replica el sistema de puntuaciones ni se sustituye el trabajo escrito original.

| Nº | Idea del menú | Familia y paquete | Evidencia y adaptación |
|---|---|---|---|
| 1 | Combinaciones del menú | tree, I3a | Árbol de elecciones con categorías reales, ejemplo resuelto, ramas incompletas y desafío sin árbol resuelto. |
| 2 | Divisores sistemáticos | factors, I3c | Parejas, árbol de factores primos, tabla de potencias, lista completa sin duplicados. Incluye 72; no exige orden específico de escritura. |
| 3 | Torneo escolar | pairs, I3b | Recuento de parejas únicas, exclusión diagonal y duplicados. Caso de ocho participantes. |
| 4 | Análisis de un error | double, I3b | Ida y vuelta, diagnóstico 6 × 6, elección de corrección razonada, tabla posterior. |
| 5 | Contar figuras | rect, I3c | Cuadrículas, incluidos cuadrados, recuento por tamaño y posición. Banco incluye 3 × 3. |
| 6 | Códigos de seguridad | code, I3b | Cifras con y sin repetición, cero inicial, peor caso, recuento por posiciones. Incluye 10 × 9 × 8. |
| 7 | Rutas en el mapa | routes, I3d | Derecha/arriba, suma de llegadas, notas opcionales y desafío sin recuentos. |
| 8 | Planificando la excursión | restrict, I3a | Combinaciones incompatibles, ramas prohibidas, recuento de opciones viables y contextos equivalentes. |
| 9 | Metacognición: ¿Tabla o Árbol? | method, I3a; organizador y autorrevisión | Elección del procedimiento y justificación entre alternativas; tabla visual y contraste de estrategias. El párrafo libre y la invención de dos ejemplos del menú no se verifican automáticamente; el docente puede pedirlos aparte. |
| 10 | Apretones de manos | pairrule, I3d | Experimentar con 3, 4 y 5; elegir y explicar regla; aplicar a 12. La app guía la generalización, no evalúa automáticamente una fórmula libre. |

Los cuatro objetivos de Conteo conservan las diez familias originales. La cobertura de las ideas no implica reproducir cada modalidad de respuesta del menú ni evaluar de forma segura una justificación abierta.

## Evidencias y límites
- 62/62 pruebas de lógica y 33/33 recorridos Chromium comunicados por el profesor sobre el HTML previo al ajuste visual (blob f1328a4; revisión d8d2023). Se incluyen las regresiones de I1–I3c y las tres plataformas emuladas de I3d.
- Cinco capturas de I3d revisadas: ejemplo y solución de caminos, experimentación de saludos, selección de regla y aplicación. Los recuentos mostrados son correctos.
- Validación final comunicada por el profesor sobre 1e1bdf4 (blob HTML 3137b180694fc573f18bec7c72ff79ebfd9b8fc8): 62/62 pruebas de lógica y 3/3 recorridos Chromium I3d, con las nuevas comprobaciones de contraste y etiquetas. Las dos capturas finales confirman texto blanco en A/B y parejas completas en una línea. Los 30 recorridos anteriores pasaron sobre d8d2023; los cambios posteriores se limitan a presentación de I3d. Repetir batería completa en I4.
- Pendientes Safari/WebKit, iPad físico y lectores de pantalla reales. I7 completará el muestreo de traducciones/contextos y la revisión global.
- No se cambia PKM, no se despliega y no se fusiona en main.
