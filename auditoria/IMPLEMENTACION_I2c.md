# Implementación I2c · Accesibilidad común y DUA

Fecha: 1 de diciembre de 2026. Base: fusión I2b `7d06b0fe0d51688763aba7be206d2f582c2fd660`. Revisión final probada: `4ee3178`. HTML blob `329857e34fcf0098ce409e519eb0075f7c2b34d2`.

## Cambios
- Foco de navegación en el encabezado de pantalla (en Inicio, región principal), título de documento localizado y enlace para saltar al contenido sin crear una entrada en el historial.
- Foco en feedback y pistas solicitadas, avisos de acciones, asociación de preguntas con controles, retirada del feedback obsoleto al editar, indicación de formato no interpretable.
- Teclados de entrada adaptados a recuento y porcentajes, nombres accesibles de teclas y botones de ajuste; se mantiene el parser de I1 y el reconocimiento de respuestas equivalentes.
- Descripción localizada de rectas mediante subdivisiones, número de marcas y dirección desde cero, sin expresar directamente la fracción resuelta; descripciones de barras de fracciones.
- Casillas de construcción con objetivos táctiles ampliados, controles alternativos al dibujo, foco conservado tras seleccionar, modo letra grande ampliado.
- Aviso de desplazamiento horizontal del árbol. Tras revisar cuatro capturas de iPad, se retiró el límite vertical del contenedor para permitir ver todas las ramas mediante el desplazamiento normal de la página. Se corrigió la redacción de reconstrucción de unidad en ambos idiomas, también al presentar borradores históricos.
- No se han alterado los umbrales de dominio, los generadores, el esquema de guardado ni el generador Pokemáticos.

## Evidencia final (ejecutada por el profesor en Codespaces)
Sobre `4ee3178`:
- `node --test auditoria/scripts/i*_logica.js`: 29/29 pruebas (16 I1, una agrupada I2a con cinco comprobaciones, ocho I2b, cuatro I2c).
- `for f in auditoria/scripts/i*_navegador.py; do .venv/bin/python "$f" || break; done`: 21/21 recorridos (12 I1, 3 I2a, 3 I2b, 3 I2c). Chromium 159.0.8154.6.
- I2c: iPad emulado, móvil y escritorio. Teclado, foco, avisos, recta, piezas, entradas, letra grande, ausencia de desbordamiento horizontal de página en capturas comprobadas, árbol sin recorte vertical e instrucciones de unidad.
- Se revisaron cuatro capturas anteriores a las dos correcciones finales. Las nuevas comprobaciones de navegador pasaron; las capturas finales no se han inspeccionado visualmente aquí.
- La comprobación de identidad de 67 familias × 13 mundos × 3 muestras y seis exploraciones, migraciones históricas, dominio y PKM ha vuelto a pasar en la regresión completa.

## Trazabilidad y límites
B1-12: mejoras de navegación y foco probadas en Chromium. B1-02: retirado recorte vertical e incorporado aviso lateral; rediseño matemático/visual del árbol pendiente en I3. B1-03/B2-05: controles de recuento y mensajes de formato adaptados; revisar en I3 los nuevos formatos. B9-04: descripción de recta mejorada; ampliar al incorporar nuevos rangos en I5. B9-06 y otros hallazgos específicos: no declarar cerrados globalmente. El piloto I2b sigue limitado a equiv; no se han implementado las demás microlecciones ni la secuencia de predicción y síntesis de todas las exploraciones.
- No se ha probado Safari/WebKit, iPad físico, lector de pantalla real ni se certifica cumplimiento WCAG. Las pruebas automatizadas de foco y etiquetas no sustituyen esa revisión.
- El documento DUA original no se localizó en la búsqueda; se siguieron las instrucciones del proyecto y el plan auditado.
- No se han desplegado cambios. La rama de destino de esta PR es exclusivamente implementacion-level-up.

## Continuación
I3: Conteo. Revisar material curricular y hallazgos B1/B2 antes de implementar; proponer actividades de recuento con representaciones que no revelen las respuestas, estrategias, contextos y razonamiento. Conservar las pruebas anteriores.
