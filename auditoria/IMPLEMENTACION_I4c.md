# Implementación I4c — Reconstrucción de la unidad (Up and down)

## Alcance

Base: `implementacion-level-up`, PR #11 fusionada en `d5598d8d11bb89f4c84dd3e5b83cc56dea47bf0e`. Rama `chatgpt/i4c-reconstruccion-unidad`. Hallazgos B3-12…B3-19 y seis propuestas aprobadas. Se revisó el HTML fusionado, los hallazgos, las observaciones docentes y el plan. Se trabaja a partir de la descripción y confirmación previa de las referencias (Significado fracción y Up and down); no se ha repetido una inspección visual directa de los PDF originales. No se modifica la rama base, no se despliega y no se inicia I4d.

## Implementación pedagógica

- B3-12: la figura aporta la magnitud. Se varían fracción, magnitud de partida y tamaño de la fracción unitaria. Por ejemplo, 3/4 representados por 6 o 9 segmentos dan unidades de 8 o 12; 3/5 de 6 segmentos da unidad de 10. Los enunciados visuales no incluyen el recuento de la figura. Descripción accesible equivalente; el triángulo describe catetos y medias casillas sin revelar el área calculada.
- B3-13/B3-18: figuras T, L, escalonadas, rectángulos y triángulos rectángulos de catetos 2, 4 y 6 lados de casilla. Fracciones propias e impropias. Particiones con grupos numerados de igual área. Transformaciones de longitudes y áreas con distinto denominador, incluidos décimos y doceavos en áreas. No se introducen negativos en magnitudes geométricas ni operaciones formales fuera del alcance.
- B3-17: cuadrícula de 8×6; alternativas por toques y teclado. Área libre acepta cualquier distribución de la cantidad correcta (incluso dispersa si no se exige continuidad). Continuidad por lados, inclusión de todas las casillas iniciales y construcción dentro de la figura inicial se comprueban solo si son condiciones expresas. Botón de copiar figura inicial en inclusión/reducción. No se acepta un número aislado como prueba de una condición geométrica; las casillas son botones accesibles por teclado. Para áreas libres se admite la entrada numérica, con una representación automática. Las longitudes ofrecen extremos tocables cuando hay hasta 36 partes, deslizador, campo numérico y +/−. Para mayor número de partes se priorizan deslizador/campo/stepper en lugar de una fila excesivamente larga. Escala constante de los diagramas de longitud durante la modificación.
- B3-13: 5/3 representados por cinco segmentos; unidad de tres segmentos; 3/4 de ella equivalen a 9/4 segmentos originales. El alumno elige subdividir cada segmento, por ejemplo en cuatro partes, y construye nueve partes pequeñas. Si distintas particiones producen exactamente la misma longitud se aceptan. No se admite aproximar. Se conserva la longitud construida al cambiar a una partición compatible; si no es representable exactamente se deja pendiente. En áreas se seleccionan casillas completas de la cuadrícula; los triángulos originales incluyen medias casillas, pero la reconstrucción se diseña con área entera en la cuadrícula. No hay editor de polígonos libres ni de medias casillas seleccionables.
- B3-14/B3-15/B3-19: feedback por confusión de figura/unidad, parte unitaria, denominador, diferencia aditiva, dirección de escala, errores cercanos, condición geométrica y transformación. Dos pistas progresivas y solución explicada con modelo visual. La segunda pista muestra la partición de partida y el tamaño de la parte unitaria, no la construcción final. Ejemplos independientes de la misma modalidad, sin modificar borradores empezados. La solución de áreas muestra una construcción posible; los grupos de igual área no tienen por qué estar conectados ni tener igual forma si no se exige. La solución de la transformación de longitud muestra unidad subdividida y fracción buscada con líneas gruesas para distinguir las partes del nuevo denominador.
- B3-16: se conserva la exploración previa empezada; las investigaciones nuevas tienen cuatro casos (tres de longitud y uno de área), seis fases: predicción, fracción unitaria, unidad, transformación, regla y transferencia. Las fases de reconstrucción muestran una representación que cambia con la cantidad seleccionada; en investigación de área se usa el control de cantidad con representación automática, mientras que las tareas geométricas abiertas están en práctica/desafío. Los datos se mantienen dentro de cada caso. Guardado independiente de I4a/I4b, incluyendo fase, predicción, partición, borrador, resultados de las etapas resueltas y regla. Las respuestas completadas se validan al importar. Los casos mostrados se reservan en el historial para no volver a considerarlos inéditos. Al completar se registra la exploración 5 sin conceder crédito autónomo, sin duplicar el logro de exploraciones.
- Se emplean las plantillas temáticas de los doce mundos y matemáticas directas en las cuatro familias. No se añaden datos reales ni se requieren conocimientos externos de franquicias.

## Dominio y compatibilidad

Durante la implementación se detectó que `uptransfer` se añadía después de las cuatro definiciones principales a `objectives[5][2]`. Es la quinta familia histórica descrita en la auditoría. Conforme al alcance aprobado, las transformaciones de áreas se integran en `uptarget`; `uptransfer` se conserva como identificador compatible, con generador actualizado si se accede desde un registro o error antiguo. Cuatro familias activas en las nuevas actividades, interfaz, Desafío, repaso de destrezas y global. Se preserva el total interno de 67 identificadores, las partidas históricas y los registros.

Migración prospectiva `upMasteryV` / `upLegacyMastered`: un perfil antiguo con los cinco tipos conseguidos conserva el objetivo. Los aciertos parciales se mantienen. Para objetivos nuevos o incompletos se exige un acierto independiente de cada familia activa (cuatro en total como mínimo), incluido uno en `uparea` con condición geométrica y uno en `uptarget` que necesite subdividir. Este último requisito de subdivisión es una concreción de la evidencia de transformación aprobada; las variantes de área y las que no necesitan subdividir siguen disponibles en práctica. Cambiar gustos no sustituye una pregunta empezada ni degrada la condición exigida en preguntas futuras del mismo desafío. La firma matemática ignora el tema, la forma equivalente de la fracción y el cambio de contorno con igual magnitud/condición; reconoce firmas de la familia histórica y las de la antigua transformación de áreas. No se pierden créditos previos. No se modifican los IDs, condiciones generales ni generador PKM. El almacenamiento y los códigos siguen siendo locales, no certificación segura.

## Banco y pruebas ejecutadas

HTML final blob `87b75163a9806975460cd11da5aaa8fc66c6dfcf`, último commit de HTML `86805cc`.

| Familia activa | Filas paramétricas | Firmas distintas |
|---|---:|---:|
| upbar | 168 | 146 |
| uparea | 1020 | 438 |
| uptriangle | 130 | 96 |
| uptarget | 2167 | 1289 |
| Total | 3485 | 1969 |

En `uptarget` hay 1269 filas de área y 578 filas de longitud que requieren subdivisión. La familia histórica `uptransfer` reutiliza las 1269 filas de área (517 firmas); no se suma al total activo. Las filas no equivalen a ejercicios independientes de dominio y las combinaciones temáticas no multiplican las firmas.

- 19/19 pruebas nuevas en `auditoria/scripts/i4c_logica.js`, ejecutadas mediante adaptadores Node y DOM simulado en V8. Oráculo racional independiente para todas las filas, recuento de áreas y grupos, fórmula de área de polígonos para triangulación, 4160 generaciones del banco real (4 × 13 × 80), feedback, condiciones geométricas, subdivisión, ejemplos, identidad y alias históricos, 12 desafíos (uno con error intencionado), migración, cuatro investigaciones, validación de datos y nuevo arranque desde el almacenamiento simulado.
- 73/73 pruebas anteriores I2a–I4b en el mismo entorno. Total 92/92. La suite I1 que requiere Node, git y archivos de referencia no se ha ejecutado aquí.
- Generador PKM idéntico byte por byte al de la base fusionada I4b (1082 caracteres).
- Durante la preparación se corrigieron una referencia de nombre del validador de la investigación, un recuento de ancho del SVG en una prueba y la omisión inicial del identificador histórico uptransfer en la planificación del Desafío. No se guardó el borrador de investigación que contenía la referencia errónea. Las pruebas definitivas comprueban las cuatro destrezas activas y las cinco históricas.
- Preparado `auditoria/scripts/i4c_navegador.py`, sin ejecución real de Playwright en este entorno. Genera diez capturas iPad. Los casos de práctica y microlección son deterministas; el Desafío usa el generador real. La prueba interactúa con controles, revisa feedback, cambio de idioma, recarga y ausencia de desbordamiento de página.

## Validación pendiente antes de PR

En Codespaces: `node --test auditoria/scripts/i*_logica.js` (108 pruebas esperadas = 89 anteriores + 19 nuevas) y `for f in auditoria/scripts/i*_navegador.py; do .venv/bin/python "$f" || break; done` (42 recorridos esperados = 39 anteriores + 3 nuevos). Revisar capturas, tamaños de botones, visualización de los diagramas y cuadrícula, feedback, selección y partición al recargar. No fusionar hasta comprobar resultados y revisar capturas. Safari/WebKit, iPad físico y lectores de pantalla reales siguen pendientes de validación general.


## Primera validación en Codespaces y adaptación de regresiones

El profesor ejecutó la batería completa de lógica: 107/108 aprobadas (19/19 I4c). I1 falló porque su prueba de preferencias creaba una nueva exploración 5 y esperaba el antiguo `state.work['explore:5']`; I4c abre `uplab` para las nuevas exploraciones. Se conserva la prueba original mediante una partida histórica explícita (incluido cambio de gustos antes y después de comenzar), y se comprueba además la nueva investigación, su borrador, reservas y cambios de tema/idioma. La prueba actualizada pasó en el entorno JavaScript con DOM simulado; falta repetirla en Node real. Commit `e8b3804`.

En navegador pasaron I1, I2a e I2b. I2c se detuvo al buscar el enunciado y los controles anteriores de `uparea`. Se mantiene el recorrido original con una pregunta histórica explícita y se añaden comprobaciones del nuevo control de área libre (teclado, foco, aria-pressed, campo numérico, dimensiones de 44 px y ausencia de desbordamiento) y del stepper de longitud (teclado, foco y sincronización con el deslizador). Commit `936d858`. No se ha ejecutado Playwright aquí. No se ha cambiado el HTML ni eliminado una aserción de cobertura histórica.

Pendiente: repetir Node y la batería de navegador en Codespaces; no hay resultados todavía de I2c completo ni de los recorridos posteriores de esa ejecución. No fusionar hasta completar pruebas y revisar las capturas de I4c.
