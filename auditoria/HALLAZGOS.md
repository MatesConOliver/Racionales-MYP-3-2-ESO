# HALLAZGOS — Auditoría de «Level Up: Números racionales» (racionalesMYP3.html)

**Estado:** Bloque 1 completado · Bloque 2 (Conteo) recorrido con Playwright (hallazgos B2-01…B2-15) · Bloques 3+ pendientes.
**Aviso importante sobre el formato:** el «documento de auditoría» que debía servir de instrucciones generales **no estaba entre los adjuntos, ni en `/mnt/project`, ni en `/mnt/user-data/uploads`**. Los campos, la escala de severidad y los IDs de abajo son **provisionales**. Cuando se reenvíe el documento se reformatearán sin repetir pruebas (el contenido de los hallazgos no depende del formato).

**Escala provisional:** Alta = puede impedir entender/avanzar o induce a error · Media = fricción clara o señal engañosa · Baja = mejora de pulido o riesgo menor.
**Perspectiva:** alumno de 13 años, primera vez, móvil 390×844 táctil (principal) y escritorio 1280×800. Sin red.
**Convención de IDs:** `B1-nn` = Bloque 1. Un hallazgo por causa; las manifestaciones repetidas se anotan dentro del mismo ID.

---

## B1-01 · «Elige varios mundos o ninguno»: «ninguno» no significa ninguno — **Alta**
- **Dónde:** pantalla inicial «¿Qué te gusta?».
- **Qué vive el alumno:** el texto dice «varios mundos o ninguno». Quien no encuentra nada de su gusto y pulsa Continuar sin elegir entra en *Modo mixto* (botón ya iluminado, sin explicación) y recibe temas de **todos** los mundos. «Matemáticas directas» (la opción realmente sin tema) no se explica y su nombre es opaco para un alumno de 13 años.
- **Evidencia:** 10 cargas nuevas sin elegir nada → temas vistos: Marvel ×3, Redes sociales, Jujutsu Kaisen ×2, Deportes ×2, Ciencia y tecnología, Anime y manga. Con «Matemáticas directas» la primera pregunta fue «Menú. Elige una opción de cada categoría…» sin etiqueta de contexto.
- **Impacto:** el alumno cree que desactiva los temas y se encuentra con mundos que no eligió (p. ej. Jujutsu Kaisen o Los Juegos del Hambre, que no todos desean).
- **Recomendación (sin aplicar):** reescribir el mensaje («Si no eliges, te mostraré un poco de todo») y renombrar/explicar «Matemáticas directas» («Sin temas, solo números»).

## B1-02 · El árbol de la primera microlección queda cortado en el móvil sin pista de desplazamiento — **Alta** (confianza media)
- **Dónde:** Home → «Aprender con Nova» → «Árbol de elecciones».
- **Qué vive el alumno:** el diagrama mide 730 px dentro de un contenedor de 332 px. Se ven solo las columnas «Inicio» y «Pokémon»; la última columna (la que hay que contar) queda fuera. No hay flecha, sombra ni texto que diga «desliza». El texto de ayuda solo dice «Lee de izquierda a derecha».
- **Evidencia:** captura `shots/04_after_nova_full.png`; `scrollWidth/clientWidth = 730/332` en 6 cargas. El contenedor además tiene altura máxima con scroll propio (desplazamiento anidado dentro del scroll de la página).
- **Limitación:** el desplazamiento horizontal se comprobó por programa (`scrollLeft`), **no con un gesto táctil real**; falta confirmar si el gesto compite con el scroll vertical de la página.
- **Recomendación (sin aplicar):** pista visible de «desliza →», o versión vertical/compacta del árbol en pantallas estrechas.

## B1-03 · El campo de respuesta de los árboles muestra siempre el placeholder «12» — **Media**
- **Dónde:** microlección «Árbol de elecciones» (campo «Tu respuesta»).
- **Qué vive el alumno:** un «12» gris que parece un ejemplo o una pista. Es constante, no depende del ejercicio.
- **Evidencia:** 6 cargas con árboles de **18, 18, 12, 8, 18 y 8** caminos completos y placeholder «12» en todas. Se desprende que en 1 de 6 coincide con el resultado y en 5 de 6 sugiere una cifra equivocada.
- **Impacto:** sesgo de respuesta (anclaje) y, a veces, pista involuntaria. Un alumno puede escribir «12» sin contar.
- **Recomendación (sin aplicar):** dejar el campo sin placeholder numérico o con uno neutro («Escribe un número»).

## B1-04 · «Modo mixto» / «Matemáticas directas»: estado ambiguo y borrado silencioso de la elección — **Media**
- **Dónde:** pantalla «¿Qué te gusta?».
- **Qué vive el alumno:** (a) cuando está activo, «Modo mixto» tiene exactamente el mismo aspecto que «Continuar» (relleno morado), así que parece el botón para seguir; (b) los mundos se marcan con borde + ✓, pero estos dos botones solo cambian de color, sin ✓ ni `aria-pressed`; (c) pulsar «Modo mixto» con mundos marcados los borra sin aviso.
- **Evidencia:** mundos marcados antes/después de pulsar «Modo mixto»: **2 → 0**. `aria-pressed` = `null` en ambos botones. Capturas `02_worlds_bottom_nochoice.png` y `02_worlds_bottom_chosen.png`.
- **Recomendación (sin aplicar):** mismo patrón de selección (✓ + borde) en los cuatro tipos de opción y estilo distinto al botón primario.

## B1-05 · «Continuar» queda fuera de la primera pantalla — **Media**
- **Dónde:** selección de mundos en móvil.
- **Evidencia:** la página mide 1309 px frente a 844 px de viewport; para llegar a «Continuar» hubo que desplazar ≈465 px. Tras elegir un mundo no hay ninguna señal visible de que falte un paso (el botón está tres pantallas más abajo).
- **Recomendación (sin aplicar):** botón «Continuar» fijo al borde inferior o selección más compacta.

## B1-06 · El botón Atrás del navegador/sistema saca de la app — **Media**
- **Dónde:** cualquier pantalla (la app es de una sola página sin historial).
- **Evidencia:** tras Home → lección → objetivo, `history.back()` llevó a `about:blank`. En un móvil, el gesto «atrás» sale de la página. El progreso se conserva (recarga en Home sin repetir la pantalla de mundos), pero el alumno cree que «vuelve a la pantalla anterior».
- **Contrapunto:** hay botones «Volver al objetivo: …» y «Volver al espacio» y el botón «Inicio» siempre visible; están bien, pero cada pantalla usa un destino distinto.
- **Limitación:** no se probó recargar a mitad de lección (recuperación del estado de pantalla).

## B1-07 · Vocabulario y sistema de progreso: tres niveles, solo dos explicados — **Media**
- **Dónde:** Home («0/21 objetivos conseguidos»), pantalla del objetivo, «Mi progreso».
- **Qué vive el alumno:** conviven «espacio», «objetivo», «tipos de ejercicios», «microlección», «desafío», «Aprendizaje», «¡Ya sé hacerlo!» y «¡Todavía lo recuerdo!». El «0/21» de la Home mide el nivel intermedio («Ya sé hacerlo»), no «Aprendizaje». En «Mi progreso» solo se explican el segundo y el tercer nivel; «Aprendizaje 0/21» no tiene explicación. La frase «Ejercicios diferentes a la primera y sin pistas: 0/3 (mínimo; uno de cada tipo)» es opaca para un alumno de 13 años.
- **Evidencia:** textos de las capturas `03_home_top.png`, `05_objective.png`, `07_progress.png` y volcado de texto.
- **Recomendación (sin aplicar):** una frase de criterio visible en la Home («Para conseguir un objetivo: acierta a la primera, sin pistas, un ejercicio de cada tipo») y reducir el vocabulario.

## B1-08 · Primer contacto sin presentar la app ni a Nova — **Media**
- **Dónde:** primera pantalla y Home.
- **Qué vive el alumno:** lo primero que se le pide es elegir gustos; no se dice qué va a hacer ni cuánto dura. La estrella (Nova) aparece sin nombre en la primera pantalla; su nombre sale por primera vez en el botón «Aprender con Nova» (solo existe como `aria-label` antes). El titular de la Home («Cuenta, representa, calcula y descubre») es abstracto.
- **Aspecto positivo asociado:** los mensajes «Sin registro», «No es una nota» y «Todos los espacios están abiertos» tranquilizan (ver ficha de aciertos).

## B1-09 · Sin conexión, las imágenes temáticas se sustituyen por iconos repetidos que ocupan mucho espacio — **Baja** (pendiente de verificar con red)
- **Evidencia:** la primera pregunta mostró tres iconos ⚡ idénticos con los pies «Vulpix / Piplup / Lucario» en una columna estrecha; el enunciado se parte en 7 líneas y el árbol empieza ≈420 px más abajo. `04_after_nova.png`.
- **Limitación:** no se probó con red real ni con las imágenes cargadas; puede que con imágenes la situación mejore o empeore.

## B1-10 · Home: lo recomendado no se distingue dentro de la rejilla y las funciones secundarias quedan al final — **Baja**
- **Evidencia:** los 6 botones «Entrar» y el botón de Nova tienen el mismo estilo primario (en móvil, 7 botones morados iguales); la fila «Repasar · Mi progreso · Desafío global · Mis mundos» está en y = 2007 de 2290 px. Para ver su progreso, el alumno debe bajar toda la Home.
- **Lo que funciona:** el orden de tabulación empieza por el botón de Nova.

## B1-11 · Pantalla del objetivo: dos botones «Aprender» distintos con significados parecidos — **Baja**
- **Dónde:** «Organizo las posibilidades».
- **Qué vive el alumno:** arriba, «⭐ Aprende con Nova»; debajo, un «Aprender» por cada tipo de ejercicio; además «Practica» y «Desafío». El texto de Nova explica bien el orden general («empezar con un ejemplo, practicar con pistas o probar el desafío»), pero no la diferencia entre el «Aprender» global y el de cada tipo.

## B1-12 · Accesibilidad de la navegación entre pantallas — **Baja**
- **Evidencia:** tras cada cambio de pantalla el foco pasa a `#app` (contenedor sin rol) sin anuncio; `document.title` no cambia entre pantallas; `role="status"` vacío tras navegar. Tamaños táctiles ≥44 px en las 4 pantallas medidas y sin desbordamiento horizontal de página.
- **Limitación:** no se probó con lector de pantalla real.

## B1-13 · Ajustes mezcla ajustes de alumno y de profesorado; «Pokemáticos» sin explicar en «Mi progreso» — **Baja**
- **Evidencia:** en Ajustes conviven «Letra más grande», «Reiniciar» y «Exportar/Importar partida» con «Preparar copia sin conexión (profesorado)». En «Mi progreso» aparece un botón «🎫 Pokemáticos» sin explicación para el alumno.
- **Limitación:** no se abrió «Pokemáticos», ni se probó «Reiniciar», «Exportar» o «Importar». Quedan para un bloque posterior.

---
## Registro de pruebas que NO produjeron hallazgo (para no repetirlas)
- Sin errores de consola ni `pageerror` en toda la sesión.
- Cambio de idioma inmediato y completo en Ajustes y Home; `<html lang>` se actualiza.
- Recarga: vuelve a la Home sin repetir la pantalla de mundos.
- «Inicio» en la primera pantalla sin elegir: lleva a la Home sin romper nada.

---
# BLOQUE 2 — ¿Sabemos contar? (Espacio 1)
**Entorno B2:** Playwright + Chromium, iPad 820×1180 (principal), móvil 390×844 en comprobaciones puntuales. Mundos elegidos: Videojuegos + Deportes. Perfil limpio por prueba. Scripts: `auditoria/scripts/` (`lib.py`, `b2_common.py`, `b2_o1.py`…). Capturas: `auditoria/capturas/b2/`.
**Método:** recorrido como alumno antes de abrir el código. Las respuestas «correctas» las calculó el auditor con las matemáticas del enunciado (contando ramas visibles en el SVG o aplicando la estrategia); **no se leyeron soluciones del HTML**. Etiquetas de evidencia: **[OBS]** observado con interacción real · **[AUT]** confirmado con automatización repetida · **[COD]** inspección de código · **[SOSP]** sospecha sin reproducir.

## B2-01 · Los árboles llegan siempre dibujados: «organizar posibilidades» se reduce a contar hojas — **Alta**
- **Dónde:** Objetivo 1 «Organizo las posibilidades», los tres modos (Aprender, Practicar, Desafío), tipos «Árbol de elecciones» y «Árbol con restricciones».
- **Qué vive el alumno:** el diagrama completo (también la rama tachada de la restricción) está ya hecho. Basta contar los nodos de la última columna para acertar, sin entender el principio multiplicativo ni cómo se aplica una restricción. El Objetivo se consigue (3/3 «Ya sé hacerlo») sin construir nunca un árbol ni elegir una estructura. El menú de clase (ejercicios 1 y 8) pide justamente **dibujar** el árbol y decidir qué ramas eliminar.
- **Evidencia:** [AUT] 3 recorridos completos; el contador de hojas visibles (`b2_common.leaves`) acierta en Aprender, Practicar y Desafío con árboles de 8, 10, 12, 16 y 18 caminos. [OBS] sin pista alguna.
- **Impacto:** el logro «Ya sé hacerlo» no garantiza que el alumno sepa organizar posibilidades por sí mismo.
- **Recomendación (sin aplicar):** en Desafío/Practica avanzada, árbol **incompleto** (solo la primera rama o solo la primera columna) y pedir cuántas opciones quedan; ofrecer también el caso sin dibujo (solo enunciado + tabla de opciones).

## B2-02 · Feedback de error idéntico para cualquier fallo: «Todavía no. Revisa la idea o prueba otra estrategia.» — **Alta**
- **Dónde:** todos los tipos del Objetivo 1 y 2, Practicar, Aprender y primer fallo de Desafío.
- **Evidencia [AUT]:** errores plausibles probados y todos devolvieron exactamente el mismo texto: **sumar en vez de multiplicar** (3+2+2=7 en lugar de 12), **ignorar la restricción** (18 en lugar de 16), **contar una hoja de más o de menos** (11, 17), **repetir cuando no se podía** (8² en lugar de 8×7), **parejas contadas dos veces** (4×3=12 en lugar de 6), **olvidar la vuelta** (7×6/2=21 en lugar de 42), **elevar al cuadrado** (n²).
- **Impacto:** el alumno no sabe qué falló. Solo mejora con pistas de nivel general. El feedback no aprovecha que los errores son predecibles y distintos.
- **Recomendación (sin aplicar):** respuestas detectables → mensajes concretos («Has multiplicado 8×8: ¿puedes repetir un símbolo?», «Tu número cuenta cada pareja dos veces»). Mantener el genérico solo como último recurso.

## B2-03 · Desafío: tras un fallo, «Revisa la idea o prueba otra estrategia» convive con el campo bloqueado y la solución completa — **Media**
- **Dónde:** Desafío, primera pregunta fallada (Objetivo 1, tipo «Árbol de elecciones»).
- **Qué vive el alumno:** aparece «Todavía no. Revisa la idea o prueba otra estrategia.» (que invita a reintentar), pero el campo se desactiva (`disabled`), «Prefiero practicar» desaparece y se muestra `(3 × 3) × 2 = 18` con solo «Continuar». No se puede probar otra estrategia.
- **Evidencia:** [OBS] y [AUT] (la escritura posterior en el campo agotó el tiempo por estar deshabilitado).
- **Recomendación (sin aplicar):** en Desafío usar un mensaje coherente («No es correcto. Mira cómo se resuelve y lo practicas después») y ofrecer «Practicar este tipo» como siguiente paso.

## B2-04 · «Tabla o árbol» se resuelve con palabras clave, tiene un distractor absurdo y apenas hay contexto — **Alta**
- **Dónde:** Objetivo 1, tipo «Tabla o árbol» (Aprender, Practicar, Desafío).
- **Qué vive el alumno:** solo hay dos plantillas: «dos categorías independientes (a y b opciones). ¿Qué herramienta permite ver cada pareja en una casilla?» y «tres decisiones consecutivas (a, b y c opciones), algunas incompatibles. ¿Qué herramienta muestra mejor las ramas?». Las palabras «casilla» y «ramas» dan la respuesta; «Recta numérica» no es una opción verosímil (es de otro espacio). El texto de la lección repite casi literal el enunciado. Es el tercer tipo del objetivo: se consigue «Ya sé hacerlo» sin hacer ningún recuento.
- **Contexto:** «Minecraft: tres decisiones consecutivas (5, 2 y 2 opciones)» — no dice qué se elige. El mundo es una etiqueta, no una situación.
- **Evidencia:** [AUT] 8 cargas independientes → solo 2 plantillas × 2 mundos; [OBS] Desafío resuelto con éxito leyendo solo «ramas»/«casilla».
- **Recomendación (sin aplicar):** casos reales sin palabras clave (p. ej. «Quiero ver todas las parejas camiseta-pantalón» frente a «El tren no llega al camping: ¿cómo organizas lo que sí es posible?»); distractores de verdad (lista, dibujo, suma); pedir además el recuento.

## B2-05 · Mensajes de otro tema en preguntas de conteo (fracciones/decimales, «forma matemática») — **Media**
- **Dónde:** campo vacío o no interpretable en cualquier pregunta numérica de Conteo; pantalla «¡Actividad terminada!».
- **Qué vive el alumno:** «Introduce una respuesta válida. Usa una fracción, decimal o entero según se pida.» cuando la respuesta es siempre un entero. El resumen añade «Las respuestas que necesitan corregir la forma matemática solicitada cuentan como intentos…» y «al primer intento válido sin ayuda». En el Objetivo 2 el teclado muestra además `− / . ,` (signo, fracción, punto, coma) en respuestas que son enteros positivos; en los árboles no aparece: es inconsistente.
- **Evidencia:** [OBS] [AUT].
- **Recomendación (sin aplicar):** «Escribe un número entero» y ocultar `− / . ,` en respuestas de recuento; resumen más corto y sin vocabulario de evaluación (ver B1-07).

## B2-06 · «Ver un ejemplo resuelto diferente» es casi la misma pregunta; la lección apenas enseña — **Media**
- **Dónde:** Aprender con Nova, Objetivo 1 tipo «Árbol de elecciones» (y comprobado en los de la sección 2).
- **Qué vive el alumno:** el ejemplo resuelto repite el mismo enunciado y el mismo mundo (mismos nombres, otro número de opciones) y muestra «(2 × 3) × 2 = 12». La explicación previa son dos frases. El alumno ve el resultado, no un razonamiento (por qué multiplicar y no sumar).
- **Evidencia:** [OBS]. Hipótesis [SOSP]: ocurre igual en las lecciones de los otros tipos (parcialmente revisado en Obj. 2 por texto).
- **Recomendación (sin aplicar):** ejemplo con **otra situación** (p. ej. dos tramos de camino) y un paso intermedio que muestre «2 + 2 + 2 ≠ 2 × 3».

## B2-07 · En Practicar, un acierto sin ayuda no cambia el objetivo y nadie lo explica — **Media**
- **Dónde:** Practicar (Objetivo 1): `1/1 resueltas · 1 al primer intento válido sin ayuda`, seguido de «Sigue practicando los tipos de ejercicios que te faltan»; el objetivo sigue «0/3 Por conseguir».
- **Qué vive el alumno:** la pantalla celebra un acierto «sin ayuda» y el indicador no se mueve. No se dice que solo el **Desafío** cuenta. La ronda de práctica es de **una sola pregunta** (`1/1`).
- **Evidencia:** [AUT] [OBS]. Relación con B1-07.
- **Recomendación (sin aplicar):** una frase explícita («Esto es práctica. Para conseguir el objetivo, haz el Desafío») o permitir que cuente.

## B2-08 · Pista con variable sin definir: «quedan a−1 opciones» — **Media**
- **Dónde:** Objetivo 2, «Secuencias sin repetición», Practicar, pista 1.
- **Qué vive el alumno:** el texto «Tras elegir uno, quedan a−1 opciones.» introduce una letra «a» que no aparece en el enunciado (que habla de «8 símbolos»). Un alumno de 13 años puede no saber qué significa.
- **Evidencia:** [OBS]. Pista 2 repite el texto de la lección.
- **Recomendación (sin aplicar):** «Si ya has usado 1 de los 8 símbolos, te quedan 7.» con los números del ejercicio.

## B2-09 · Ejercicios de Objetivo 2 sin representación y con contextos poco naturales — **Media**
- **Dónde:** Objetivo 2, «Secuencias sin repetición» y, en parte, «Parejas únicas»/«Ida y vuelta».
- **Qué vive el alumno:** «Real Zaragoza: diseñas un identificador de 2 símbolos. Hay 8 símbolos…» (el club no aporta nada), «Hay 7 equipos de un torneo del Real Zaragoza». «Secuencias sin repetición» no ofrece ningún dibujo, solo una fórmula `a × (a−1)` que se cobra al responder. «Parejas únicas» e «Ida y vuelta» llevan una tabla vacía con la diagonal «×»; no se explica qué casilla es «un encuentro».
- **Evidencia:** [OBS] [AUT] (varias cargas).
- **Recomendación (sin aplicar):** casos reales («Quieres un PIN de 2 dígitos sin repetir…»), mantener la tabla pero explicando su lectura.

## B2-10 · El menú de clase pide justificar y analizar errores; la app solo pide números — **Media** [OBS]
- Del menú de Conteo MYP 3, **análisis de un error** (6 equipos, «6×6=36») y **metacognición** (¿tabla o árbol?) quedan reducidos a respuesta numérica o elección múltiple. Solo en «Tabla o árbol» aparece «Explica tu estrategia (opcional)». (Seguimiento en el resto del bloque.)

## B2-11 · Rectángulos: la pista y la solución usan métodos distintos — **Media** [OBS]
- La pista 1 dice «cuenta por tamaños», pero la solución explica «elige dos de las 5 líneas verticales (10 parejas)…», método más abstracto que no se deduce de las pistas. (Menú #5, rectángulos en 3×3.)
- **Recomendación (sin aplicar):** alinear pista y solución o mostrar ambos métodos.

## B2-12 · Divisores: lección con jerga y solución sin método sistemático — **Media** [OBS]
- La lección habla de «factorización prima… exponentes desde cero hasta el máximo» (nivel superior a 2.º ESO). La solución solo da «24 = 2³ × 3¹. Divisores: …», sin mostrar parejas (1×24, 2×12…) ni árbol, que es lo que pide el menú #2. Divisor que falta o sobra → feedback genérico (amplía B2-02).

## B2-13 · Divisor repetido se rechaza sin explicación — **Media** [OBS]
- Escribir un divisor repetido («… 24 2») se marca incorrecto con el mensaje genérico. Orden y comas sí se aceptan (positivo). Texto no interpretable → «Escribe los divisores separados por espacios» (buen mensaje específico).

## B2-14 · Desafío del Objetivo 3: «tres ejercicios diferentes» con plantilla repetida — **Media** [OBS]
- Son 3 preguntas: 1 de divisores y 2 de rectángulos (solo cambia el tamaño). n de divisores limitado a {12, 24, 36, 48, 72} (reproducido en varias cargas).

## B2-15 · «Patrón de parejas»: la generalización se regala y repite Obj 2 — **Media** [OBS]
- La lección da n(n−1)/2 antes de pedir «Predice el total para 7 personas»; el patrón no se descubre. Es la misma matemática que «Parejas únicas» (Obj 2), y la práctica carece de contexto de mundo. Objetivos n=7–16. Pista 1 («cada nueva persona saluda a las anteriores») es buena; errores (90, 100, 44) → feedback genérico (B2-02).
- Desafío de Obj 4 (3 preguntas: 1 caminos + 2 parejas, otra vez plantilla repetida) → «Objetivo conseguido» funciona [AUT].

## Ampliaciones de hallazgos previos
- **B1-02 (táctil/desbordamiento):** en móvil 390 px el árbol con restricciones mide scrollWidth/clientWidth = 730/332; la rama tachada y hojas quedan recortadas. En iPad 820 px cabe sin scroll. [AUT]
- **B1-09 (offline):** en este entorno las imágenes de Minecraft/Fortnite SÍ cargaron; revisar la suposición de «sin red» (la app depende de imágenes externas). [OBS]
- **B1-03:** el marcador «12» reaparece en respuestas de conteo. [OBS, causa sin confirmar en código]
- **Contextos:** «Real Zaragoza: diseñas un identificador de 2 símbolos», «equipos de un torneo del Real Zaragoza» son decorativos. «Colores de lana y patrones» de Minecraft [SOSP: la lana no tiene patrones; los estandartes sí].

## Positivos Bloque 2
- «Prefiero practicar» funciona (mantiene la pregunta, da pistas; la siguiente sigue siendo Desafío).
- Pistas graduadas (2 niveles + «Ver solución»). Cuadrícula de caminos con acumulados en nodos («35 + 21 = 56»). Superíndices correctos. Sin errores de consola.
- Exploración «Descubre el patrón de los saludos» bien diseñada: 3 preguntas conectadas (6 participantes → «persona nueva saluda a las anteriores» → elegir regla general entre n² y n(n−1)/2), con tabla visual. [AUT] (se completaron P1-P2 y se vio P3; no se terminó el resumen final.)
