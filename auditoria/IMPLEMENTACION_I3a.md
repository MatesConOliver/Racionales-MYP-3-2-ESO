# Implementación I3a · Organizo las posibilidades

Fecha: 1 de diciembre de 2026. Base: fusión I2c `d7b2579e6d3f0c6f3a569bd6208573dcd837f5b0`. Revisión final probada: `32604cc`. HTML blob: `5e6b7365a5f24ec8dab94c44b776f5a8ddaff098`.

## Alcance aprobado
Tres familias: tree, restrict, method. Se mantienen los cuatro objetivos de Conteo y las 67 familias globales. Referencias: menú docente de Conteo MYP3, criterio MYP3, plan de implementación y auditoría B1/B2.
- 18 estructuras de árbol sin restricciones, 30 con restricciones y 96 de selección de estrategia (cuatro tipos de planteamiento con variantes numéricas). Total 144 estructuras × 13 modos temáticos = 1872 combinaciones verificadas por las pruebas del banco; no se consideran nuevos aciertos por el mero cambio de contexto.
- Datos separados en categorías; ramas incompletas en práctica y microlección, comprobación de elecciones y total. Una o dos incompatibilidades según tamaño. Solución explicada por grupos y árbol completo desplegable.
- Elección entre tabla, árbol, suma y producto con opciones que incorporan una razón. No se evalúa automáticamente la calidad de una explicación abierta.
- Microlecciones con ejemplos independientes, feedback específico prudente ante errores plausibles, dos pistas y solución. 
- Desafío sin árbol ya construido. Organizador textual vacío opcional, guardado por pregunta, no penaliza dominio. El cuaderno es alternativa para dibujar tablas o árboles; no se ha implementado un editor gráfico.
- Se preservan firmas históricas cuando coinciden los datos y el comportamiento de los borradores antiguos. Se amplió el fixture de agotamiento I1 al nuevo banco de árboles; no se redujo el criterio de la prueba.
- Tras revisión de cinco capturas iniciales: ejemplo resuelto plegable (abierto inicialmente, plegado tras comprobar), tabla real de parejas para el ejemplo correspondiente y otras representaciones en ejemplos adecuados, posiciones de huecos variables con gapLayout para preguntas nuevas, indicación explícita de contar continuaciones no dibujadas y aclaración del organizador. Se preserva el layout de los borradores previos al ajuste.

## Evidencias
Ejecutadas por el profesor en Codespaces:
- Revisión inicial `55d8f11`: 36/36 pruebas de lógica y 24/24 recorridos Chromium (12 I1, 3 I2a, 3 I2b, 3 I2c, 3 I3a). Cinco capturas iPad revisadas.
- Revisión final `32604cc`: `node --test auditoria/scripts/i*_logica.js` 38/38, incluidas 9 pruebas específicas I3a; `.venv/bin/python auditoria/scripts/i3a_navegador.py` 3/3 (iPad emulado, móvil, escritorio).
- La prueba final incluye tabla visible con seis parejas, ejemplo plegable, ramas variables sin cambiar firma ni layout anterior, novedad, guardado, restricciones, método y dominio. Captura final ipad_05_metodo revisada favorablemente.
- No se han repetido los otros 21 recorridos de navegador después de los últimos ajustes; repetir la regresión completa durante I3b.

## Trazabilidad y límites
Se avanza sobre B1-02/03, B2-01 a B2-19 en lo relativo a árboles, restricciones, métodos y suma frente a producto. No declarar cerrados todos los hallazgos de B2: códigos, parejas, divisores, rectángulos, rutas y patrón de saludos corresponden a I3b–I3d. Los árboles grandes requieren desplazamiento; las representaciones son accesibles mediante controles de selección y descripción textual, pero siguen pendientes Safari/WebKit, iPad físico y lectores de pantalla reales. Solo se inspeccionó la captura final de método después de los ajustes; no todas las capturas finales. La prueba de generación no equivale a una revisión lingüística manual de las 1872 combinaciones.
No se modifican los umbrales de dominio ni Pokemáticos. No desplegar. Fusionar únicamente en implementacion-level-up.

## Siguiente
I3b · Cuento sin repetir: códigos, parejas y encuentros. Mantener el aprendizaje basado en ejemplos, error y estrategias, con atención a orden, repetición, ida y vuelta y peor caso. Revisar menú docente y auditoría antes de editar.
