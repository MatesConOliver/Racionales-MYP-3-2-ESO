# F1a — Disponibilidad de ejercicios e identidad matemática

**Resultado para revisión.** Una partida que practicó las nueve cuadrículas de F1 puede conseguir Caminos, incluso tras fallar un nuevo intento. Resolver el cuarto término con base y factor 2/3 y calcular (2/3)⁴ producen una sola evidencia nueva entre los dos objetivos. El navegador comprobó tanto la secuencia I7a → I7c como la inversa. [Pruebas](F1a_PRUEBAS.md)

## Procedencia

La rama `chatgpt/f1a-dominio-novedad` parte directamente del `main` auditado, `6d7f459958c2aee7f9f968bd27e1e44efa5ad07c`. El HTML de partida tenía SHA-256 `c12422c9b4936a907b37d5fd157e8d7f158727b13e511269d4330f33978c2094`. Los antecedentes, la matriz histórica y las reproducciones proceden del [commit F1](https://github.com/MatesConOliver/Racionales-MYP-3-2-ESO/tree/e4ef42eeb651a1d77445ff1730d9b06396de7d95/auditoria/final). Se consultaron el plan, las decisiones, los hallazgos e I3d, I7a e I7c. El identificador de esta revisión es el commit del enlace de entrega.

## Ajustes de la revisión final

**R1 · Signos y potencias.** Al resolver la comparación con base 2/3 y exponente 4, la explicación da 16/81 para (−2/3)⁴ y −16/81 para −(2/3)⁴. La segunda igualdad permite deducir también el valor de (2/3)⁴. `powerIdentity()` incluye ahora ambas bases en las exposiciones de esa solución. `sawPower()` las consulta cuando el ejercicio está resuelto o se muestra como ejemplo. El enunciado, un borrador y las dos pistas sobre signos dejan disponible el cálculo. En el orden inverso, calcular (2/3)⁴ deja pendiente la demanda de interpretar los paréntesis. [Pruebas de los dos órdenes](F1a_PRUEBAS.md)

**R2 · Selección de destrezas pendientes.** En los desafíos locales de conversión, opuesto y distancia, operaciones con signos, suma y resta de racionales, división, problemas de fracciones y los tres objetivos de potencias y raíces, el selector recorre las destrezas pendientes en su orden curricular. Si encuentra un ejercicio ya visto, intenta la recuperación existente de su familia y, si sigue sin haber candidato, pasa a la siguiente destreza. Se detiene al reunir tres destrezas con ejercicio inédito o al terminar la lista. Si solo encuentra una o dos, ofrece esas oportunidades. Si termina sin ninguna, muestra el aviso de agotamiento. La selección usa los bancos, filtros de dificultad y condiciones de crédito de F1a.

## Caminos y agotamiento

El banco contiene **19 pares de desplazamientos**. Nueve se usan para la práctica ordinaria y diez quedan disponibles para acreditación fuera de esa práctica. Se admiten entre dos y ocho pasos por eje, con un máximo de treinta casillas. Una rotación mantiene la identidad. El tamaño más alargado es 8 × 3 y el mayor número de caminos es 462, en 6 × 5. Las celdas de anotación mantienen la altura táctil de 44 px y los resultados caben en el control existente. El alumnado sigue sumando llegadas desde la izquierda y desde abajo. La tabla resuelta también expone los recuentos en sus cruces interiores.

El selector mantiene el primer ejercicio temático cuando es admisible. Al encontrarlo ocupado, recorre las dimensiones y favorece los desplazamientos pequeños antes de mostrar una tabla que contenga sus soluciones. Cada fallo en un desafío puede consumir una identidad. Una respuesta correcta que llega después de practicar un cálculo equivalente sigue siendo válida para repasar.

## Selección y recuperación

Las firmas guardadas siguen siendo legibles por el historial. La aplicación calcula al seleccionar y al registrar qué identidades se han visto. La selección también consulta las preguntas pendientes para evitar solapamientos. Se consultan ejemplos vigentes y retirados, sesiones y registros de los laboratorios. Para aprender, se usa un subconjunto del banco. Los diez bancos de conteo separan estructuras concretas. Otros bancos separan una fracción determinista de las claves normalizadas o utilizan bases concretas en potencias. Las funciones de desafío, repaso y sustitución por tema seleccionan en el conjunto adecuado a su modalidad.

Las rondas que exigen modalidades concretas filtran por la destreza pendiente. Por ejemplo, la predicción de un patrón necesita otra base apta para predecir, y la reconstrucción que exige subdividir necesita otra transformación fraccionaria. El generador puede recorrer las filas de un banco, intentar la versión directa de una pregunta temática o consultar un catálogo acotado de recuperación para familias aleatorias. Una ronda local que carece de preguntas nuevas para avanzar informa al alumno y remite al profesor. El aviso describe esa búsqueda. Los bancos aleatorios grandes pueden contener otras variantes fuera de la búsqueda realizada.

**Límite docente.** Esta estrategia protege frente a la práctica ordinaria intensiva. Ningún banco finito cubre infinitos fallos en desafíos o repasos acreditables. El historial previo, las reservas simultáneas y las soluciones que revelan varias operaciones pueden reducir el saldo inicial. Diez cuadrículas protegidas tampoco equivalen a diez intentos garantizados. Si se agotan las tareas de la misma destreza y dificultad, se propone que el profesor revise un nuevo lote o valore una tarea equivalente con evidencia externa. Cualquier ampliación de las condiciones de acreditación requiere su aprobación. [Matriz de las 67 familias](F1a_BANCOS.csv)

## Identidad de tarea y exposición

La clave para un cálculo exacto de potencia incluye la base racional reducida y el exponente. Por ejemplo, 0,5⁴ y (2/4)⁴ comparten cálculo. (1/4)² también da 1/16, pero parte de otra operación. La selección considera la demanda de la pregunta y las operaciones visibles en una solución. Una predicción y un cálculo admiten crédito independiente si la información mostrada hasta ese momento permite resolver la segunda tarea de forma autónoma. La tabla resuelta de una predicción con base 2/3 expone el cuadrado y el cubo. El cuarto término sigue disponible si no se ha mostrado en otra actividad.

También se identifican el producto de dos o tres factores iguales y las potencias numéricas mostradas durante la verificación de una propiedad. Se mantiene la demanda de elegir una propiedad, comparar signos o interpretar el comportamiento. En conteo se confirmó otra colisión entre calcular parejas únicas y calcular saludos para el mismo tamaño de grupo. La modalidad de ida y vuelta sigue requiriendo un recuento distinto.

Queda para decisión docente si comparar cantidades en un problema de reparto debe equivaler siempre a realizar su división aislada, o si una tarea contextual con fracciones como operadores acredita exactamente la multiplicación formal. El resultado numérico común por sí solo resulta insuficiente para decidir esas equivalencias.

## Compatibilidad y alcance

El registro de nuevas evidencias reevalúa la novedad antes de añadir la firma. Los créditos históricos, incluidos los duplicados, permanecen en sus arrays originales. La rama conserva el generador PKM y las reglas de puntuación y dominio. Los recorridos comprueban sesiones abiertas, cambio de tema e idioma, respaldo, importación y migración. F1-03, F1-04 y F1-05 siguen asignados a sus paquetes posteriores.

La matriz enumera firmas o clases operativas según el generador. Contiene 105 filas para 67 familias. Varias filas describen aspectos solapados, como lectura y transferencia sobre esa misma lectura. En 38 familias se enumeraron los bancos descritos. En las otras 29 se publican mínimos observados en una muestra reproducible. Las cifras de reserva son las candidatas antes de descontar el historial individual, las relaciones entre modalidades y las preguntas de otras sesiones.
