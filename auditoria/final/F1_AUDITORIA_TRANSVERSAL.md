# F1 — Auditoría técnica transversal de Level Up

**Dictamen.** El flujo de respaldo y recuperación, las rondas I7c y el Desafío global funcionaron en la muestra. **Caminos en cuadrícula puede quedar bloqueado para un alumno que practica antes de intentar el desafío.** Se confirmó además que el mismo cálculo de una potencia puede acreditarse en dos objetivos. Son incidencias de dominio en el uso normal de la aplicación.

## Revisión auditada

| Referencia | Resultado |
| --- | --- |
| `origin/implementacion-level-up` | `f1c7038a07a81c64d22a5260bb9367be11b33b12`. Termina en I5c, PR #16. Le faltan 119 commits respecto de `origin/main`, entre ellos I7c y `90402bb`. |
| `origin/main` | `6d7f459958c2aee7f9f968bd27e1e44efa5ad07c`. Fusión de I7c, PR #26. Su segundo padre es `90402bb62571c80a473d4ab42f791ae324ef394f` (aprobación R1–R9). |
| Base elegida | `6d7f459958c2aee7f9f968bd27e1e44efa5ad07c`. Rama local `auditoria/f1-transversal`, en un árbol de trabajo independiente. |
| HTML | Blob Git `345fd2ce4b4518a0175d1fedb9f2c20930dac244`. El archivo coincide byte por byte con el de `90402bb`. |
| SHA-256 inicial y final | `c12422c9b4936a907b37d5fd157e8d7f158727b13e511269d4330f33978c2094` |

La auditoría se hizo sobre el HTML pos-I7c de `main` debido al desfase de la rama nombrada en el encargo. Para resolver la trazabilidad se usaron los hallazgos originales y las decisiones docentes posteriores. Los informes de implementación y la cobertura histórica sirven para localizar cambios y pruebas. La matriz de planificación aporta el inventario de IDs. Se consultaron el menú de Conteo, el material de fracciones y la adecuación curricular MathBits para contextualizar las pruebas de integración. [Plan](../PLAN_IMPLEMENTACION.md) · [Decisiones](../DECISIONES_APROBADAS.md) · [Hallazgos](../HALLAZGOS.md) · [Cobertura histórica](../COBERTURA.md) · [Matriz de planificación](../MATRIZ_PLAN.csv) · [I7c](../IMPLEMENTACION_I7c.md)

## Hallazgos nuevos

### F1-01 — La práctica puede agotar Caminos y cerrar el acceso al dominio

**Severidad alta, bloqueante para conseguir el objetivo afectado.** Requisito de variedad, acceso libre a la práctica y posibilidad de demostrar dominio con ejercicios nuevos.

1. En Matemáticas directas, abrir **¿Sabemos contar? → Cuento caminos y descubro patrones → Elegir un tipo de ejercicio → Caminos en cuadrícula → Practicar**.
2. Resolver cada ronda y pulsar **Nueva ronda** hasta practicar las nueve dimensiones distintas, contando cada par de rotaciones como un solo caso. Con un perfil nuevo, el recorrido automatizado llega a nueve en nueve rondas.
3. Volver al objetivo, abrir **Desafío** y acertar el ejercicio de caminos. Terminar la ronda y comenzar otra. Cambiar de temática conserva la identidad de esas dimensiones.

**Esperado.** El alumno dispone de una tarea inédita que puede acreditar Caminos, o de una ruta explícita que ofrece otra tarea matemáticamente nueva dentro del objetivo.

**Observado.** Los nueve pares disponibles, ordenados dentro de cada par, son `(2,2), (2,3), (2,4), (2,5), (3,3), (3,4), (3,5), (4,4), (4,5)`. El desafío presenta «Pregunta de repaso». Acertar suma una respuesta correcta en la ronda y deja en cero la evidencia autónoma de `routes`. La ronda siguiente vuelve a ofrecer Caminos repetido. Una evidencia de Caminos es obligatoria para el objetivo.

**Causa probable.** `routesQ` crea 12 orientaciones y `pairAlias` identifica tres pares de rotaciones equivalentes. `evidence` registra las preguntas resueltas en práctica como vistas. `make` devuelve una repetida tras agotar la búsqueda sin una vía alternativa para la destreza pendiente.

**Corrección propuesta.** Garantizar acceso a problemas inéditos mediante un banco curricular suficiente y una reserva que la práctica no consuma. Si se agota, explicar el estado y ofrecer acceso a otra tarea inédita de la misma destreza. Conservar la novedad como requisito de dominio. Relacionado con **B2-16**, **B2-07** y **B8-02**. [Prueba `agotamiento`](F1_PRUEBAS.md) · [Generador](../../racionalesMYP3.html#L313) · [Novedad](../../racionalesMYP3.html#L3593)

### F1-02 — La misma potencia concede evidencia en I7a e I7c

**Severidad alta.** Requisito de novedad matemática entre modalidades y objetivos, aplicable también al Desafío global.

1. En **Calculo potencias racionales**, resolver a la primera y sin ayuda el cálculo directo `(2/3)^4`.
2. En **Descubro patrones y raíces**, abrir un desafío cuya pregunta diga que el primer término es `2/3`, que cada término multiplica por `2/3` y que se pide el término 4. Escribir `16/81`.
3. Para reproducir la colisión, `novedad-entre-objetivos` fija ambos ejercicios usando los generadores del HTML. Las respuestas y la concesión del crédito se ejercitan por la interfaz.

**Esperado.** El segundo cálculo cuenta en la ronda. Si repite el cálculo exacto ya acreditado, el progreso refleja que la evidencia es conocida.

**Observado.** El primer cálculo eleva I7a a 1/5 y el segundo eleva I7c a 1/5. El segundo conserva `seenBefore=false`. Pedía el mismo producto de cuatro factores y no añadía una predicción, decisión de estrategia ni interpretación del comportamiento.

**Causa probable.** `i7aSame` y `i7cExposed` comparan claves en sus propios espacios de identidad. `i7cOtherKeys` consulta las otras familias I7c y omite el historial de `power` de I7a. El punto de fallo es la identidad, compartida por el desafío local y el global.

**Corrección propuesta.** Crear una equivalencia canónica para los cálculos exactamente iguales entre ambos paquetes y usarla al reservar preguntas y al registrar evidencia. Conservar identidades distintas para predicción, interpretación de patrones y otras tareas que sí añaden una demanda matemática. Mantener el crédito histórico. Relacionado con **B8-02**, **B8-03** y **B9-02**. [Prueba `novedad-entre-objetivos`](F1_PRUEBAS.md) · [Identidad I7c](../../racionalesMYP3.html#L2885) · [Registro de evidencia](../../racionalesMYP3.html#L4325)

### F1-03 — La tarjeta del espacio puede mostrar 3/3 con destrezas pendientes

**Severidad media.** Requisito de coherencia entre el dominio y su presentación.

1. En **Todo cambia → Sumo y resto fracciones y decimales**, obtener una evidencia válida en cada familia `add`, `sub` y `decadd`. El recorrido fija una suma, una resta y una suma decimal, y las resuelve en desafío.
2. Comparar **Tu progreso en este objetivo** con la tarjeta del mismo objetivo al pulsar **Volver al espacio**.
3. Consultar **Mi progreso** para contrastar la regla general con el objetivo específico.

**Esperado.** El alumno puede identificar las destrezas que le faltan recurriendo a cifras compatibles entre pantallas.

**Observado.** El objetivo muestra **3/6 destrezas**. El espacio muestra **Estoy aprendiendo · 3/3 tipos de ejercicios**. El estado «Estoy aprendiendo» es correcto, pero el contador completo omite la mitad de las destrezas exigidas. La explicación general de Mi progreso conserva un mínimo por tipos y no enumera todos los criterios de los paquetes recientes.

**Causa probable.** `spaceScreen` utiliza la presencia de evidencia por familia para varios objetivos, con excepciones codificadas individualmente. `objectiveScreen` obtiene los criterios de `goalDetails`.

**Corrección propuesta.** Reutilizar el cálculo de dominio vigente en ambas vistas. Mostrar progreso por destreza cuando ese sea el requisito y conservar una indicación explícita de los objetivos históricos reconocidos. Relacionado con **B1-07** y **B5-06**. [Prueba `progreso-visible`](F1_PRUEBAS.md) · [Tarjeta del espacio](../../racionalesMYP3.html#L3673)

### F1-04 — Nova omite una investigación guardada que ya se ha iniciado

**Severidad media.** Requisito de continuidad y recomendación de actividades pendientes.

1. En un perfil nuevo, entrar en **Una cantidad, muchas formas → Reconstruyo la unidad → Explorar**.
2. Elegir una predicción, comprobarla y escribir `2` en la fase **Encuentra una parte** sin comprobar la respuesta.
3. Pulsar **Inicio** y recargar. Revisar **Tu siguiente paso** y volver luego al objetivo desde su espacio.

**Esperado.** Al ser la única actividad iniciada, la recomendación de Inicio ofrece retomarla.

**Observado.** Inicio recomienda **Organizo las posibilidades**. El objetivo sí ofrece **Continuar investigación** y recupera la fase y el borrador `2`. Se conserva el trabajo, con un rodeo para localizarlo.

**Causa probable.** `home` consulta sesiones `state.work`, microlecciones y las investigaciones de densidad y conversión. La investigación de reconstrucción se guarda en `upLab` y queda fuera de esa selección.

**Corrección propuesta.** Incluir los laboratorios iniciados en el criterio de continuidad de Inicio, usando la misma condición y acción que sus objetivos. Mantener una sola recomendación visible. Relacionado con **B1-10** y **B3-16**. [Prueba `investigacion-pendiente`](F1_PRUEBAS.md) · [Recomendación de Inicio](../../racionalesMYP3.html#L3661)

### F1-05 — Dos suites antiguas de navegador se detienen por sus supuestos de interfaz

**Severidad media para la verificación.** Requisito de regresiones ejecutables sobre el HTML integrado.

1. Ejecutar mediante Playwright `python auditoria/scripts/i1_navegador.py` y `python auditoria/scripts/i2c_navegador.py` sobre la revisión auditada.
2. En I1, observar el primer recorrido al buscar `equivlab` visible. En I2c, observar el caso de la recta.

**Esperado.** Los recorridos comprueban los controles vigentes y conservan la cobertura histórica con partidas o preguntas explícitas.

**Observado.** I1 se detiene esperando el acceso ahora plegado en **Recursos de fracciones**. I2c modifica `q.visual` con el esquema anterior y espera una recta −2 a 2. La recta I5a deriva su representación de datos estructurados y devuelve otra geometría. F1 repitió los flujos equivalentes usando el recurso actual y una recta I5a de lectura y colocación.

**Causa probable.** Los cambios I5e e I5a invalidaron los supuestos de visibilidad y los datos de las pruebas antiguas. Los fallos así reproducidos afectan a esos guiones de regresión.

**Corrección propuesta.** Adaptar las pruebas para abrir Recursos de fracciones y usar un caso I5a de lectura para el marcador. Conservar casos históricos explícitos donde se necesite probar compatibilidad. Relacionado con **B5-09**, **B9-04** y **B1-12**. [Batería y sustituciones focalizadas](F1_PRUEBAS.md) · [Guion I1](../scripts/i1_navegador.py#L72) · [Guion I2c](../scripts/i2c_navegador.py#L72)

## Resultado por ámbito

| Ámbito | Evidencia y límites |
| --- | --- |
| A · Integridad | Chromium confirmó tres sesiones y una microlección simultáneas, recarga, exportación e importación válida, cancelación, rechazo de JSON roto y de un campo anidado inválido. Migraciones v1.5/v1.6 con partidas ficticias. La pestaña obsoleta y el fallo simulado de cuota avisan y ofrecen exportar la sesión. Las pruebas lógicas añaden comprobaciones de fechas, logros e historial. |
| B · Modalidades | Aprende, Practica, Desafío, Explora, Repasa focalizado y espaciado y Desafío global se cruzaron en la muestra. Formato decimal/fracción de una misma raíz y repetición no acreditaron dominio dentro de I7c. El repaso nuevo sin ayuda recuperó el error. El agotamiento y la colisión I7a–I7c se documentan en F1-01 y F1-02. |
| C · Navegación | Probados retorno de los seis cierres a su espacio, transición I7a → I7b y retorno del último objetivo al último espacio. Finalizar I5f e I6c ofrece continuar al objetivo del espacio siguiente. Los cierres de los tres primeros espacios permiten retorno vía objetivo. Las variantes de llamada a la acción son una diferencia de diseño. Se confirmó la omisión de Nova en F1-04. |
| D · Preferencias | Un mundo, varios, mixto y directo. ES/EN conservó borrador, identidad y ayudas. Se comprobó adaptación de preguntas futuras al reabrir la ronda y el mantenimiento de destrezas. El muestreo estructural de texto en las suites lógicas amplía la cobertura. Queda pendiente la edición lingüística exhaustiva de escenarios, unidades y afirmaciones de referencia. |
| E · Compatibilidad | Chromium con 820 × 1180, 1280 × 800 y 390 × 844. Teclado, foco, alternativas a pulsación directa, MathML, desplazamiento y contraste de una muestra. Las matemáticas se ejecutaron con solicitudes externas bloqueadas. El HTML offline exportado se reabrió con origen de pruebas e imágenes remotas desactivadas. Dispositivos físicos, Safari/WebKit, lector de pantalla y arranque local `file://` completo quedan pendientes. |
| F · Pokemáticos | Generador completo de 1.082 bytes idéntico al original de `9fea961`. Configuración inicial desactivada. Un perfil ficticio obtuvo un código estable por recompensa, sin filas ni códigos duplicados en la muestra. Los códigos son reconocimientos locales para el uso acordado en clase. |
| G · Desafío global | 18 preguntas y tres por espacio. Recorrido de navegador con 15 aciertos autónomos, distribución `[2,2,2,3,3,3]`, un acierto asistido y dos errores. La pregunta repetida puntuó para el resultado acordado y no añadió crédito. El espacio de potencias aportó los tres objetivos recientes. Los umbrales de 14 totales y de menos de dos en un espacio se comprobaron con la regresión lógica. |

## Trazabilidad y entrega

La matriz registra los 107 IDs. Clasifica 85 como resueltos y probados, 15 como parcialmente resueltos, cinco como implementados con prueba insuficiente, uno como aplazado y uno fuera del alcance por decisión docente. «Resuelto y probado» se aplica al alcance concreto descrito por fila y puede apoyarse en prueba lógica, de navegador o ambas. Las evidencias de un paquete o una muestra nunca equivalen a una revisión visual o lingüística de todos los contextos. Las filas de alcance docente y de aplazamiento explican el acuerdo o el límite documental. [Matriz F1](F1_TRAZABILIDAD.csv)

La decisión de corrección corresponde a la fase posterior. La rama local contiene el informe, la matriz, el registro de pruebas y su guion transversal reproducible. El HTML conserva el blob y el SHA-256 iniciales. [Pruebas](F1_PRUEBAS.md) · [Guion](f1_navegador.py)
