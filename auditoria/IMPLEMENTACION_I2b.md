# Implementación I2b · Motor pedagógico común y piloto de amplificación

Fecha: 1 de diciembre de 2026. Base: fusión I2a `d1c5d04bd4ac2abe40598830895ae96c6789bcb8`. Revisión funcional final `363bdde`; HTML blob `897db1ffe16c827b8ce288295897909622e011d2`.

## Alcance
- Registro de contenidos pedagógicos por familia y funciones comunes para presentar ejemplos, soluciones, ayudas y feedback.
- Piloto exclusivo `equiv`: Amplificar fracciones. Se conservan los 67 generadores en conjunto y los restantes 66 contenidos pedagógicos mantienen su funcionamiento anterior.
- Ejemplo resuelto visible e independiente de la pregunta de comprensión; reserva de ambas posiciones de la incógnita para el ejemplo y la pregunta de la microlección. No se sustituye el sistema general de identidad matemática de I1.
- Feedback calculado a partir de los datos de la pregunta. Ante varios errores plausibles, orientación no atributiva. Dos pistas graduadas y solución por pasos. En Desafío no se ofrecen pistas sin pasar a práctica.
- Nueva variante de refuerzo tras solución o error; se conservan borradores, intentos, ayudas y reglas de dominio. No se altera el esquema de guardado ni el generador Pokemáticos.
- Tras revisar cuatro capturas de iPad, se compactaron las barras, se colocó el feedback antes de la solución visual, se explicitó el error, se distinguió la solución consultada con fondo lila y se dio prioridad a Probar otra pregunta. Otras opciones agrupadas. Las barras tienen descripción accesible con partes coloreadas y totales.

## Evidencias
Pruebas ejecutadas por el profesor en Codespaces sobre la revisión inicial `990a38f`:
- `node --test auditoria/scripts/i1_logica.js auditoria/scripts/i2a_logica.js auditoria/scripts/i2b_logica.js`: 24/24 pruebas (16 de I1, una agrupada I2a, siete I2b).
- `i1_navegador.py`: 12/12, iPad emulado y escritorio.
- `i2a_navegador.py`: 3/3.
- `i2b_navegador.py`: 3/3.
- Chromium 159.0.8154.6. Las pruebas I2b comprueban 90 combinaciones del generador, independencia, feedback ES/EN, pistas, solución, refuerzo, conservación de datos y autonomía.

Tras revisión visual, versión `363bdde`:
- `node --test auditoria/scripts/i2b_logica.js`: 8/8 (incluye las 90 variantes y el nuevo caso de orden de feedback).
- `.venv/bin/python auditoria/scripts/i2b_navegador.py`: 3/3 (iPad emulado, móvil y escritorio), con comprobaciones añadidas de presentación, jerarquía de acciones y solución consultada.
- Revisadas las dos capturas finales de microlección y solución: barras alineadas, comparables, proporciones correctas, feedback antes del dibujo, reintento visible y opciones secundarias agrupadas.

## Límites y continuidad
- La regresión completa I1/I2a pasó antes de las correcciones visuales finales; tras ellas se repitió la batería I2b, no toda la regresión. Repetir las baterías completas en I2c.
- No se ha comprobado Safari/WebKit, iPad físico ni lector de pantalla. La revisión accesible integral corresponde a I2c.
- El ejemplo y las ayudas del piloto son matemáticos directos. La variedad contextualizada se abordará en los paquetes de contenido I3–I7; no declarar cerrados los hallazgos pedagógicos de las restantes familias.
- La reserva de ambas incógnitas se aplica a las preguntas de la microlección piloto; la revisión de equivalencias entre variantes en otros recorridos sigue siendo parte del control de novedad de los paquetes de contenido.
- No desplegar. Fusionar solo en `implementacion-level-up` tras revisión docente.
