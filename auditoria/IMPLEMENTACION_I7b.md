# I7b — Aplico propiedades de las potencias

## Alcance aprobado
Propuestas a–g aprobadas sin cambios. Atiende B7-03 y la ausencia de explicación guiada de propiedades de B7-05; conserva B7-01 (I1). I7c se reserva para patrones y raíces.

- Seis familias originales: samebase, samebasediv, powerpower, sameexp, sameexpdiv y powererror. Modalidades de transformación directa, huecos, comprobación numérica, expansión de productos y cocientes, elección de propiedad y juicio de igualdades.
- Cinco modelos: reunir factores, cancelar, repetir grupos, agrupar productos y agrupar cocientes. Microlección con ejemplo numérico independiente, representación de factores, explicación y regla general simbólica. Dos pistas graduadas, la segunda con paso intermedio cuando procede. No se muestra la solución en el desafío antes de responder.
- Bases racionales positivas y negativas, enteros, fracciones, decimales exactos. Exponentes originales enteros positivos; cociente de igual base con exponente resultante no negativo. Sin exponentes negativos/fraccionarios ni notación científica.
- No se generan divisiones por cero. Se excluyen bases 0, 1 y −1 de ejercicios de exponente desconocido por su ambigüedad. Para operar bases de igual exponente se exige base positiva si ambas originales lo son; si hay signos negativos, se pide explícitamente operar las bases con sus signos. En huecos de base se usan bases positivas. La elección de una única propiedad no mezcla igualdad simultánea de base y exponente.
- Juicios verdaderos y falsos y elección de que ninguna regla se aplica directamente. Se excluyen igualdades falsas que por coincidencia numérica serían verdaderas, y distractores equivalentes. Comparación de exponentes sin calcular potencias enormes de distractores. Comprobaciones numéricas de tamaño limitado.
- Contextualización en diseño (mosaico), música (duplicación de audio), animación/redes, videojuegos (cubo macizo), manga y ciencia (simulación de duplicación); las demás modalidades y mundos recurren a la forma simbólica cuando procede.
- Seis destrezas, en dos rondas de tres o solo las pendientes. El desafío selecciona transformación, huecos, expansión o elección de propiedad: los juicios sí/no y la comprobación numérica se reservan al aprendizaje y no acreditan nueva destreza autónoma. La evidencia sigue exigiendo respuesta nueva, primera tentativa y sin ayudas. Se conservan las evidencias históricas de las seis familias.
- Novedad independiente de idioma, tema, notación, modalidad y permutación de factores cuando corresponde; comparación cruzada con diagnóstico. Conservación de borradores y sesiones históricas. No se modifica PKM. Se adapta la comprobación histórica de I1 de base positiva para incluir el nuevo requisito explícito de base con signo, sin eliminar los casos de borradores antiguos.

## Validación
- 12/12 pruebas específicas superadas en entorno JS y DOM simulados; oráculo independiente de productos cruzados con BigInt sobre más de 3000 estructuras admitidas, distractores y juicios.
- Regresión inmediata en el mismo entorno: I6a 11/11, I6b 12/12, I6c 13/13, I7a 10/10; total junto con I7b 58/58.
- Preparado el recorrido Playwright en iPad (820×1180), PC y móvil, con 16 capturas iPad. Comprueba microlección, feedback, pistas, todas las propiedades, aplicación inversa, condición de signo, exponente cero, contraste y juicio de igualdad, elección de propiedad, contexto, guardado/exportación/importación e itinerario de dos rondas.
- Node real en Codespaces: 287/287 pruebas superadas, sin fallos ni omisiones. Primera ejecución de Playwright: los tres dispositivos se detienen en la comprobación inicial por discrepancia en el orden esperado de las seis destrezas; las seis etiquetas reales son correctas. Se corrige únicamente el orden de la expectativa de Playwright, sin modificar HTML. Pendiente repetir Playwright y revisar las capturas. No se ha fusionado.

## I7b-R1 — Validación real y ajustes visuales
- Segunda ejecución de navegador sobre 7242b63: PASS iPad, PC y móvil, 16/16 capturas iPad revisadas. Regresión Node anterior 287/287 sobre el mismo HTML.
- Reunir factores conserva los dos colores; cancelar factores marca cada factor con una línea diagonal sin tachar los operadores. Se explicita que el denominador queda en 1, y en cancelación completa se enlaza la potencia de exponente cero con el valor 1.
- 13/13 pruebas específicas I7b superadas en entorno JS y DOM simulados tras R1. Se actualizan las aserciones visuales de Playwright. Pendiente nueva ejecución de Node y navegador real (288 pruebas esperadas), y revisión de capturas 03–05. No se modifican generadores, firmas, dominio ni PKM en R1.
