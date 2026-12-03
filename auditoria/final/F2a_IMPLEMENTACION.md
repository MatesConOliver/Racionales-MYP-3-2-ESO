# F2a · Implementación de los ajustes pedagógicos finales

Las nueve propuestas aprobadas y la errata del sensor están implementadas en `racionalesMYP3.html`. La revisión se entrega en `chatgpt/f2a-ajustes-finales`. La aplicación sigue siendo un único HTML autocontenido. [Decisiones docentes](../DECISIONES_APROBADAS.md) · [Matriz de cobertura](F2a_COBERTURA.csv) · [Pruebas y reproducción](F2a_PRUEBAS.md)

| Referencia | Identidad verificada |
| --- | --- |
| Base de implementación | `main` remoto, `2cd586e4d5c1470574177a97de6990c7a263c9ad` |
| F1b presente en la base | `12ab29f3af6dc4fe1e31e909aa4c2971953de17f`, comprobado por ascendencia |
| Auditoría F2 de referencia | Rama `auditoria/f2-simplicidad`, commit `95671d1d8ea8cdaae2619712e6553e219cb896c9` |
| SHA-256 del HTML de partida | `3d74db42e9f9a0d1edf5198f3820492c5a929a125bfbbd3f5016e395d5d47580` |
| Commit de aplicación y pruebas focalizadas | `4137afd240bad87809e5d7edd369f759001ff51e` |
| SHA-256 del HTML de entrega | `61d0c0eb46f4367bec63665a22e144a4c68de9dbdfddb82c1cc1261ec86f25b8` |

## División y partidas históricas

En el caso 4/3 ÷ 17/3 = 3/4 × (3/17), la pregunta es «¿Qué fracciones ha invertido al pasar a la multiplicación?». La opción «Las dos fracciones» describe la actuación. Si solo se invirtió la primera, corresponde «Solo el dividendo». «Solo el divisor» describe el procedimiento correcto para reescribir la división. Las tres opciones responden a la misma pregunta. La explicación posterior desarrolla el cociente manteniendo el dividendo.

El validador reconoce el conjunto bilingüe histórico completo, con su orden esperado y su clave correcta, además del conjunto actual. Esta compatibilidad se limita a `diverror/invert` y `diverror/both`. Antes de actualizar un borrador se valida la partida. Se conservan el enunciado matemático, los operandos, la firma y los registros. La actualización alcanza las sesiones de trabajo y los elementos pendientes y ejemplos de las microlecciones.

| Estado al abrir una partida anterior | Qué ve el alumno |
| --- | --- |
| Pregunta pendiente sin selección | Mismos datos, consigna y opciones nuevas. |
| Seleccionó «Ha invertido las dos fracciones» | «Las dos fracciones» sigue marcada. El traslado busca la etiqueta con ese significado. |
| Seleccionó «Ha invertido el dividendo» o «El procedimiento es correcto» | Se le pide que elija de nuevo. La primera etiqueta también podía incluir una inversión de ambas fracciones y la segunda expresaba un juicio sobre el método. Nova conserva el ejercicio como iniciado aunque ahora el campo esté vacío. |
| Falló y tiene un reintento | Puede responder a la consigna aclarada con los intentos y las pistas acumulados. Se retira el feedback de la formulación anterior. |
| Pregunta terminada, acertada o fallada | Conserva enunciado, opciones, respuesta y resultado históricos, también al cambiar de idioma. La revisión de F2a no vuelve a calificar ese intento. |

La señal temporal `divisionReselect` permite reanudar una selección ambigua. Desaparece al elegir una nueva respuesta. La validación sigue rechazando combinaciones alteradas de opciones y clave. Cargar dos veces la misma partida produce el mismo resultado. [Captura tras recuperar una selección ambigua](../capturas/F2a/division.png)

## Equivalencias, dominio y recompensas

La comprobación correcta de la última transferencia guarda `equivInvestigationCompleted`. Esa marca pertenece a la partida y sobrevive a «Otra investigación». Una partida anterior con una fase final válida permite recuperar el dato al cargarla o importarla. Si el alumnado ya había comenzado otro caso en la versión antigua y se perdió la única constancia de la finalización, F2a empieza a reconocerla desde la siguiente investigación completada.

Las vistas de espacio y de progreso consultan `visiblyStudied`. Para Equivalencias acepta la marca persistente, además de la actividad que ya reconocía `studied`. El logro «Paso a paso» sigue utilizando el criterio histórico. La partida de prueba que solo completó Equivalencias marcó un objetivo trabajado, cero conseguidos y cero elegibles para repaso espaciado. Tras repetir, cambiar de idioma y restaurar el archivo, pudo conseguir el objetivo mediante un desafío de tres preguntas. [Contador acumulativo](../capturas/F2a/objetivos-trabajados.png)

## Orientación, instrucciones y lenguaje

- **Potencias.** Los títulos de las familias `zero` y `powererror` son «Casos especiales de las potencias» y «Elijo y compruebo propiedades». En inglés se muestran «Special cases of powers» y «Choosing and checking power rules».
- **Densidad.** La reflexión opcional queda antes de la transferencia. La casilla obligatoria aparece entre el nuevo número y «Comprobar», con la indicación «Marca la casilla para poder comprobar tu respuesta». El mismo estado conserva texto, número y autorrevisión. [Captura](../capturas/F2a/densidad.png)
- **Nombre accesible.** La ruta de espacio obtiene el nombre a partir del espacio abierto. Las recomendaciones de Nova siguen pasando por la función que identifica el espacio de un objetivo.
- **Dirección del cambio.** La primera pista pregunta por el signo del sumando o por el opuesto del sustraendo. La segunda utiliza otra posición inicial y muestra una operación del mismo tipo en la recta existente. Para cero, el punto permanece en su posición. Los demás modos de I5d conservan las ayudas anteriores.
- **Tarjetas.** La lista muestra nombre, estado, avance y acción. Cuando se cubre el mínimo de aciertos con requisitos pendientes, añade «Faltan destrezas». La vista detallada sigue utilizando el mismo cálculo de progreso y conserva las condiciones completas. [Captura](../capturas/F2a/objetivos.png)
- **Mi progreso.** «Objetivos que he trabajado» / «Objectives I’ve worked on» cuenta también objetivos conseguidos. «Estoy aprendiendo» sigue disponible como estado individual.
- **Pokemáticos.** El aviso del alumno dice «Tu profesor aún no ha activado esta conexión. Tus logros se guardan igualmente». La terminología de los identificadores queda en el desplegable docente.
- **Sensor.** La plantilla de reconstrucción de superficies del mundo de ciencia comienza con «En el diseño de un sensor» / «In a sensor design».

El bloque de CRC y generación PKM coincide byte por byte con el HTML de F2. La implementación conserva la organización de contenidos y el global de 18 preguntas. F1c estaba pendiente de fusión al iniciar F2a. Queda por comprobar el HTML combinado cuando ambas ramas estén disponibles para integración. [Auditoría F2 de origen](https://github.com/MatesConOliver/Racionales-MYP-3-2-ESO/tree/95671d1d8ea8cdaae2619712e6553e219cb896c9/auditoria/final)
