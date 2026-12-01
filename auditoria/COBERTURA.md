# COBERTURA — Auditoría de «Level Up: Números racionales»

**Archivo auditado:** `racionalesMYP3.html` (sin modificar; blob Git `0c2de043…`). **Marco:** `AUDITORIA_Level_Up_2ESO.md` (ya disponible). Cada bloque indica su propio entorno; las limitaciones de un bloque no se extrapolan a los demás.
**Bloques:** 1 (primera entrada → primer objetivo) cerrado · 2 (Conteo) cerrado con cobertura razonable · 3 (Espacio 2) **objetivos 1-4 auditados; cerrado con cobertura razonable (Desafíos 1-3 pendientes)** · 4 (Espacio 3 «Más allá del cero») **objetivos 1-3 auditados (B4-01…B4-18); cerrado con cobertura razonable** · 5 (Espacio 4 «Todo cambia») **cerrado con cobertura razonable (B5-01…B5-11): objetivo 1 en profundidad, objetivos 2-4 en auditoría abreviada (completada)** · 6-7 (Espacios 5-6) **auditoría abreviada estática + muestra (B6-01…B6-05, B7-01…B7-05)** · 8 (progreso, continuidad y recompensas) **revisión estática + pruebas de lógica; interacción pendiente**. · 8–9 código/pruebas de lógica (sin navegador); 10 síntesis y plan completados.

# BLOQUE 1 — primera entrada → primer objetivo recomendado
**Entorno (histórico):** Playwright + Chromium 157 headless; móvil 390×844 (táctil emulado) y escritorio 1280×800; `file://` **sin red**; locale es-ES. Sesión anterior de otro agente; sus scripts no están en el repositorio.

## Matriz de cobertura
| Elemento del bloque | Cómo se probó | Dispositivo | Resultado | Hallazgos | No cubierto |
|---|---|---|---|---|---|
| Primera entrada | Carga limpia, lectura de la pantalla como alumno nuevo | Móvil, escritorio | Cubierto | B1-05, B1-08 | Segunda visita en dispositivo distinto |
| Selección de intereses y mundos | Elegir 1-2 mundos; no elegir; «Modo mixto»; «Matemáticas directas»; 10 cargas sin elegir | Móvil | Cubierto | B1-01, B1-04, B1-05 | Seleccionar los 12; efecto sobre cada tipo de ejercicio |
| Pantalla de Inicio | Lectura completa, capturas, tamaños táctiles, recorrido de tabulación | Móvil, escritorio | Cubierto | B1-07, B1-10 | Home con progreso ya iniciado (Bloque posterior) |
| Recomendaciones de Nova | Botón de la Home → lección; texto y destino | Móvil, escritorio | Parcial (solo estado inicial) | B1-08, B1-10 | Recomendaciones tras actividad a medias, errores o repaso |
| Sistema de navegación | Inicio, Ajustes, English, Volver al objetivo/espacio, Atrás del navegador, Mis mundos, Mi progreso | Móvil | Cubierto | B1-06, B1-11, B1-12 | Teclado completo, lector de pantalla |
| Sistema de progreso inicial | «Mi progreso» y contadores a cero; pantallas de espacio y objetivo | Móvil | Cubierto | B1-07, B1-13 | Cómo suben los contadores (se verá al resolver ejercicios) |
| Acceso al primer objetivo recomendado | Home → «Aprender con Nova» → lección «Árbol de elecciones»; Volver al objetivo → Espacio 1 | Móvil | Cubierto hasta mostrar la pregunta (**no se respondió**) | B1-02, B1-03, B1-09 | Resolver la pregunta, pistas, feedback, «ejemplo resuelto» (desplegable no abierto) |

## Pruebas realizadas (resumen)
1. Primera pantalla: texto, captura y altura de página.
2. Selección de mundos con toques; estado visual; ¿qué ocurre con «Modo mixto»?
3. «Continuar» → Home; texto y capturas móvil y escritorio.
4. «Aprender con Nova» → lección; captura completa; árbol en `scrollWidth/clientWidth`.
5. Lección → objetivo → espacio → Inicio → Mi progreso; texto completo de cada una.
6. 6 cargas sin elegir mundos (placeholder frente a caminos dibujados) y 10 cargas para el reparto de temas.
7. «Matemáticas directas»; recarga; «Inicio» en la primera pantalla; «Mis mundos»; Ajustes; cambio de idioma; ubicación de la fila secundaria.
8. Tamaños táctiles (<44 px), desbordamiento horizontal, orden de Tab, foco tras navegar, botón Atrás.

## Limitaciones (históricas, solo Bloque 1)
- **Sin red:** no se vieron las imágenes externas (solo el icono de reserva); no se probó el comportamiento de carga.
- **Táctil emulado:** no se probó un gesto de deslizar real (afecta a B1-02) ni un dispositivo físico.
- **Sin lector de pantalla** ni zoom del sistema; la letra grande no se probó.
- **Perspectiva no totalmente ingenua:** el código fuente del HTML estaba ya en el contexto de la conversación. Se evitó usar las soluciones internas, no se invocó `window.__levelup` y los hallazgos de contenido (p. ej. B1-03) se confirmaron **con cargas repetidas**, no leyendo el código.
- **Contenido aleatorio:** cada carga genera ejercicios distintos; los hallazgos se apoyan en varias cargas, no en una sola.
- **No se resolvió ningún ejercicio** en este bloque.
- **Instrucciones de auditoría ausentes:** *resuelto*; el documento ya está disponible y el formato se alineó en el Bloque 2.

# BLOQUE 2 — Conteo (Espacio 1 «¿Sabemos contar?»)
**Entorno:** Codespaces, Playwright 1.65 + Chromium, `file://` con acceso a red (las imágenes externas cargaron). iPad 820×1180 prioritario (táctil emulado), móvil 390×844 y escritorio 1280×800 en muestra. Mundos Videojuegos + Deportes (+ Español/Inglés). Respuestas correctas calculadas por el auditor desde el enunciado; el código se leyó **después** del recorrido. Estado: **Cubierto** (probado como alumno) · **Parcial** · **Solo código**.

| Obj / elemento | Modos | iPad | Móvil | PC | Inglés | Estado | Hallazgos | Script |
|---|---|---|---|---|---|---|---|---|
| 1 Árbol, Árbol con restricciones, Tabla o árbol | Aprender, Practicar, Desafío, errores, pistas | ✓ | ✓ (muestra) | ✓ (muestra) | ✓ Practicar | Cubierto | B2-01…07, B2-16 | b2_o1.py, b2_cierre_c/d/e.py |
| 2 Secuencias, Parejas únicas, Ida y vuelta | Aprender, Practicar, Desafío | ✓ | – | – | ✓ Practicar | Cubierto | B2-08, 09, 17, 18 | b2_o2.py, b2_cierre_f.py |
| 3 Divisores, Rectángulos | Aprender, Practicar, Desafío, errores | ✓ | ✓ | ✓ | ✓ Practicar | Cubierto | B2-11…14 | b2_o3*.py |
| 4 Caminos, Patrón de parejas | Aprender, Practicar, Desafío 3/3 | ✓ | ✓ | ✓ | ✓ Practicar | Cubierto | B2-15 | b2_o4.py, b2_o4c.py |
| 4 Exploración «saludos» | 3 preguntas + resumen final | ✓ | – | – | – | Cubierto (con error en P3) | B2-15, 19 | b2_o4d.py, b2_cierre_a.py |
| Mi progreso y recomendaciones de Nova | tras error+ayuda, acierto en Practicar, Desafío completado | ✓ | – | – | – | Cubierto | positivos (HALLAZGOS) | b2_cierre_a/b.py |
| Nueva ronda | árbol ×7 rondas, divisores ×5 | ✓ | – | – | – | Cubierto | B2-16 | b2_cierre_b/e.py |
| Inglés: Aprender, Desafío, exploración | – | – | – | – | – | **No probado** (solo Practicar) | – | – |
| Contraste con el menú de Conteo MYP 3 | 10 ejercicios | – | – | – | – | Cubierto (UI + código) | B2-17, B2-18 | – |
| Causas en código | `make`, `feedback`, `inputHTML`, `coreSig`, `def()` | – | – | – | – | Cubierto en lo necesario | ampliaciones | – |

**Reproducir:** desde la raíz, `.venv/bin/python auditoria/scripts/<script>.py` (algunos aceptan `movil`/`pc`, p. ej. `b2_cierre_c.py movil`). Capturas en `auditoria/capturas/b2/` (selectivas).

## Limitaciones del Bloque 2
- Táctil emulado: sin iPad físico, teclado iOS, deslizamiento real ni lector de pantalla; zoom del sistema no probado.
- Contenido aleatorio por carga: hallazgos apoyados en varias cargas, no en una.
- Pruebas con red disponible: modo sin conexión no verificado (arrastra B1-09).
- Respuestas correctas calculadas por el auditor (no se contrastó con las internas salvo la inspección posterior de las fórmulas).
- Inglés: solo Practicar de las 9 familias y la lista de palabras españolas; no se leyó cada texto con ojo de nativo.
- Aprender con Nova: revisado en iPad, no repetido en móvil/escritorio.
- La inspección de código fue dirigida a confirmar causas; no es una auditoría técnica exhaustiva.
- Causa de «Aprendizaje 2/21» tras la exploración sin confirmar (B2-19 [SOSP]).

## Trasladado a bloques posteriores
- Modo sin red / Exportar HTML sin conexión (B1-09), sobre todo si hay imágenes de Minecraft/Fortnite/Pokémon.
- Pruebas con iPad físico y accesibilidad (teclado iOS, lector de pantalla, letra grande).
- Aprender, Desafío y exploración en inglés para todo el producto; revisión lingüística.
- Pokemáticos, Reiniciar/Exportar/Importar, Desafío global, Repasar y espacios repetido-espaciado.
- B2-02 es transversal: anotar nuevos ejemplos de feedback genérico en los Espacios 2-6.
- Contrastar con el profesor las cuestiones abiertas: separar investigación y aplicación (B2-15), mensajes finales de exploración (B2-19).

## ¿Bloque 2 cerrado?
**Sí, con cobertura razonable.** Los 4 objetivos, sus 9 familias, la exploración, progreso, recomendaciones, «Nueva ronda», inglés (Practicar), móvil/PC en muestra y el menú de clase están cubiertos. Lo pendiente está registrado arriba y no es específico de Conteo.

# BLOQUE 3 — Una cantidad, muchas formas (Espacio 2)
**Entorno:** Codespaces, Playwright + Chromium, `file://` con red, iPad 820×1180 táctil emulado, español, Videojuegos + Deportes, `localStorage` limpio por prueba. Respuestas correctas calculadas por el auditor; código abierto **después** del recorrido y solo para causas. Referencias leídas: «up and down» (completo), adecuación MathBits A2-A3-A4 (completo); «Significado fracción» es escaneo sin texto (solo fragmentos); MathBits original, MYP y LOMLOE no releídos en esta sesión.
**Espacio 2 (4 objetivos):** 1 Amplifico y simplifico · 2 Entiendo qué representa una fracción · 3 Reconstruyo la unidad · 4 Cambio de representación y unidad.

| Obj / elemento | Modos | iPad | Móvil | PC | Inglés | Estado | Hallazgos | Script |
|---|---|---|---|---|---|---|---|---|
| 1 Pantalla del objetivo y del espacio | lectura | ✓ | – | – | – | Cubierto | ampl. B1-07 | b3_common.py |
| 1 Aprender «Amplificar» (explorador + pregunta) | errores sobre la pregunta, «Otro ejemplo» ×14 | ✓ | – | – | – | Cubierto | B3-02, B3-05 | b3_o1_explorador.py, b3_o1_leccion_amp.py |
| 1 Aprender «Simplificar» + ejemplo resuelto | lectura, ejemplo abierto | ✓ | – | – | – | Cubierto | positivo | b3_o1_leccion_simp.py |
| 1 Explorador: referencia fija, tope, mensajes | ×2/×3/×6/÷2…, Volver | ✓ | – | – | – | Cubierto | B3-02 (+positivos) | b3_o1_explorador.py, b3_o1_explora2.py |
| 1 Exploración «Explora: la misma cantidad» | Abrir explorador | ✓ | – | – | – | Cubierto (no tiene preguntas ni resumen) | B3-02 | b3_o1_explora.py |
| 1 Practicar «Amplificar» | 10 cargas, 3 errores típicos, pistas, solución | ✓ | – | – | – | Cubierto | B3-01, B3-03, B3-04 | b3_o1_practicar_probe.py, b3_o1_errores.py, b3_o1_formato_amplificar.py |
| 1 Practicar «Simplificar» | 10 cargas, sin reducir/decimal/valor distinto, negativos, n/n | ✓ | – | – | – | Cubierto | B3-01, B3-03, B3-04 | b3_o1_errores.py, b3_o1_formato_simplificar.py, b3_o1_signos_unidad.py |
| 1 Desafío | 2 de 3 preguntas respondidas (amplificar y 3/3); la tercera, −15/9, se vio sin responder | ✓ | – | – | – | **Parcial** (tercera pregunta, −15/9, no respondida; resumen final y progreso no vistos) | B3-04 | b3_o1_desafio.py |
| 1 Causas en código | `def('equiv')`, `def('reduce')`, `feedback()`, `assess()`, `labData()`, `eqSamples` | – | – | – | – | Cubierto en lo necesario | ampliaciones | – |
| 2 Pantalla del objetivo + 3 Aprender | lectura, pregunta, ejemplo resuelto | ✓ | – | – | – | Cubierto | B3-06, B3-09 | b3_o2_scan.py, b3_o2_ejemplos.py |
| 2 Practicar «Significados» | 8 cargas, opciones, pistas, solución | ✓ | – | – | – | Cubierto | B3-06, B3-08, B3-09 | b3_o2_banco.py, b3_o2_tipo0.py, b3_o2_tipo0b.py, b3_o2_pistas.py |
| 2 Practicar «Parte de una unidad» | 8 cargas, 5 errores plausibles + texto, pistas, solución | ✓ | – | – | – | Cubierto | B3-06, B3-09, B3-10 | b3_o2_banco.py, b3_o2_errores.py, b3_o2_pistas.py |
| 2 Practicar «La unidad de referencia» | 8 cargas, 4 errores, equivalente 12/3, pistas, solución | ✓ | – | – | – | Cubierto | B3-07, B3-09, B3-11 | b3_o2_banco.py, b3_o2_errores.py, b3_o2_pistas.py |
| 2 Desafío | **no ejecutado**: solo se conoce que son 3 preguntas (una por tipo) por la pantalla y el código | – | – | – | – | **No probado por interacción** (solo código) | – | – |
| Referencia «Significado fracción.pdf» | Obj. 1: **no consultado visualmente** (solo texto extraído, sin contenido). Obj. 2: 5 páginas renderizadas a 70 dpi y vistas | – | – | – | – | Cubierto visualmente desde el obj. 2 (sin OCR) | B3-06 | render_pdf_paginas.py |
| 2 Causas en código | `def('meaning')`, `partQ`, `facts`, `def('wholecheck')` | – | – | – | – | Cubierto en lo necesario | B3-07…B3-11 | – |
| 3 Pantalla del objetivo + 5 Aprender | lectura (lección, pregunta, figura), DOM de herramientas | ✓ | – | – | – | Cubierto | B3-12, B3-15, B3-19 | b3_o3_scan.py, b3_o3_dom.py |
| 3 Practicar «longitud» (`upbar`) y «De una fracción a otra» (`uptarget`) | 5 errores típicos, atajo, 2 pistas, solución, construcción con stepper | ✓ | – | – | – | Cubierto | B3-12, B3-14, B3-15, B3-17 | b3_o3_longitud.py, b3_o3_atajo.py |
| 3 Practicar «superficie» (`uparea`) | 3 construcciones válidas distintas (bloque, columnas, casillas dispersas), +1/−1, figura dada, pistas, solución | ✓ | – | – | – | Cubierto | B3-12, B3-14, B3-17 | b3_o3_superficie.py, b3_o3_sonda.py |
| 3 Practicar «triángulo» y «otra superficie» (décimos) | errores, atajo, pistas (diff), solución | ✓ | – | – | – | Cubierto (sin construcciones alternativas propias) | B3-12, B3-15, B3-18 | b3_o3_atajo.py, b3_o3_pistas.py |
| 3 Ejemplo resuelto ×5 | lectura de texto y figuras | ✓ | – | – | – | Cubierto | B3-15 | b3_o3_ejemplo.py |
| 3 Exploración «Reconstruye una unidad» | recorrido completo (3 preguntas) y pantalla final | ✓ | – | – | – | Cubierto (sin síntesis) | B3-16 | b3_o3_explora.py |
| 3 Desafío (5 preguntas) | **no ejecutado**; solo conocido por pantalla y código | – | – | – | – | **No probado por interacción** | – | – |
| 3 Causas en código | `upQ`, `visual()` (strip/area), controles `build`, `assess()`, `exploreItems(5)` | – | – | – | – | Cubierto en lo necesario | B3-12…B3-19 | – |
| Referencia PDF (5 págs. en `/tmp/sig_*.png`) y artículo up and down | contraste de ideas T/L/triángulo/papiro con las familias | – | – | – | – | Cubierto | B3-13 | – |
| 3 B3-16 comprobación | revisión de registros/script y código de `exploreItems(5)` | – | – | – | – | Error del **informe** (mezcla de dos recorridos, N=15 y N=20); la app conserva los datos (único `k`); sin nueva prueba | B3-16 | b3_o3_explora.py |
| 4 Pantalla + 4 Aprender + ejemplos | lectura (sin figuras, svg=0) | ✓ | – | – | – | Cubierto | B3-20, B3-25 | b3_o4_scan.py |
| 4 Practicar ×4 tipos | 6 cargas por tipo, bancos | ✓ | – | – | – | Cubierto | B3-21, B3-22, B3-23 | b3_o4_scan.py |
| 4 Validación (decimal, unidades, %, exacto) | equivalentes, no reducido, coma/punto, `%`, errores típicos | ✓ | – | – | – | Cubierto (una carga por caso) | B3-24 | b3_o4_valida.py, b3_o4_ayudas.py |
| 4 Pistas y soluciones ×4 | 2 pistas + solución | ✓ | – | – | – | Cubierto | B3-25 | b3_o4_ayudas.py |
| 4 Exploración | no existe (0 «Explorar») | ✓ | – | – | – | Verificado ausencia | B3-25 | b3_o4_ayudas.py |
| 4 Desafío (4 preguntas) | recorrido completo respondiendo bien; sin errores ni progreso | ✓ | – | – | – | **Parcial** (feliz camino; sin errores, progreso ni «Ya sé hacerlo») | B3-25 | b3_o4_desafio.py |
| 4 Causas en código y adecuación MathBits | `def('decimal'|'unit'|'percent'|'recurring')`, `decimalFacts` | – | – | – | – | Cubierto | B3-20…B3-24 | – |
| 4 Comprobación puntual «36 s … 12/60» (B3-25) | 8 cargas de Aprender «Conversiones» comparando enunciado y ejemplo | ✓ | – | – | – | Error del **informe** (mezcla del enunciado de 36 s con el ejemplo de 12 s); la app es coherente | B3-25 | b3_o4_ejemplo_unit.py |
| Síntesis del Bloque 3 | veredicto, carencias, pendientes | – | – | – | – | Redactada en HALLAZGOS.md | – | – |

## Limitaciones (Bloque 3, objetivo 1)
- Solo iPad emulado y español (decisión de la petición); móvil, PC e inglés pendientes (afecta al explorador y a la barra con muchas partes).
- Desafío: no se completó, no se verificó el progreso («Ya sé hacerlo») ni «Nueva ronda» (mecanismo ya visto en B2).
- Negativos: se probó la convención de signo en −9/3 (`3/−1`, `−3.0`); no se encontró en 40 cargas un caso con entero negativo para verificar «−3» sin «/1», ni una mezcla de signo con resultado no entero.
- No se probó volver al explorador desde suma/resta a medias (regresión 2 del marco): corresponde al Obj. de suma/resta del Bloque 4.
- «Significado fracción» no consultado en profundidad (sin OCR); las comprobaciones sobre unidad/papiro quedan para los objetivos 2-3.
- Tamaño del banco extraído del código (`ri()` rangos), no de un muestreo exhaustivo.

## Limitaciones (Bloque 3, objetivo 2)
- Solo iPad y español; **Desafío del objetivo 2 no ejecutado ni observado** (lo único conocido viene del código; 3 tipos = 3 preguntas; progreso y «Ya sé hacerlo» no verificados).
- Solo mundos Videojuegos + Deportes; el banco de `meaning`/`wholecheck` se obtuvo de 8 cargas por tipo y del código; `facts` listado en B3-10.
- No se comprobó si la barra de «Parte de una unidad» aparece tras un acierto directo (se vio con «Ver solución»).
- El PDF escaneado se inspeccionó a baja resolución (70 dpi); suficiente para ver figuras y enunciados, no se transcribió manuscrito completo.

## Limitaciones (Bloque 3, objetivo 3)
- Solo iPad y español; **Desafío del objetivo 3 no ejecutado** (progreso, «Ya sé hacerlo» y composición real de sus 5 preguntas sin verificar por interacción).
- Las construcciones se probaron en `uparea` (3 formas geométricamente distintas: bloque, columnas, casillas dispersas). No se probó pintar una L/T concreta con toques en los demás tipos de superficie: comparten la misma rejilla `paintcell` (inspección de código).
- Longitudes: solo stepper/deslizador; no se probó teclado ni lector de pantalla en este objetivo.
- No se realizó un muestreo estadístico del banco (rango de `upQ` leído del código; unas 10 cargas por tipo en el recorrido).
- No se verificó la fidelidad visual de la figura dada frente a la fracción (p. ej. que el triángulo ocupe exactamente 2 casillas): inspección visual en captura únicamente.
- PDF: figuras T/L/triángulo/papiro contrastadas visualmente a 70 dpi; no se transcribieron las fichas completas.

## Limitaciones (Bloque 3, objetivo 4)
- Solo iPad/español. Cada caso de validación se probó en **una** carga (valores aleatorios); `−` en decimal con signo negativo no se probó en esta ronda; no se probó teclado ni lector de pantalla.
- Desafío del obj. 4: solo camino feliz (4/4 correctas). Progreso persistente y «Nueva ronda» no verificados.
- Adecuación curricular leída en el texto extraído (no visual); porcentajes y aproximación se valoraron como contenido secundario según ella.

## Pruebas pendientes del Bloque 3 (resumen)
- Desafío: obj. 1 (tercera pregunta −15/9 sin responder), obj. 2 y obj. 3 **no ejecutados**; obj. 4 sin errores.
- Móvil, PC e inglés; explorador de obj. 3 con N distintos en captura; muestreo estadístico de bancos; fichas completas del PDF.

## Trasladado
- *(Resuelto: los objetivos 3-4 del Espacio 2 se auditaron; ver arriba.)* Persiste: medir el tamaño de banco y la presencia de temas (criterio de variedad del profesor, B2-16; en B3-22 distinguir variedad numérica de conceptual/temática) y comprobar que cada exploración termina con síntesis (B2-19; el profesor admite exploraciones pequeñas integradas en «Aprende con Nova»).

# BLOQUE 4 — Más allá del cero (Espacio 3)
**Entorno:** Codespaces, Playwright + Chromium, `file://` con red, iPad 820×1180 táctil emulado, español, Videojuegos + Deportes, `localStorage` limpio por prueba. Respuestas correctas deducidas de la posición del marcador en el DOM o del enunciado; código abierto **después** y solo para causas. Referencias: adecuación MathBits A2-A3-A4 (texto, secciones de recta/densidad/valor absoluto) y MathBits «Números racionales» (recta, fichas 16-23). Criterios MYP, LOMLOE y PDF de fracciones no releídos (no pertenecen al objetivo 1).
**Espacio 3 (3 objetivos):** 1 Coloco racionales en la recta (`line`, `place`) · 2 Comparo y encuentro números intermedios (3 tipos) · 3 Distingo opuesto, valor absoluto y distancia (3 tipos). Los tres objetivos están auditados (sesiones sucesivas).

| Obj / elemento | Modos | iPad | Móvil | PC | Inglés | Estado | Hallazgos | Script |
|---|---|---|---|---|---|---|---|---|
| Pantalla del espacio y del objetivo 1 | lectura, capturas | ✓ | – | – | – | Cubierto | B4-05 | b4_o1_scan.py |
| 1 Aprender «Leer la recta» y «Colocar un racional» | lectura, 8 ejemplos resueltos por tipo | ✓ | – | – | – | Cubierto | B4-03 | b4_o1_scan.py, b4_o1_ejemplo.py |
| 1 Practicar «Leer la recta» | 12 cargas, 7 errores plausibles, formatos (punto, coma, equivalente, +), 2 pistas, solución | ✓ | – | – | – | Cubierto | B4-01…B4-04 | b4_o1_banco.py, b4_o1_leer.py |
| 1 Practicar «Colocar un racional» | 12 cargas, stepper (topes, +/−), 5 errores, formatos (decimal, equivalente, mixto), atajo de escribir el valor, pistas, solución | ✓ | – | – | – | Cubierto | B4-01…B4-05 | b4_o1_banco.py, b4_o1_colocar.py, b4_o1_desafio.py |
| 1 Desafío (3 preguntas) | un fallo deliberado + 2 aciertos; pantalla final | ✓ | – | – | – | **Parcial** (sin 3/3, sin «Nueva ronda», sin progreso/«Ya sé hacerlo») | B4-05 | b4_o1_desafio.py |
| 1 Exploración | no existe (0 «Explorar») | ✓ | – | – | – | Verificado ausencia | B4-03 | b4_o1_scan.py |
| 1 Causas en código | `def('line')`, `def('place')` | – | – | – | – | Cubierto en lo necesario (renderizado SVG y validación no leídos) | B4-01, B4-02 | – |
| 2 Pantalla y Aprender (3 tipos) | lectura, 3 ejemplos, 4 cargas por tipo, capturas | ✓ | – | – | – | Cubierto | B4-11 | b4_o2_scan.py |
| 2 Practicar «Densidad» | 11 respuestas incorrectas/válidas (extremos, ±10⁻⁶, ±1/100, no reducido, decimales, coma, denominador grande, formato), 2 pistas, solución | ✓ | – | – | – | Cubierto | B4-06, B4-09, B4-12 | b4_o2_densidad.py |
| 2 Practicar «Comparar» y «Ordenar» | 3 cargas por tipo, 1-2 respuestas, pistas, solución | ✓ | – | – | – | **Parcial** (sin errores uno a uno por tipo; distractores por código) | B4-07, B4-08, B4-09, B4-11 | b4_o2_comp_ord.py |
| 2 Exploración «¿Siempre hay otro número?» | recorrido completo una vez (P1 con respuesta ≠ media, P2, P3, pantalla final) + código | ✓ | – | – | – | Cubierto (un recorrido) | B4-10 | b4_o2_explorar.py |
| 2 Desafío (3 preguntas) | no ejecutado | – | – | – | – | **Pendiente** | – | – |
| 2 Causas en código | `compare`, `between`, `order`, `assess`, `exploreItems`; mecanismo `val=a[0]/a[1]` (coma flotante, sin tolerancia) contrastado con productos cruzados BigInt en 6,3 M respuestas: 0 discrepancias | – | – | – | – | Cubierto | B4-06…B4-10 | b4_o2_validador.js |
| 3 Pantalla y Aprender (3 tipos) | lectura, 3 ejemplos, 4 cargas por tipo, capturas | ✓ | – | – | – | Cubierto | B4-13…B4-15, B4-17 | b4_o3_scan.py |
| 3 Practicar «Opuesto» y «Valor absoluto» | errores (mantener signo, inverso, decimal, cambiar siempre el signo), pistas, solución | ✓ | – | – | – | **Parcial** (sin «mantener signo» en |a| con a<0) | B4-13, B4-16, B4-17 | b4_o3_errores.py |
| 3 Practicar «Distancia entre posiciones» | 5 errores (negativa, |b|−|a|, a+b, solo |b|, unidad), pistas, solución | ✓ | – | – | – | Cubierto | B4-14, B4-16, B4-17 | b4_o3_errores.py |
| 3 Desafío (3 preguntas) | un fallo deliberado + 2 aciertos; pantalla final | ✓ | – | – | – | **Parcial** (sin 3/3, «Nueva ronda», progreso, «Ya sé hacerlo») | B4-18 | b4_o3_desafio.py |
| 3 Exploración | no existe (0 «Explorar») | ✓ | – | – | – | Verificado ausencia | B4-15 | b4_o3_scan.py |
| 3 Causas en código | `def('opp'|'abs'|'dist')`, `assess`, `parseNum` | – | – | – | – | Cubierto | B4-13, B4-14 | – |

## Limitaciones (Bloque 4, objetivo 1)
- Solo iPad/español; sin teclado iOS, lector de pantalla ni zoom; arrastre real del marcador no probado (solo stepper y campo).
- Banco muestreado con 12 cargas por tipo y confirmado en el código (`d∈{2,3,4,5}`, `n∈[−2d,2d]`); no se leyó el `svg` de `visual()` ni el validador.
- Desafío: no se completó 3/3; progreso persistente y «Nueva ronda» no verificados.
- No se verificó la apariencia en móvil/PC ni en inglés.

## Limitaciones (Bloque 4, objetivo 2)
- Solo iPad/español. Exploración recorrida **una vez** (B4-10); Desafío **no ejecutado**. En «Comparar»/«Ordenar» no se probó cada error plausible (numeradores, denominadores, negativos invertidos, orden frente a distancia al cero): las opciones son 3 fijas y los distractores se infieren del código (B4-08, B4-09). Muestreo pequeño (3-4 cargas por tipo); el alcance del banco se deduce del generador.
- No verificados: teclado iOS, lector de pantalla, móvil/PC/inglés, progreso persistente.

## Limitaciones (Bloque 4, objetivo 3)
- Solo iPad/español; 4 cargas por tipo, resto por código. Desafío con un fallo y dos aciertos; no 3/3, sin «Nueva ronda», progreso ni «Ya sé hacerlo». No se probó «mantener el signo» en valor absoluto de un negativo ni distancia entre números del mismo signo (el generador no los produce). Sin teclado iOS, lector de pantalla, móvil/PC/inglés.

## Pendiente del Bloque 4 (el bloque se considera cerrado con cobertura razonable)
- Objetivo 1: Desafío 3/3, «Nueva ronda», progreso, arrastre del marcador. Objetivo 3: errores restantes de valor absoluto, «Nueva ronda», progreso.
- Del objetivo 2: Desafío, errores específicos de «Comparar»/«Ordenar», pares muy próximos y extremos distintos a los décimos (no generables hoy).
- Operaciones aditivas (suma/resta y consulta del explorador de equivalencias sin perder la respuesta) pertenecen al Espacio 4, no a este bloque.
- Pendientes heredados del Bloque 3 (Desafíos 1-3, móvil/PC/inglés, muestreo estadístico) siguen sin repetirse.

# BLOQUE 5 — Todo cambia (Espacio 4) · cerrado (obj. 1 profundo; 2-4 abreviado)
**Entorno:** Codespaces, Playwright + Chromium, `file://`, iPad 820×1180 táctil emulado, español, Videojuegos + Deportes, `localStorage` limpio por prueba. Respuestas correctas calculadas por el auditor desde el enunciado visible (`b5_common.py`: `opers`, `probar`); código abierto **después** y solo para causas (`opQ`, `feedback`, `signed`). Referencias: MathBits «Sumas y restas de números racionales» y adecuación A2-A3-A4 (consultadas con `pymupdf`, sin `pdftotext`).
**Espacio 4 (4 objetivos, 11 tipos):** 1 Comprendo los signos (`signadd`, `signsub`) · 2 Sumo y resto fracciones y decimales (`add`, `sub`, `decadd`) · 3 Quito paréntesis y elijo estrategias (`brackets`, `strategy`, `erroradd`; exploración «Deshacer un cambio») · 4 Resuelvo problemas de cambios (3 tipos). Objetivo 1 auditado en profundidad; objetivos 2-4 en auditoría abreviada (ver más abajo).

| Obj / elemento | Modos | iPad | Móvil | PC | Inglés | Estado | Hallazgos | Script |
|---|---|---|---|---|---|---|---|---|
| Espacio 4: pantalla, 4 objetivos, nº de tipos y exploraciones | lectura | ✓ | – | – | – | Cubierto (solo listado de 2-4) | – | b5_o1_scan.py |
| 1 Aprender ×2 (+ejemplo) | lectura, ejemplo desplegado, capturas | ✓ | – | – | – | Cubierto | B5-01, B5-04 | b5_o1_aprender.py, b5_o1_ejemplo.py |
| 1 Practicar `signadd`/`signsub` | 8 cargas por tipo; 9 errores plausibles en 2 cargas por tipo (num+num/den+den, a+|b|, signo del resultado, operación contraria, amplificar solo den., den. común sin transformar num., resta de num. y den.); equivalente ×2, decimal, vacío, texto; 2 pistas; solución | ✓ | – | – | – | Cubierto | B5-02…B5-05 | b5_o1_errores.py, b5_o1_heuristica.py, b5_o1_pistas.py |
| 1 Desafío (3 preguntas) | 3/3 acertando; pantalla final; estado del objetivo («Ya sé hacerlo») | ✓ | – | – | – | **Parcial** (sin fallo deliberado, «Prefiero practicar», «Nueva ronda») | B5-06 | b5_o1_desafio.py |
| 1 Exploración | no existe (0 «Explorar») | ✓ | – | – | – | Verificado ausencia | B5-01 | b5_o1_scan.py |
| 1 Banco (réplica del generador) | 200 000 casos por tipo: denominadores, signo, enteros, cero | – | – | – | – | Comprobado por réplica en Python (no ejecutado en la app) | B5-02 | b5_o1_banco.py |
| 1 Causas en código | `opQ`, `feedback` (rama `operands`), `def('signadd'|'signsub')`, `ratio`, `signed` | – | – | – | – | Cubierto | B5-02…B5-04 | – |
| **Regresión «Repasar fracciones equivalentes»** | conservar enunciado, respuesta parcial, pistas, intentos y estado; efecto en el reconocimiento del dominio | – | – | – | – | **Aplazada**: el botón no existe en este objetivo; probar en el objetivo 2 (`add`/`sub`) | – | – |

## Limitaciones (Bloque 5, objetivo 1)
- Solo iPad/español; 2 cargas por tipo para los errores (8 para el enunciado). No se probó el error en la pregunta final de Aprender (solo se leyó), el fallo deliberado del Desafío, «Prefiero practicar», «Nueva ronda» ni el progreso persistente. Sin teclado iOS, lector de pantalla, móvil/PC/inglés. La distribución del banco proviene de una réplica del generador (leído en el código), no de un muestreo masivo en la app.

## Pendiente del Bloque 5
- **(Resuelto; histórico) Objetivo 2:** `add`, `sub`, `decadd`; regresión prioritaria «Repasar fracciones equivalentes» (respuesta parcial → explorador → volver; efecto sobre el reconocimiento del dominio); errores de fracciones y decimales; representaciones.
- **(Resuelto; histórico) Objetivo 3:** `brackets`, `strategy`, `erroradd` y la exploración «Deshacer un cambio». **Objetivo 4:** `balance`, `missing`, `estimate` (contextos, estimación, plantillas por palabras clave).
- Pendiente heredado: Desafíos 1-3 de espacios anteriores, móvil/PC/inglés.

## Objetivos 2-4 (auditoría abreviada)
| Elemento | Modos | iPad | Estado | Hallazgos | Script |
|---|---|---|---|---|---|
| 2 `add`/`sub`/`decadd` | Aprender + ejemplo, 3 cargas de Practicar por tipo, código `opQ`/`commonDenominatorGuide` | ✓ | Cubierto (sin errores deliberados ni Desafío) | B5-08 | b5_o234_scan.py |
| 3 `brackets`/`strategy`/`erroradd` | Aprender + ejemplo, 3 cargas, generadores | ✓ | Cubierto (sin respuestas incorrectas) | B5-10 | b5_o234_scan.py |
| 4 `balance`/`missing`/`estimate` | Aprender + ejemplo, 3 cargas, `changeQ` | ✓ | Cubierto | B5-07, B5-10 | b5_o234_scan.py |
| **Regresión «Repasar fracciones equivalentes»** | respuesta parcial + pista + intento → explorador → volver | ✓ | **Ejecutada: conserva el estado**; manipulación y dominio por código | B5-09 | b5_regresion_repasar.py |
| Exploración «Deshacer un cambio» | solo código (`exploreItems(13)`) | – | Inspección; no ejecutada en pantalla | B5-11 | – |
| Desafíos 2-4, móvil, PC, inglés, teclado iOS | – | – | **No probado** | – | – |

# BLOQUES 6-7 — «Multiplica y transforma» y «El poder de los números» (abreviada)
**Entorno:** iPad 820×1180, es-ES, `file://`. Predomina inspección de código.
| Elemento | Método | Estado | Hallazgos |
|---|---|---|---|
| 24 generadores (obj. 15-20), validador `assess`/`parseNum` | [COD] lectura | Cubierto | B6-01…B6-04, B7-01…B7-04 |
| Muestra 300 generaciones por familia en la página | [INT] `scripts/b67_muestra.py` | 0 excepciones; frecuencia de base 1 | B7-01 |
| Exploraciones 16 (inversos) y 20 (potencias) | [COD] | No ejecutadas en pantalla | B6-05, B7-05 |
| Cobertura MathBits/currículo, adelantos 3.º ESO | [COD] | Sin adelantos; carencias anotadas | B6-01, B7-04 |
| Desafíos, Aprender, respuestas incorrectas, móvil/PC/inglés | – | **Pendiente** | – |

# Cierre histórico de los Bloques 6-7
Auditoría de contenidos matemáticos cerrada (Bloques 1-7). Pendientes heredados: Desafíos de espacios 2-7, ejecutar exploraciones 13/16/20, respuestas incorrectas en `erroradd`/`estimate`/familias 6-7, móvil/PC/inglés/teclado iOS, traducciones, progreso y accesibilidad general.


# BLOQUE 8 — Progreso, continuidad, repasos y recompensas
**Entorno:** ChatGPT, Node.js 22, ejecución del JS original con DOM mínimo y almacenamiento simulados; perfiles ficticios; sin conexión externa. Chromium/Playwright disponible pero navegación bloqueada (`ERR_BLOCKED_BY_ADMINISTRATOR`), tanto `file://` como origen sintético. Ninguna prueba B8 se presenta como interacción real de alumno. El HTML coincide exactamente con el hash auditado. Script reproducible: `node scripts/b8_estado.js racionalesMYP3.html`; resultados `resultados_b8.json`; segunda ejecución con la v1.6, `resultados_comparacion_v16.json`.

| Elemento | Método | Resultado / estado | Hallazgo |
|---|---|---|---|
| Estructura del guardado e importación | `validState`, `fresh`, `progress`, `pkm` con estados sintéticos | Dos estados inválidos aceptados y error posterior; no probado selector de archivos real | B8-01 |
| Actividades simultáneas y novedad | `start`, `check`, `go`, `evidence`, `item` | Mismo árbol generado y resuelto antes en práctica; luego contado como nuevo en desafío | B8-02 |
| Desafío global | `startGlobal`, `summary`, `evidence` con 18 ítems simulados como vistos y correctos | 18 ítems; logro global sí; 0 evidencias nuevas. Decisión pedagógica pendiente | B8-03 |
| Revisión de errores | `evidence` con nuevo acierto en `auto` tras error previo | Error eliminado y `reviewed` registrado; coherencia textual | B8-04 |
| Arranque con guardado corrupto | Reejecución del JS con almacenamiento simulado | Clave ilegible sobrescrita; aviso vacío | B8-05 |
| Dominio y asistencia | `evidence`, `mastered` | Asistencia registra práctica, no dominio; error posterior no quita dominio | positivo |
| Repaso espaciado | `dueSkills`, `startSpaced`, `evidence`, `go` | No debido el mismo día, debido tras >24h simuladas; `first` se conserva, sesión retomable | positivo; ciclo real pendiente |
| Recomendaciones de Nova, indicadores, logros | Lectura `home`, `studied`, `mastered`, `consolidated`, `achievements` | Inspección suficiente para diseño; B2 aporta evidencias reales previas | B1-07, B2-07, B2-19 |
| PKM | Comparación literal de las tres funciones con `racionales.html`; generación ficticia | Exactitud del generador confirmada respecto de esa referencia; determinismo y diferenciación; sin IDs reales ni canje | positivo |
| Potencias, base negativa con exponente par | `make('sameexp')`, `assess` | Rechaza base negativa equivalente | ampliación B7-01 |
| Temas, actividad pendiente sin empezar | `start`, cambio de prefs, reanudar; comparación v1.5/v1.6 | v1.5 conserva Anime; v1.6 cambia a Deportes | anticipación B9 |

**Pendiente para después de implementar:** recorridos de exportar/importar/cancelar/reiniciar, restauración tras recarga real, recuperación de guardado corrupto, cuota/escritura fallida, repaso completo (éxito/error, fechas, posponer y retomar), recompensas/PKM sin canje real, teclado y dispositivos físicos. No se han revisado exhaustivamente traducciones, representaciones, contextos ni accesibilidad en esta pasada. No repetir todos los desafíos de los bloques 1-7 antes de modificar los contenidos: concentrar pruebas de aceptación y regresión en la nueva versión.

# Continuación histórica tras B8
**Bloque 9:** auditoría abreviada de contextos, preferencias temáticas (reaprovechar v1.6), traducciones ES/EN y accesibilidad/coherencia. No iniciar una auditoría individual de cada pregunta. Después, Bloque 10: síntesis de causas comunes, priorización y plan de implementación. HTML auditado intacto; no se ha hecho commit ni push desde ChatGPT. Los documentos se entregan para incorporar al repositorio.


# BLOQUE 9 — Contextos, traducciones y accesibilidad
**Entorno:** Node.js v22, DOM/almacenamiento simulados, sin red ni navegación real. Se ejecuta JS original, no réplica de generadores. Base v1.5 con el hash auditado; v1.6 comparación puntual.

| Elemento | Método | Estado / resultado | ID |
|---|---|---|---|
| Sesión temática pendiente Anime→Deportes | `start`, `go`, cambio de preferencias en perfil ficticio | v1.5 conserva 5, v1.6 adapta a 7; otros modos y empezadas pendientes | B9-01 |
| Novedad independiente de contexto | `make`, `coreSig`, `item`, `evidence` con aleatoriedad controlada | Fortnite/Panem, misma ruta, 2 evidencias incorrectamente distintas en ambas versiones | B9-02 |
| Espacios internos en números | `parseNum`, `assess` con pregunta sintética | reproduce 1 3/5→13/5 y 1 2→12 | B9-03 |
| Alternativa de recta | HTML de `visual()` para dos marcadores dentro del rango | SVG distinto con mismo aria-label | B9-04; sin lector real |
| Ajustes visuales | estado serializable y clave separada | preferencia no incluida en JSON de progreso; importación real pendiente | B9-05 |
| Redacción | muestra de texto generado y lección/código | ejemplos concretos; revisión completa pendiente | B9-06 |
| Familias × mundos | 67×13, un caso por configuración, preguntas nuevas y directas | 871; 0 incompatibles, 0 campos principales sin par ES/EN; 34 familias temáticas | positivo; no exhaustivo |
| Opciones, referencias de imágenes | estructura `choices`, `correct`, `ART`, `artKeys` | sin duplicados/correspondencia de clave incorrecta ni cruce de mundo en muestra; no inspección visual ni web | positivo estructural |
| Idioma y borrador | cambio de idioma y render simulado, ítem con borrador/intento/pista | mismo ítem y estado | positivo |
| Accesibilidad y offline | lectura de marcado/CSS y contraste con hallazgos previos | parcial; sin teclado/lector/dispositivos físicos ni carga offline real | B1-02/09/12, B9-04 |

Reproducir: `node scripts/b9_contextos.js racionalesMYP3.html`. Los JSON recogen resultados, no asserts de éxito de una versión corregida. El muestreo no prueba corrección de todos los generadores; las etiquetas de tema no garantizan por sí solas que el contexto sea semánticamente adecuado.

# BLOQUE 10 — Síntesis y propuesta de implementación
Cerrado: `PLAN_IMPLEMENTACION.md`, `MATRIZ_PLAN.csv` y `PROMPT_CODEX_I1.md`. Se conserva historial B1–B9, 107 IDs. Cobertura de 21 objetivos por inspección y/o interacción de distinto alcance; no se han resuelto ni probado todos los ejercicios de la app. No hay nuevas pruebas B10.

# Continuación actual
Tras aprobación docente: I1 en rama nueva, guardado/identidad/parser/potencias/preferencias; pruebas de regresión dirigidas. Las pruebas pendientes en los bloques históricos se mantienen, se priorizarán en los paquetes de implementación correspondientes y la validación final I7. No repetir todos los Desafíos de la versión antigua. HTML base intacto.
