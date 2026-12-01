# Implementación I4a — Fracciones y equivalencias

## Alcance

Base: `implementacion-level-up`, merge I3d `17edec40`. Rama `chatgpt/i4a-equivalencias`. Cinco decisiones aprobadas por el profesor, recogidas en DECISIONES_APROBADAS.md. HTML autocontenido, ES/EN. No despliegue, ni cambio de PKM, ni implementación de I4b.

## Cambios

- Amplificación y simplificación con pasos, ejemplos independientes, pistas y feedback específico. Signos, fracciones impropias y equivalentes a enteros. Una fracción completa correcta en una casilla de término se trata como incidencia de entrada, sin intento.
- Comprensión: reconocimiento, construcción táctil o numérica y diagnóstico de errores. Misma unidad de referencia en las representaciones; sin penalización por disposición de las partes seleccionadas cuando su cantidad es correcta. Contextos separados de la identidad matemática.
- Desafío de tres preguntas: amplificación, simplificación, comprensión. El nuevo dominio requiere evidencia autónoma nueva de los tres componentes; la migración conserva el dominio ya alcanzado bajo la regla anterior. Se mantiene la identidad de las dos familias. Los errores posteriores no revocan el dominio.
- Explorador libre: doce referencias, seis históricas conservadas, impropias, negativas, enteros y cero. Referencia fija y segunda fracción modificable; división exacta; límite gráfico de 60 partes explicado.
- Investigación guiada: predicción, amplificación, simplificación, conclusión y aplicación independiente. Cuatro casos. Guardado independiente del explorador libre. Puente a denominadores comunes, sin operaciones de I4b. Actividades guiadas sin evidencia autónoma de dominio.

## Decisiones de detalle

Cuatro casos guiados y doce referencias seleccionables; se conserva el límite de 60 partes. El banco conceptual se concentra en fracciones propias positivas, mientras signos e impropias se trabajan en cálculo y visualización libre. No se crean familias ni menús adicionales. Se adapta la expectativa de progreso de I2a al nuevo criterio aprobado, sin eliminar pruebas previas. Diseño basado en el plan y auditoría curricular anteriores; no se ha repetido una lectura directa de todos los PDF originales en esta intervención.

## Evidencia ejecutada en ChatGPT

- HTML final, blob `fe5f46b4d6382de5acae546c8dedad4a74decd42`.
- 46/46 pruebas anteriores de I2a–I3d y 12/12 nuevas de I4a ejecutadas mediante el código de las suites en JavaScript V8 con DOM simulado y adaptadores de Node; no equivale a ejecutar el comando Node en Codespaces.
- Nuevas pruebas: 480 casos explícitos de amplificación, 1000 muestras de simplificación, 819 invocaciones del banco conceptual (63 estructuras matemáticas; las llamadas de diagnóstico sin contexto incluyen repeticiones), entradas, construcción de seis novenos, dominio, migración, identidad, preferencias, cuatro investigaciones, doce referencias y validación de estado malformado.
- Sección del generador PKM idéntica byte por byte a la base I3d (1082 caracteres).

## Validación pendiente antes de PR

Ejecutar en Codespaces `node --test auditoria/scripts/i*_logica.js` (74 pruebas esperadas: 62 anteriores más 12 nuevas; I1 no ejecutado aquí) y todos los scripts `i*_navegador.py` (36 recorridos esperados: 33 anteriores más tres nuevos en I4a). Revisar capturas de I4a y errores de consola. No se ha ejecutado Playwright en esta intervención. Safari, iPad físico y revisión de accesibilidad real siguen pendientes. No fusionar hasta comprobar los resultados y corregir cualquier regresión.
