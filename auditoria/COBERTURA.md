# COBERTURA — Bloque 1 (primera entrada → primer objetivo recomendado)

**Fecha:** 30/11/2026 · **Archivo auditado:** `racionalesMYP3.html` (copia en `/mnt/project/`)
**Entorno:** Playwright + Chromium 157 headless; móvil 390×844 (táctil emulado, 2×) y escritorio 1280×800; `file://` **sin red**; locale es-ES.
**Instrucciones de auditoría:** el documento no estaba disponible (ver aviso en HALLAZGOS.md). Formato provisional.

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

## Limitaciones
- **Sin red:** no se vieron las imágenes externas (solo el icono de reserva); no se probó el comportamiento de carga.
- **Táctil emulado:** no se probó un gesto de deslizar real (afecta a B1-02) ni un dispositivo físico.
- **Sin lector de pantalla** ni zoom del sistema; la letra grande no se probó.
- **Perspectiva no totalmente ingenua:** el código fuente del HTML estaba ya en el contexto de la conversación. Se evitó usar las soluciones internas, no se invocó `window.__levelup` y los hallazgos de contenido (p. ej. B1-03) se confirmaron **con cargas repetidas**, no leyendo el código.
- **Contenido aleatorio:** cada carga genera ejercicios distintos; los hallazgos se apoyan en varias cargas, no en una sola.
- **No se resolvió ningún ejercicio** en este bloque.
- **Instrucciones de auditoría ausentes:** pendiente de reenviar el documento para alinear formato y escala.

## Punto exacto desde el que continuar
**Inicio del Bloque 2:** pantalla de la microlección «Árbol de elecciones» (Home → «Aprender con Nova»), con la pregunta aún **sin responder**.
1. Estado de partida: `localStorage` limpio; mundos elegidos en la prueba principal: **Pokémon + Videojuegos** (si se quiere reproducir; los ejercicios son aleatorios).
2. Primera acción pendiente: abrir «Ver un ejemplo resuelto diferente».
3. Después: resolver la pregunta como alumno (contando en el diagrama, sin usar código), probar «Comprobar» con respuestas vacía/incorrecta/correcta, pedir pistas, leer el feedback y comprobar si el contador de progreso se mueve.
4. Pendiente de bloques posteriores: Pokemáticos, Reiniciar/Exportar/Importar, Desafío global, Repasar, Espacios 2-6, teclado/lector de pantalla, red real.
5. Scripts de apoyo en `audit_scripts/` (Playwright): `s2.py`–`s3.py` llevan a la lección; `s4.py` repite las sondas de B1-01/03/04; `s5.py` mide accesibilidad básica.
