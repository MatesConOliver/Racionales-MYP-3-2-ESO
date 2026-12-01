# COBERTURA — Auditoría de «Level Up: Números racionales»

**Archivo auditado:** `racionalesMYP3.html` (sin modificar; blob Git `0c2de043…`). **Marco:** `AUDITORIA_Level_Up_2ESO.md` (ya disponible). Cada bloque indica su propio entorno; las limitaciones de un bloque no se extrapolan a los demás.
**Bloques:** 1 (primera entrada → primer objetivo) cerrado · 2 (Conteo) cerrado con cobertura razonable · 3 (Espacio 2) **en curso: objetivo 1 auditado**, objetivos 2-4 pendientes · 4+ pendientes.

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
| 1 Desafío | 2 de 3 preguntas respondidas | ✓ | – | – | – | **Parcial** (tercera pregunta, −15/9, no respondida; resumen final y progreso no vistos) | B3-04 | b3_o1_desafio.py |
| 1 Causas en código | `def('equiv')`, `def('reduce')`, `feedback()`, `assess()`, `labData()`, `eqSamples` | – | – | – | – | Cubierto en lo necesario | ampliaciones | – |
| 2, 3, 4 | – | – | – | – | – | **No iniciados** | – | – |

## Limitaciones (Bloque 3, objetivo 1)
- Solo iPad emulado y español (decisión de la petición); móvil, PC e inglés pendientes (afecta al explorador y a la barra con muchas partes).
- Desafío: no se completó, no se verificó el progreso («Ya sé hacerlo») ni «Nueva ronda» (mecanismo ya visto en B2).
- Negativos: se probó la convención de signo en −9/3 (`3/−1`, `−3.0`); no se encontró en 40 cargas un caso con entero negativo para verificar «−3» sin «/1», ni una mezcla de signo con resultado no entero.
- No se probó volver al explorador desde suma/resta a medias (regresión 2 del marco): corresponde al Obj. de suma/resta del Bloque 4.
- «Significado fracción» no consultado en profundidad (sin OCR); las comprobaciones sobre unidad/papiro quedan para los objetivos 2-3.
- Tamaño del banco extraído del código (`ri()` rangos), no de un muestreo exhaustivo.

## Trasladado
- Objetivos 2-4 del Espacio 2 (significado, unidad, reconstrucción, up and down, conversiones): especialmente **aceptación de construcciones distintas, impropias, longitud vs. área, fracción de referencia**.
- Medir el tamaño de banco y la presencia de temas en cada familia (criterio de variedad del profesor, B2-16).
- Comprobar que cada exploración del espacio termina con síntesis (B2-19).

# Punto exacto desde el que continuar
Bloque 3, **objetivo 2** «Entiendo qué representa una fracción» (Home → Entrar al Espacio 2 → Abrir n.º 2). El objetivo 1 está auditado (B3-01…B3-05). Estado de partida: `localStorage` limpio; `auditoria/scripts/b3_common.py` ofrece `obj2(s, n)` (n = 0..3) sobre `b2_common.home()`. Ningún cambio implementado en el HTML.
