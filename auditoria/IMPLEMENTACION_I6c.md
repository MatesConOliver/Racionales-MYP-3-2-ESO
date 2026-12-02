# I6c — Combino operaciones y referencias

## Alcance
Aprobación docente a–g. Hallazgos B6-02, B6-04 y parte pertinente de B6-05: se corrigen las cuatro familias existentes, sin crear investigación ni mecánicas. B6-05 no exige una nueva investigación separada por acuerdo docente. Potencias quedan para el espacio siguiente.
- mixed: seis estructuras, prioridad, paréntesis, igualdad de prioridad (×/÷ y +/−), signos, decimales y anidados; elección o cálculo, pasos y pistas.
- fractionof: cantidad concreta y fracción de fracción, con fracciones no unitarias, unidades y barras de referencia.
- remain: pendiente, segunda etapa o total completado; barras y diagnóstico de suma directa.
- model: +, −, × y ÷, elección de expresión o cálculo, mismos datos con significados distintos.
- ES/EN, doce mundos y sin temática. Cálculo de jerarquía directo. No se utilizan datos externos.
- Cuatro destrezas, desafío 3 + pendientes, cierre con siguiente objetivo. Conservación de registros y sesiones anteriores; ayudas y repeticiones sin dominio. Firma independiente del tema y de la elección/cálculo a efectos de novedad; historial decimal validado. Recursos visuales solo tras resolver o como ayuda específica.

## Comprobaciones
- 10/10 casos de i6c_logica.js ejecutados mediante el motor JS y el DOM simulado del harness (no proceso Node real). Incluye 2860 preguntas generadas, comparación con expresiones numéricas independientes, ES/EN, unidades, ayudas, historia, lecciones y dominio.
- Regresión inmediata i5f 13/13, i6a 11/11, i6b 12/12 en el mismo entorno antes del último ajuste de presentación.
- Navegador real no ejecutado aquí. i6c_navegador.py preparado para iPad emulado, PC y móvil, 13 capturas iPad; comprueba el caso de unidad, hints, cierre y respaldo.
- Ejecutar en Codespaces: `node --test auditoria/scripts/i*_logica.js` y `.venv/bin/python auditoria/scripts/i6c_navegador.py`. Revisar capturas antes de fusionar. No se modificó el generador PKM ni se publicaron cambios en main.

## I6c-R — Validación visual posterior
- Primera validación docente en Codespaces: 262/262 pruebas Node y recorridos PASS iPad, PC y móvil (13 capturas iPad).
- R1: el contexto musical distingue la grabación total de cada fragmento en ES/EN, también al visualizar una sesión ya guardada. No se modifican firma, datos ni borrador.
- R2: la lista de progreso usa i6cNames, muestra los cuatro nombres y sus estados; se elimina la enumeración duplicada en la introducción.
- R3: título general «Fracción de una cantidad» / «Fraction of an amount»; título específico «Fracción de una fracción» / «Fraction of a fraction» para la modalidad part en microlección y ejercicio.
- 13/13 casos de i6c_logica.js superados en el entorno JS simulado tras las correcciones; se añadieron tres regresiones específicas. El navegador real se debe volver a ejecutar en Codespaces con las nuevas aserciones; no se ha fusionado.
