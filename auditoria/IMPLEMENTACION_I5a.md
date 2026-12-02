# I5a — Leer y construir posiciones

## Base y alcance

Base: 4271339 (I4d), confirmada idéntica a origin/implementacion-level-up antes de crear la rama. Se conservan las dos familias line y place y el objetivo 8; no se añade menú ni se inicia I5b. La rama de destino es implementacion-level-up.

## Cambios

- Recta configurable con dos referencias etiquetadas, entre cuatro y ocho intervalos visibles, posición exacta y seis categorías de escala (unit, negative, local, decimal, fraction, large). Los extremos visibles pueden extenderse más allá de las referencias. Las operaciones matemáticas se calculan con racionales; las coordenadas SVG solo sirven para representar.
- Lectura (read), valor de intervalo (step), diagnóstico de marcas/intervalos (diagnose) y colocación (place). Banco: 6305 filas para line y 4559 para place. Step y diagnose pueden compartir firma: estas cifras no equivalen a evidencias distintas.
- Colocación mediante zonas táctiles SVG y radio nativo con letras en orden. No hay campo para copiar la coordenada. Las etiquetas accesibles describen referencias y posiciones relativas sin adelantar la escala. La segunda pista destaca los intervalos conocidos. Las microlecciones comienzan por 0 y 1 y utilizan otro ejemplo.
- Doce mundos simulados y modo directo. La pregunta contextualizada explicita una magnitud y su referencia. ES/EN compartiendo los mismos datos.
- Dominio: lectura y colocación de nuevas estructuras, más una tercera pregunta con una categoría de escala diferente de las dos que acreditan lectura y colocación. Se empieza con unidad 0–1 y se buscan variantes frescas en otras escalas si se agota el grupo inicial. La práctica y ayudas no conceden evidencia autónoma. Leer y colocar exactamente el mismo punto en la misma recta comparten reserva de novedad; diagnóstico y cálculo del mismo intervalo también.
- Los perfiles antiguos se migran de forma prospectiva: se conserva el objetivo completado, y los aciertos parciales y borradores se mantienen en el historial sin convertir automáticamente los ejercicios antiguos en evidencia nueva de escala. Las antiguas preguntas de colocación todavía pueden completarse, pero no conceden otro acierto autónomo.
- Se preserva el bloque del generador PKM sin modificaciones y no se cambia el sistema de recompensas.

## Cobertura

B4-01–05: lectura y colocación, variedad de escalas, interpretación y feedback; se mantiene la accesibilidad de I2c y la compatibilidad con I4d. No se declaran resueltos los demás hallazgos B4–B5, correspondientes a I5b–f.

## Comprobaciones ejecutadas

- Sintaxis JavaScript compilada correctamente.
- Comparación literal del bloque PKM contra 4271339: idéntico.
- Ejecución de los cuerpos de las suites I2a–I4d (116 casos) y de i5a_logica.js (9 casos), utilizando V8 y un sustituto de node:test/assert/fs y el DOM simulado de las suites: 125 casos correctos, cero fallos. No se presenta esto como ejecución del runner Node real.
- La suite I5a recorre exhaustivamente las 10864 filas, con oráculo por productos cruzados; también genera 1040 muestras temáticas y comprueba dominio, ayudas, novedad cruzada, migración y validación de datos.
- Pendiente: suite completa de Node incluyendo I1 (16 casos), Playwright, capturas y revisión pedagógica independiente en Codespaces. No se afirma prueba física de Safari/iPad ni lector de pantalla.
- Incidencia preexistente: I4d en 4271339 obtuvo 132/132 lógica y PASS iPad; una ejecución móvil terminó por timeout al pulsar Continuar, antes de llegar al ordenador. Una ejecución anterior del mismo commit obtuvo PASS en los tres tamaños. En el nuevo script se ejecutan iPad y PC antes de móvil, se registran fallos por dispositivo y solo bloquean iPad/PC.

## Validación independiente

Desde la raíz, tras hacer checkout de chatgpt/i5a-recta:

    node --test auditoria/scripts/i*_logica.js
    .venv/bin/python auditoria/scripts/i5a_navegador.py

Capturas regenerables: auditoria/capturas/i5a. Se solicitan 14 capturas (objetivo, dos microlecciones, escalas, colocación, diagnóstico, feedback, ayudas, solución, desafío y dominio). No se incluyen imágenes no ejecutadas.

## Limitaciones y decisiones técnicas

Las seis categorías son una operacionalización de la transferencia aprobada, no seis nuevos objetivos. Las zonas táctiles y radio nativo son dos vías del mismo control. El cálculo de escala en un punto marcado se acepta en formato equivalente, sin exigir una representación específica. El banco es finito y las repeticiones son repaso, no nuevas evidencias. No se ha implementado lupa independiente: se generan tramos locales directamente con las referencias exactas y con pocas marcas. No se ha ejecutado Playwright aquí; cualquier incidencia visual pendiente debe revisarse antes del merge.


## Revisión pedagógica de capturas

Validación independiente de la primera entrega (b4ca078), aportada por el profesor: Node 141/141; Playwright PASS en iPad, PC y móvil. Se revisan las 14 capturas iPad. No son pruebas en dispositivos físicos.

La revisión detecta que los ejemplos iniciales podían usar 343/80 y -35/24, aunque la pregunta posterior era de escala 0–1. Se corrige el selector de ejemplos: referencias 0 y 1, tres o cuatro intervalos y punto interior en lectura/colocación, con preferencia por graduación distinta y firma independiente de la pregunta. Se conserva el borrador y se reserva la firma de ejemplos sustituidos. Se mantiene la exigencia del banco de práctica/desafío.

También se mantiene la notación decimal exacta en el cálculo cuando la recta usa decimales, se explica la conversión a fracción si el intervalo no tiene decimal exacto, se separan las operaciones de escala y posición, se representan las fracciones de la conclusión con MathML, y la solución gráfica resalta los intervalos y muestra el valor de uno. Se acorta el diagnóstico marcas/intervalos, se elimina el ejemplo numérico fijo del campo de respuesta y se suprime la repetición del mensaje de objetivo conseguido y la nota de formato innecesaria en el resumen de I5a. No se altera el banco, el esquema de dominio ni PKM.

Tres pruebas de regresión adicionales: ejemplos introductorios y conservación de borrador, coherencia decimal y gráfico de solución, resumen no redundante. Comprobación V8 con DOM simulado: 128 casos correctos (116 previos I2–I4d + 12 I5a), cero fallos; PKM idéntico. Pendiente nueva ejecución independiente de Node (144 casos esperados) y Playwright sobre la rama revisada. No fusionar hasta revisión.
