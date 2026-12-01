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

## Validación recibida y revisión visual final

El profesor ejecutó en Codespaces la batería completa: 74/74 pruebas Node y 36/36 recorridos Chromium, sin fallos, sobre la versión `fffb36e` (HTML blob anterior indicado arriba). Se revisaron las seis capturas de iPad solicitadas. Ajustes acotados en `d66aeda`: numeración 0, 1, 2 de unidades en impropias; barras de construcción de igual altura, selección morada con texto oscuro (no anticipa corrección) y rótulo de la segunda barra; investigación sin acciones de práctica duplicadas, dos barras desde el inicio de la fase 2, factor elegido explícitamente respecto de la referencia y conclusión sin rótulo que dé la respuesta; el cierre dirige a la práctica de los tres componentes y separa las dos igualdades de denominadores comunes con «y». No cambia el motor de dominio, el esquema de estado ni las estructuras del banco. HTML actualizado blob `24ea39f0b5b3a118fc2a3882da9de7f64483493d`. Se han vuelto a ejecutar 58/58 comprobaciones de I2a–I4a en el DOM simulado; añadidas aserciones al recorrido de navegador I4a. Pendiente en Codespaces: volver a ejecutar Node y el recorrido I4a en los tres tamaños tras estos ajustes. Safari e iPad físico pendientes.
