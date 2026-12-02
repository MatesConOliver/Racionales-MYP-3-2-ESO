# Implementación I4b — Significado de la fracción

## Alcance

Base: `implementacion-level-up`, merge I4a `c875b216`. Rama `chatgpt/i4b-significado-fraccion`. Hallazgos B3-06…B3-11; seis decisiones aprobadas por el profesor. Unidad conocida; reconstrucción de unidad desconocida se reserva para I4c. Sin despliegue ni cambios en el generador PKM. Se consultó el plan, los hallazgos y el HTML. El profesor confirmó el contenido del PDF «Significado fracción» y aprobó el plan; no se ha repetido una inspección visual directa del PDF en esta intervención.

## Cambios

- `part`: lectura de barras con marcas de unidad, círculos y triángulos; dos particiones 4×4 con cuatro regiones de cuatro casillas de igual área y formas distintas; regiones de áreas desiguales con subdivisiones de igual área; construcción de fracciones de hasta dos unidades mediante casillas táctiles, teclado y entrada de cantidad. El denominador se refiere a una unidad. Las selecciones arbitrarias de la cantidad correcta se aceptan. La solución muestra una representación posible, no la única.
- `meaning`: sustituye la identificación de etiquetas por reparto, medida, cálculo de una fracción de una longitud y lectura de un punto de la recta. No se adelanta el estudio sistemático de operaciones ni el orden y densidad de racionales.
- `wholecheck`: misma longitud comparada con dos unidades; misma fracción de dos longitudes. Resultados propios, impropios y enteros. Escala compartida en las barras. Feedback para inversiones, confusión A/B, diferencia, parte unitaria, numerador/denominador, partes sin colorear y total visible de varias unidades. Se admiten fracciones equivalentes; se respeta la forma pedida. No se exige reducir en las tareas nuevas de interpretación.
- Microlecciones con ejemplos independientes, soluciones razonadas, pistas graduadas, reintentos y cambio a otra modalidad cuando se agota una estructura. El ejemplo y la pregunta se conservan en guardado. Tres familias existentes (67 globales), sin objetivos nuevos; orden de aprendizaje parte → aplicación → referencia. Las plantillas temáticas no cambian la identidad matemática. Se conservan las preguntas históricas guardadas, incluidas las antiguas de etiquetas. Los datos con fuentes que ya existían tienen una probabilidad reducida de aparición; no se incorporan datos reales nuevos. No se han vuelto a verificar esas fuentes externas.
- Desafío: un ejercicio nuevo por familia. Para nuevos dominios, tres aciertos autónomos y una aplicación nueva de `meaning`. Migración prospectiva (`meaningMasteryV`, `meaningLegacyMastered`): conserva objetivos alcanzados y aciertos parciales; no revoca logros anteriores. Se evita que una variante histórica de dato real sustituya la representación en el Desafío del objetivo.
- «Explora: cambia la unidad»: tres casos, seis fases (dos predicciones, dos manipulaciones y dos aplicaciones), escala fija en la manipulación, feedback de las predicciones, síntesis. Guardado independiente (`unitLab`) de las preguntas, lecciones y explorador I4a; salida y retorno, idioma y teclado. Al completar las aplicaciones se registra una exploración distinta (`explored` contiene 4), sin conceder evidencia autónoma. Cuenta como aprendizaje y para la condición existente de cinco exploraciones de Mente exploradora; no cambia el umbral ni los IDs de recompensa. La investigación puede repetirse sin duplicar ese crédito.

## Decisiones de detalle

Dos particiones irregulares, tres investigaciones, cuadrícula auxiliar visible, hasta dos unidades en construcción, magnitudes de longitud expresadas en cm y reparto en metros/litros. Se priorizan fracciones positivas en las tareas de superficie y reparto. La recta se usa para comprender el número, no para anticipar I5. Los ejercicios verbales de operador no tienen dibujo previo que resuelva la operación; la representación se muestra al comprobar. Las tareas de figuras mantienen el dibujo del enunciado y no lo duplican en el feedback. Se conservan las fuentes históricas de forma minoritaria, con redacción corregida de la referencia al total de goles en el dato de Deportes. Se detectó y corrigió una asignación histórica de `family.part.gen` que sobrescribía el nuevo banco. Se corrigió el recuento esperado de 157 a 167 estructuras geométricas en la prueba, no los resultados matemáticos.

## Evidencia ejecutada en ChatGPT

HTML final blob `d8f158163d994e1fcab2f35aba7975b11e227cb0`.

- 58/58 pruebas de I2a–I4a y 13/13 nuevas de I4b ejecutadas mediante el código de las suites con DOM simulado/adaptadores Node en JavaScript V8. 71/71 total en ese entorno.
- I4b: 167 estructuras geométricas × 13 mundos (2171 invocaciones), oráculos racionales y recuento de regiones/áreas coloreadas; más de 4000 invocaciones de aplicación y unidad; 3120 generaciones de las familias reales, 12 modalidades; 12 desafíos; validación del dominio prospectivo, feedback, ayudas, identidad, guardado y tres investigaciones. No se presenta la invocación por contexto como una nueva estructura matemática.
- Generador PKM idéntico byte por byte al de la base I4a (1082 caracteres).

## Validación pendiente antes de PR

Ejecutar en Codespaces `node --test auditoria/scripts/i*_logica.js` (87 pruebas esperadas: 74 anteriores y 13 nuevas, I1 no ejecutado aquí) y `for f in auditoria/scripts/i*_navegador.py; do .venv/bin/python "$f" || break; done` (39 recorridos esperados: 36 anteriores y 3 nuevos de I4b). El nuevo script produce 10 capturas iPad. No se ha ejecutado Playwright aquí; revisar capturas, respuesta, touch y errores de consola. No fusionar hasta comprobar resultados. Safari/WebKit, iPad físico y lectores de pantalla reales siguen pendientes de validación general.

## Validación de Codespaces y ajuste del recorrido I3c

El profesor ejecutó la batería Node completa: 87/87, sin fallos. El recorrido Chromium se detuvo en I3c escritorio en la aserción de novedad del rectángulo 2×5. Se reprodujo el mismo fallo con semillas 10 y 16 en la base I4a y en I4b: un ejemplo retirado aleatorio ya reservaba 5×2 o 2×5, por lo que la aplicación aceptaba el resultado y correctamente no concedía otro acierto autónomo. No se dispone del estado exacto de la sesión fallida de Codespaces. Se ha modificado exclusivamente `i3c_navegador.py` (commit `e8b6967`) para elegir una cuadrícula rectangular inédita y calcular su resultado mediante el producto de las elecciones de dos líneas por dirección. Mantiene la prueba de que la rotación no concede un segundo crédito. El recorrido lógico equivalente con DOM simulado pasó 150 semillas; las colisiones del ejemplo se resolvieron sin modificar el HTML (`d8f158163d994e1fcab2f35aba7975b11e227cb0`). Queda pendiente repetir el recorrido I3c y ejecutar I3d, I4a e I4b en Chromium, y revisar las capturas.
