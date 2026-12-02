# HALLAZGOS — Auditoría de «Level Up: Números racionales» (racionalesMYP3.html)

**Estado:** Bloque 1 completado · Bloque 2 (Conteo) cerrado con cobertura razonable (B2-01…B2-19) · Bloque 3 (Espacio 2) cerrado con cobertura razonable (B3-01…B3-25) · Bloque 4 «Más allá del cero» (Espacio 3) **cerrado con cobertura razonable** (B4-01…B4-18; síntesis en su sección; pruebas pendientes conservadas en COBERTURA.md) · **Bloque 5 «Todo cambia» (Espacio 4) cerrado con cobertura razonable** (B5-01…B5-11; objetivo 1 en profundidad, 2-4 en auditoría abreviada).  · Bloques 6-7 cerrados con cobertura abreviada · Bloques 8–9 revisados mediante código y pruebas de lógica con DOM/almacenamiento simulados; Bloque 10 síntesis y planificación completada. Ver COBERTURA.md y PLAN_IMPLEMENTACION.md. No hay modificaciones implementadas.
**Marco:** el documento general de auditoría ya está disponible en `AUDITORIA_Level_Up_2ESO.md`; formato, escala de severidad e IDs siguen su criterio. Las notas del Bloque 1 sobre un documento ausente y un formato «provisional» son **históricas** y ya no se aplican.
**Escala:** Alta = puede impedir entender/avanzar o induce a error · Media = fricción clara o señal engañosa · Baja = pulido o riesgo menor.
**Perspectiva:** alumno de 13 años, primera vez. Bloque 1: móvil 390×844 y escritorio 1280×800, `file://` sin red, código fuente ya presente en el contexto (ver limitaciones en COBERTURA.md). Bloque 2: iPad 820×1180 prioritario (táctil emulado), móvil 390 y escritorio 1280 en muestra, en un Codespace distinto (imágenes externas sí cargaron). Las condiciones de cada bloque no se extrapolan a los demás.
**Convención de IDs:** `B1-nn` = Bloque 1, `B2-nn` = Bloque 2 (Conteo), `B3-nn`/`B4-nn` = Espacios 2 y 3, `B5-nn` = Espacio 4 «Todo cambia»; `B6-nn`/`B7-nn` = Espacios 5 y 6; `B8-nn` = progreso, guardado, repaso y recompensas; `B9-nn` = contextos, traducciones y accesibilidad. Un hallazgo por causa; las manifestaciones repetidas se anotan dentro del mismo ID. Etiquetas: [OBS] observado interactuando · [AUT] confirmado por automatización · [COD] inspección de código (posterior al recorrido) · [SOSP] sospecha no reproducida. «Observación del profesor» = aportación del docente, distinta de los hallazgos del auditor.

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
- **Observación del profesor:** Se conservan los árboles completos en Aprende con Nova. Mejora deseada: progresión árboles completos → incompletos → situaciones en que el alumno decide cómo organizar. No se debe penalizar el uso de representaciones visuales; el hallazgo se refiere a la ausencia de progresión, no al dibujo.

## B2-02 · Feedback de error idéntico para cualquier fallo: «Todavía no. Revisa la idea o prueba otra estrategia.» — **Alta**
- *Manifestaciones posteriores:* B3-03, B3-14, B3-24, B4-04 (signo, orientación, tamaño de intervalo, conteo en la recta) y B4-06…B4-09 (comparar, ordenar, densidad) y B4-16 (opuesto, valor absoluto, distancia).
- **Dónde:** todos los tipos del Objetivo 1 y 2, Practicar, Aprender y primer fallo de Desafío.
- **Evidencia [AUT]:** errores plausibles probados y todos devolvieron exactamente el mismo texto: **sumar en vez de multiplicar** (3+2+2=7 en lugar de 12), **ignorar la restricción** (18 en lugar de 16), **contar una hoja de más o de menos** (11, 17), **repetir cuando no se podía** (8² en lugar de 8×7), **parejas contadas dos veces** (4×3=12 en lugar de 6), **olvidar la vuelta** (7×6/2=21 en lugar de 42), **elevar al cuadrado** (n²).
- **Impacto:** el alumno no sabe qué falló. Solo mejora con pistas de nivel general. El feedback no aprovecha que los errores son predecibles y distintos.
- **Recomendación (sin aplicar):** respuestas detectables → mensajes concretos («Has multiplicado 8×8: ¿puedes repetir un símbolo?», «Tu número cuenta cada pareja dos veces»). Mantener el genérico solo como último recurso.
- **Observación del profesor:** Probablemente problema transversal de toda la aplicación: registrar otros ejemplos cuando aparezcan, sin duplicar. El feedback debe identificar errores plausibles sin afirmar con certeza cómo razonó el alumno («una posibilidad es que…»).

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

## B2-06 · «Ver un ejemplo resuelto diferente» es casi la misma pregunta; la lección apenas enseña — **Alta** (elevada por el profesor; antes Media)
- **Dónde:** Aprender con Nova, Objetivo 1 tipo «Árbol de elecciones» (y comprobado en los de la sección 2).
- **Qué vive el alumno:** el ejemplo resuelto repite el mismo enunciado y el mismo mundo (mismos nombres, otro número de opciones) y muestra «(2 × 3) × 2 = 12». La explicación previa son dos frases. El alumno ve el resultado, no un razonamiento (por qué multiplicar y no sumar).
- **Evidencia:** [OBS]. Hipótesis [SOSP]: ocurre igual en las lecciones de los otros tipos (parcialmente revisado en Obj. 2 por texto).
- **Recomendación (sin aplicar):** ejemplo con **otra situación** (p. ej. dos tramos de camino) y un paso intermedio que contraste **sumar las opciones de las categorías** con **calcular todas las combinaciones**. [Corrección del profesor: la propuesta original «2+2+2 ≠ 2×3» era matemáticamente errónea; 2+2+2 = 2×3. Lo que se debe distinguir es sumar las opciones de cada categoría (2+3+2) frente a multiplicarlas (2×3×2).]
- **Observación del profesor:** Prioridad Alta: Aprende con Nova debe enseñar contenidos aún no adquiridos. Corrección matemática incorporada arriba.

## B2-07 · En Practicar, un acierto sin ayuda no cambia el objetivo y nadie lo explica — **Media**
- **Dónde:** Practicar (Objetivo 1): `1/1 resueltas · 1 al primer intento válido sin ayuda`, seguido de «Sigue practicando los tipos de ejercicios que te faltan»; el objetivo sigue «0/3 Por conseguir».
- **Qué vive el alumno:** la pantalla celebra un acierto «sin ayuda» y el indicador no se mueve. No se dice que solo el **Desafío** cuenta. La ronda de práctica es de **una sola pregunta** (`1/1`).
- **Evidencia:** [AUT] [OBS]. Relación con B1-07.
- **Recomendación (sin aplicar):** una frase explícita («Esto es práctica. Para conseguir el objetivo, haz el Desafío») o permitir que cuente.
- **Observación del profesor:** Se mantiene provisionalmente la separación práctica/desafío. Falta explicar mejor su finalidad y recomendar el desafío cuando el alumno demuestre estar preparado.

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
- La lección dice «Busca parejas de factores. Con la factorización prima puedes combinar exponentes desde cero hasta el máximo» en una sola frase abstracta. [Tras la observación del profesor: la factorización prima SÍ es adecuada para 2.º ESO; se retira la crítica de nivel y se mantiene la de explicación.] La solución solo da «24 = 2³ × 3¹. Divisores: …», sin mostrar parejas (1×24, 2×12…) ni árbol, que es lo que pide el menú #2. [COD] la solución es solo `n = 2^a × 3^b. Divisores: …`; la pista ofrece dos caminos (parejas o potencias) sin desarrollar ninguno. Divisor que falta o sobra → feedback genérico (amplía B2-02).
- **Observación del profesor:** La factorización prima SÍ es apropiada para 2.º ESO (se retira la crítica de nivel). El problema es la explicación abstracta y la falta de un procedimiento sistemático comprensible.

## B2-13 · Divisor repetido se rechaza sin explicación — **Media** [OBS]
- Escribir un divisor repetido («… 24 2») se marca incorrecto con el mensaje genérico. Orden y comas sí se aceptan (positivo). Texto no interpretable → «Escribe los divisores separados por espacios» (buen mensaje específico).

## B2-14 · Desafío del Objetivo 3 y 4: variedad conceptual entre las preguntas — **Baja** [OBS] [COD] (reformulado)
- Observado: el Desafío del Obj. 3 son 3 preguntas (1 divisores + 2 rectángulos) y el del Obj. 4 (1 caminos + 2 patrón de parejas). Cambian los números, no la estructura.
- **Observación del profesor:** las variantes numéricas de una misma estructura son intencionadas y no son defecto por sí mismas.
- **Valoración del auditor:** con 2 tipos por objetivo y 3 preguntas es inevitable repetir un tipo. Cada tipo evalúa una destreza distinta (listar divisores sistemáticamente ≠ contar rectángulos; recorridos por suma ≠ aplicar el patrón), así que la variedad conceptual es suficiente. La limitación real es otra: el banco de variantes es pequeño (ver B2-16) y las preguntas piden solo un número (ver B2-10), lo que limita demostrar comprensión.
- [COD] n de divisores ∈ {12, 24, 36, 48, 72, 144} (`2^a×3^b`, a∈2..4, b∈1..2). Corrige el conjunto anotado antes, que omitía el 144 (visto en «Nueva ronda»).

## B2-15 · «Patrón de parejas»: es aplicación de una regla ya dada, no investigación — **Media** [OBS] [COD] (reformulado)
- **Observación del profesor:** distinguir claramente actividad de aplicación de una regla conocida frente a investigación para descubrir la regla.
- **Aplicación (Aprender/Practicar/Desafío de «Patrón de parejas»):** la lección da n(n−1)/2 antes de pedir «Predice el total para n personas». Hay datos para 3, 4 y 5 personas, pero el alumno ya conoce la regla; es la misma matemática que «Parejas únicas» (Obj. 2). [COD] La pista 2 de la práctica es el texto de la lección: revela la fórmula completa. Sin contexto de mundo (`world:-1`). n ∈ 7..16. Pista 1 («cada nueva persona añade un saludo con cada una de las anteriores») es buena.
- **Investigación (exploración «Descubre el patrón de los saludos»):** es el lugar donde SÍ se descubre; estructura sólida (calcular caso concreto con tabla → «la persona nueva saluda a las anteriores» → elegir la regla). Pero está muy guiada: la regla final es de opción múltiple entre n², n(n−1) y n(n−1)/2, el alumno no la formula ni completa una tabla de casos, y el final es problemático (B2-19).
- **Recomendación (sin aplicar):** etiquetar y separar ambos usos; ofrecer la investigación antes de la fórmula y que la práctica no dé la regla en la pista 2.

## Ampliaciones de hallazgos previos
- **B1-02 (táctil/desbordamiento):** en móvil 390 px el árbol con restricciones mide scrollWidth/clientWidth = 730/332; la rama tachada y hojas quedan recortadas. En iPad 820 px cabe sin scroll. [AUT]
- **B1-09 (offline):** en este entorno las imágenes de Minecraft/Fortnite SÍ cargaron; revisar la suposición de «sin red» (la app depende de imágenes externas). [OBS]
- **B1-03:** el marcador «12» reaparece en respuestas de conteo. [OBS, causa sin confirmar en código]
- **Contextos:** «Real Zaragoza: diseñas un identificador de 2 símbolos», «equipos de un torneo del Real Zaragoza» son decorativos. «Colores de lana y patrones» de Minecraft [SOSP: la lana no tiene patrones; los estandartes sí].

## Positivos Bloque 2
- «Prefiero practicar» funciona (mantiene la pregunta, da pistas; la siguiente sigue siendo Desafío).
- Pistas graduadas (2 niveles + «Ver solución»). Cuadrícula de caminos con acumulados en nodos («35 + 21 = 56»). Superíndices correctos. Sin errores de consola.
- Exploración «Descubre el patrón de los saludos» bien diseñada: 3 preguntas conectadas (6 participantes → «persona nueva saluda a las anteriores» → elegir regla general entre n² y n(n−1)/2), con tabla visual. [AUT] (se completaron P1-P2 y se vio P3; no se terminó el resumen final.)

## B2-16 · Banco de variantes muy pequeño: «Nueva ronda» repite el mismo ejercicio en 4-5 rondas — **Alta** (elevada por el profesor; antes Media) [AUT] [COD]
- **Observación del profesor:** la escasez de variantes contradice el diseño previsto: pocas familias matemáticas con abundantes variantes numéricas y temáticas. Criterio transversal para los bloques siguientes (anotar el tamaño del banco de cada familia).
- [AUT] `b2_cierre_e.py`: 7 rondas seguidas de «Árbol de elecciones» dieron 18, 8, 12, 12, 12(repetido), 8(rep.), 8(rep.). A partir de la ronda 5 aparece «Es una revisión de un ejemplo ya visto» (buena honestidad del sistema).
- [COD] Tipos con pocas variantes: árbol 4 (a,b∈{2,3}, c=2) → 8, 12, 12, 18; árbol con restricciones 4; tabla o árbol 2 enunciados; secuencias 14; parejas e ida y vuelta 9 cada una; divisores 6; rectángulos 12; caminos 12; patrón 10. Además la firma de «ejercicio diferente» incluye la respuesta, así que el ejemplo «diferente» de la lección (B2-06) puede ser casi el mismo.
- **Impacto:** los desafíos y rondas se agotan rápido; el alumno puede memorizar respuestas (8/12/18) en lugar de contar. Relacionado con B2-14 (esto no cuestiona las variantes numéricas en sí).

## B2-17 · Códigos de tres posiciones sin repetición: cobertura insuficiente respecto al menú #6 — **Media** [OBS] [COD]
- El menú pide un candado de 3 ruletas 0–9 sin repetir (10×9×8 = 720, «peor de los casos»). La app tiene «Secuencias sin repetición» con enunciado abstracto («identificador de b símbolos… a símbolos distintos»), b∈{2,3} y a∈4..10: solo 1 de cada 14 variantes es 3 posiciones con 10 símbolos; nunca aparece como taquilla/PIN/dígitos 0–9.
- No hay contraste explícito con el caso **con** repetición (10³ = 1000), que es lo que da sentido a «no repetir». El contexto es decorativo («Real Zaragoza: diseñas un identificador…»).
- Recomendación (sin aplicar): variantes de PIN/candado con dígitos, parejas «con/sin repetición» y pregunta de peor caso.

## B2-18 · Análisis de errores en torneos de ida y vuelta: no existe — **Alta** [OBS] [AUT] [COD]
- El menú #4 pide explicar por qué «6 por 6 = 36» falla en un torneo de ida y vuelta. «Ida y vuelta» solo pide un número (n×(n−1)); no hay ninguna pregunta de analizar un razonamiento ajeno. Solo tiene una explicación opcional sin corrección («Explica tu estrategia», con autoevaluación).
- [AUT] `b2_cierre_f.py`: el error del menú (n×n = 64 con 8 equipos) y el doble recuento (110 con 11 equipos en «Parejas únicas») reciben el mismo mensaje genérico (B2-02). [COD] solo las familias de fracciones tienen detección de errores concretos (`feedback()` con `q.operands`).
- Observación del auditor: el feedback futuro debería decir «una posibilidad es que hayas contado también los encuentros de un equipo consigo mismo» sin afirmar cómo razonó el alumno (en línea con la observación del profesor sobre B2-02).
- Recomendación (sin aplicar): familia de «análisis de un error» con elección entre explicaciones y tipo «¿cuál es el fallo?».

## B2-19 · Exploración «saludos»: cierre confuso, regla final de opción múltiple y progreso inesperado — **Media** [AUT] [SOSP en la causa del progreso]
- **Observación del profesor (matiz):** que una exploración contribuya al indicador de aprendizaje no es necesariamente un error; aprender no debe limitarse a abrir microlecciones. El problema a resolver es doble: (1) el indicador «Aprendizaje» debe tener un significado coherente y comprensible para el alumno (ver B1-07); (2) toda exploración debe terminar con una síntesis de lo descubierto. Se reformula así el «progreso inesperado» de abajo: no se cuestiona que cuente, sino que no se explique.
- [AUT] Al terminar las 3 preguntas el resumen dice «3/3 resueltas · 2 al primer intento válido sin ayuda» y «**Sigue practicando los tipos de ejercicios que te faltan**» (mensaje de práctica, no de exploración) más el aviso de «formas matemáticas» de las prácticas. No hay síntesis de lo descubierto (6 → 15, +7 → 21, regla) ni vuelta a la tabla.
- P3: elegir n(n−1)/2 entre n², n(n−1), n(n−1)/2; errores → feedback genérico; las pistas son poco informativas.
- [AUT] Tras completar solo la exploración, «Mi progreso» muestra «Aprendizaje 2/21» sin haber abierto ninguna lección. [SOSP] la exploración registra firmas como práctica de «Parejas únicas» y «Patrón de parejas» y eso cuenta como «Estoy aprendiendo»; no confirmado leyendo esa rama del código.
- Positivo: la secuencia de preguntas conectadas es buena (ver B2-15).

## Ampliaciones de hallazgos previos (cierre del Bloque 2)
- **B2-01 [COD]:** `visual:{kind:'tree',…}` va siempre en el objeto de pregunta de «Árbol de elecciones»/«con restricciones»; no hay variante sin dibujo ni con árbol incompleto.
- **B2-02 [COD] (transversal):** `feedback()` solo tiene mensajes de error concretos para familias con `q.operands` (suma de denominadores, divisor invertido); el resto, incluido todo Conteo, cae en «Todavía no. Revisa la idea o prueba otra estrategia.» (con su versión en inglés). Ejemplos nuevos de Conteo [AUT]: n×n en ida y vuelta, doble recuento en parejas, a^b en secuencias, a×b en caminos y rectángulos (todos genérico). Primera pista del patrón (P3 de la exploración) y Elegir respuesta también. Seguir anotando aquí otros ejemplos del resto de la app.
- **B2-05 [COD]:** `Introduce una respuesta válida. Usa una fracción, decimal o entero según se pida.` es el mensaje de entrada no interpretable en todas las familias numéricas; el teclado `− / . ,` se muestra en toda pregunta no-lista y no-árbol; [AUT] `inputmode="text"` en las entradas de Conteo (teclado completo en iPad, no numérico).
- **B2-06 [COD]:** el ejemplo «diferente» se genera con `make(id, undefined, [firma])`; la firma de árbol es (a,b,c,restricción) y solo hay 4 → con pocos mundos y 4 posibilidades el ejemplo es casi idéntico (ver B2-16).
- **B2-07 [COD]:** solo los modos `auto`, `global`, `review` y `spaced` suman a «Ya sé hacerlo»; Practicar guarda firmas en `practiced` y solo sube «Aprendizaje». Es coherente con la decisión provisional del profesor; falta explicarlo.
- **B2-08 [COD]:** la pista de «Secuencias» es literalmente «Tras elegir uno, quedan a−1 opciones.»: `a` no aparece en el enunciado (que usa el número real).
- **B2-11 [COD]:** pista de rectángulos «cuenta primero los 1×1, luego 1×2…» frente a solución por líneas «elige dos de las a+1 líneas verticales…».
- **B2-13 [COD]:** la lista se ordena y se compara con `JSON.stringify(q.list)`; un divisor repetido no se elimina.
- **B1-02 (móvil, confirmado de nuevo en B2):** en 390 px el árbol está en un contenedor desplazable (`scrollWidth/clientWidth` = 730/332) y solo se ven 2 de las 3 columnas, **sin indicio visual de que hay que deslizar** (captura `cierre_movil_arbol.png`); un alumno podría contar solo las hojas visibles. En iPad 820 y escritorio 1280 cabe. Matiz de la versión anterior: no es recorte de página (el documento no desborda: 390/390), es un scroll interno.
- **B1-03:** [COD] el marcador del campo es `12` en árboles y `3/4` en todas las demás respuestas numéricas de Conteo ([AUT] confirmado en 4 familias): una fracción como ejemplo en preguntas de conteo. En árboles, 12 es la respuesta correcta en el 50 % de las variantes.
- **Contextos:** además de los anteriores, «Real Zaragoza: tienes 144 piezas iguales» (divisores) y «Barça… zona de entrenamiento» (rectángulos) son decorativos; no aportan significado.
- **B1-09:** confirmado de nuevo que en este entorno las imágenes externas cargan; no se probó el modo sin red en el Bloque 2 (pendiente).

## Positivos adicionales (cierre del Bloque 2)
- **Inglés:** las 9 familias en Practicar (enunciado, error, 2 pistas, solución, botones) están traducidas; búsqueda automática de palabras españolas sin restos [AUT]; los enunciados dinámicos (números, mundo) se traducen bien. Redacción británica coherente («Practise»).
- **Recomendaciones de Nova:** Home pasa de «Te recomiendo: Organizo las posibilidades» a «Vamos a reforzar: Árbol de elecciones» tras equivocarse y pedir ayuda, y se mantiene tras acertar en Practicar y tras conseguir el Obj. 4 (que sigue sin completarse el Obj. 1) [AUT].
- **Mi progreso:** error + ayuda → «Aprendizaje 1/21»; acierto en Practicar → sin cambio en «Ya sé hacerlo»; Desafío 3/3 → «Ya sé hacerlo 1/21», «1/21 objetivos» y «¡Ya sé hacerlo! · 2/2» en el espacio [AUT].
- **Honestidad del sistema:** avisa cuando un ejercicio es una revisión de uno ya visto.
- **Layouts:** tablas, rectángulos, divisores y cuadrículas de caminos no desbordan en 390 px ni en 1280 px; diana táctil ≥ 44 px en todos los botones medidos; sin errores de consola [AUT].
- **Pauta de diseño reutilizable:** las familias de fracciones demuestran que el motor ya admite feedback por error probable (B2-02).

## Cobertura del menú de Conteo MYP 3 (resumen)
1 Menú (árbol) ✓ · 2 Divisores del 72 ✓ parcial (sin método de árbol/parejas guiado, B2-12) · 3 Torneo ✓ · 4 Análisis de error ✗ (B2-18) · 5 Rectángulos ✓ · 6 Códigos ✗/parcial (B2-17) · 7 Rutas ✓ · 8 Excursión con restricción ✓ (árbol con restricciones) · 9 ¿Tabla o árbol? parcial (B2-04, B2-10) · 10 Apretones ✓ (parejas, exploración; regla guiada, B2-15).

---

# BLOQUE 3 — Una cantidad, muchas formas (Espacio 2) · Objetivo 1 «Amplifico y simplifico sin cambiar el valor»
**Entorno B3:** Playwright + Chromium, iPad 820×1180 táctil emulado, español, mundos Videojuegos + Deportes, perfil limpio por prueba, con red. Scripts `auditoria/scripts/b3_*.py`; capturas `auditoria/capturas/b3/`. **Método:** recorrido como alumno (Aprender ×2, explorador, Practicar ×2, Desafío) con respuestas calculadas por el auditor; el código se abrió **después**, solo para confirmar causas. **Referencias consultadas:** `Concepto fracción up and down.pdf` (completo), adecuación MathBits A2-A3-A4 (completo); `Significado fracción.pdf` es un escaneo sin texto extraíble (solo fragmentos de una ficha de papiros/«Bu»; no se hizo OCR); el PDF de MathBits no se releyó (la adecuación lo resume). **Pendiente del Espacio 2:** objetivos 2-4 (no tocados). Las observaciones del profesor sobre B2-16 y B2-19 ya están aplicadas arriba.
**Estructura observada:** el objetivo tiene 2 tipos («Amplificar», «Simplificar»), una exploración («Explora: la misma cantidad» → un explorador libre) y la lección «Aprende con Nova» de cada tipo, que **incluye el mismo explorador** más una pregunta.

## B3-01 · El objetivo se reduce a un procedimiento: rellenar un hueco o simplificar, sin representación previa, contexto ni pregunta de comprensión — **Alta** [OBS] [AUT] [COD]
- **Qué vive el alumno:** en Practicar (y en las dos preguntas respondidas del Desafío) solo hay dos enunciados: «Completa el numerador/denominador: 2/5 = 8/□» y «Simplifica completamente 12/20». Sin dibujo, sin etiqueta de contexto ni tema (aunque se eligieran Videojuegos y Deportes), sin magnitud ni unidad («¿4/6 de qué?»). El dibujo (Antes/Después, barra 0–1) aparece **solo tras acertar o ver la solución**. Nunca se pide justificar, reconocer si dos fracciones son equivalentes, comparar, ni ver el efecto de amplificar en la barra. Muestra: 10 cargas de cada tipo [AUT] y Desafío parcial: se respondieron las 2 primeras preguntas (amplificar y «3/3»); la tercera (−15/9) se vio pero no se respondió.
- **Contraste con el objetivo declarado** («comprensión profunda del significado», no solo procedimientos) y con la prioridad del marco (invariancia del valor; partes del mismo tamaño; conectar con suma/resta): lo único conceptual es la frase «Cambia la partición, no el valor» y el explorador de la lección; el ejercicio no comprueba que se haya entendido. Es posible resolverlo con el atajo «multiplica/divide por lo mismo» sin ningún significado de fracción.
- **[COD]** `def('equiv',…)`: `world:-1` (sin tema), `visual:{kind:'equivalence'}` solo se dibuja al finalizar; `d∈2..6`, `n∈1..d−1` (**siempre propia, positiva y ≤ 1**), `k∈2..4`; `def('reduce',…)`: `F(ri(1,5),ri(2,6))`×`k∈2..5` (o `signed()` 1 de cada 4).
- **Impacto:** el objetivo puede «conseguirse» sin haber visto nunca una equivalencia en una representación; no aparecen fracciones impropias al amplificar, ni unidad de referencia, ni áreas.
- **Recomendación (sin aplicar):** (a) mostrar la barra/área **antes** de responder en una parte de las variantes; (b) añadir tipos de pregunta: «¿cuál de estas es equivalente a…?», «completa para tener el mismo denominador», «dibuja/colorea la misma parte con otra partición», «¿por qué 4/6 y 8/12 son la misma cantidad?» con modelo de respuesta; (c) magnitud explícita («2/5 de la barra de energía»); (d) variantes con impropias y con unidad distinta (puente a Obj. 2-3).
- **Observación del profesor (prioridad Alta, se mantiene):** deben **coexistir** ejercicios procedimentales, reconocimiento de equivalencias, construcción de representaciones y detección de errores; no se pretende eliminar la práctica directa, sino complementarla.
- **Prueba de aceptación:** al menos una pregunta del objetivo no se resuelve solo manipulando números (p. ej. se muestra la barra y hay que elegir/crear la fracción equivalente) y su feedback remite a la representación.

## B3-02 · «Explora: la misma cantidad»: manipulación libre sin tarea ni síntesis — **Alta** (elevada por el profesor; antes Media) [OBS] [COD]
- **Observación del profesor:** conservar la referencia fija y la manipulación libre, pero añadir una pequeña **exploración guiada con predicción, comprobación y síntesis**. La exploración debe tener una finalidad matemática.
- **Qué vive el alumno:** «Explora equivalencias» muestra el mismo explorador de la lección, sin pregunta, meta ni cierre: pulsar ×k/÷k y leer «4/6 → 8/12 · Multiplicaste ambos por 2. Todavía puedes simplificar.» + el texto fijo «Fíjate: el área morada sigue siendo la misma…». No hay «¿qué cambia y qué no?», ni «encuentra una fracción equivalente con denominador 12», ni conclusión («Cambian numerador y denominador; la parte pintada y el valor no»). Es coherente con la observación del profesor sobre B2-19: **una exploración necesita una síntesis final**; aquí ni siquiera hay un final, solo «Volver».
- **Positivo clave (conservar):** la fracción de referencia permanece **fija** tras amplificar/simplificar (comprobado ×2, ×3, ÷2, ÷3; barra superior intacta, `Mismo valor`), la subdivisión cambia y la parte pintada coincide exactamente (captura `o1_explora_muchas_partes.png`), ÷k solo se activa si es exacto y avisa «Ya es irreducible». Es exactamente el comportamiento pedido por el marco.
- **Limitaciones [COD]:** (1) solo 6 muestras fijas `[4,6],[6,8],[3,9],[8,12],[2,5],[5,10]` que «Otro ejemplo» recorre en ciclo (6 cargas = 6 referencias; la 7.ª repite); (2) `labData()` **exige 0 < n < d** → no admite impropias, negativas ni 1; (3) tope silencioso `d ≤ 60`: tras ×2·×3·×2 (36/54) los ×k quedan atenuados sin mensaje ni `title`/`aria` ([AUT] `title=''`, sin `aria-disabled`); (4) el alumno no elige la fracción; (5) el factor no se muestra en la barra (solo en una línea de texto); (6) la barra única 0–1 es el único modelo: sin áreas ni unidad que cambie.
- **Recomendación (sin aplicar):** dar a la exploración 2-3 preguntas conectadas y una síntesis (como en la exploración de saludos, B2-15) y permitir que el alumno introduzca la referencia; explicar el tope («Con más de 60 partes la barra no se distingue»).

## B3-03 · Feedback y pistas del objetivo: errores típicos reciben el mensaje genérico; las pistas no son graduadas ni remiten al explorador — **Media** [AUT] [COD] (amplía B2-02)
- **Observación del profesor:** distinguir **errores matemáticos** de **errores de introducción de la respuesta**. Escribir la fracción completa cuando se pide solo un término puede indicar comprensión matemática y una confusión sobre el formato: no debería tratarse como error de concepto ni mezclarse con el aditivo. (Pendiente de decidir si cuenta como intento: ver regresión 3 del marco.)
- [AUT] `b3_o1_formato_amplificar.py`: en «1/2 = □/4» (correcta 2) el error aditivo **3**, copiar el término dado **4** y escribir la fracción entera **2/4** → siempre «Todavía no. Revisa la idea o prueba otra estrategia.» (mismo resultado en «4/5 = □/15» con 14, 15 y 12/15). En Simplificar, un equivalente **sin reducir** (10/15) sí recibe mensaje propio («El valor es correcto, pero la fracción aún se puede simplificar…», positivo), pero un valor distinto o un decimal no equivalente (0.6667) → genérico (`b3_o1_formato_simplificar.py`). Un dato erróneo típico de simplificar (dividir solo un término, «3/3» para 10/15) tampoco se diferencia.
- **[COD]** `feedback()` solo distingue errores con `op ∈ {+,−,÷}`; `op:'amplify'` no tiene rama. Escribir la fracción completa cuando se pide un término es un fallo de formato plausible que se trata como error matemático y gasta intento.
- **Pistas [AUT]:** amplificar: 1.ª «Multiplica los dos términos por el mismo número.» → 2.ª repite la definición de la lección → «Ver solución» (`4 × 3 = 12; 5 × 3 = 15`). Nunca se orienta el paso clave («¿por cuánto se multiplicó el denominador?»). Simplificar: 1.ª «Busca un divisor común…», 2.ª definición. **No hay enlace al explorador** desde Practicar (el botón «Repasar fracciones equivalentes» solo existe en suma/resta, `['add','sub']`), aunque el explorador sería la ayuda natural.
- **Recomendación (sin aplicar):** mensajes de «posible error» sin afirmar causa («¿Has sumado el mismo número a los dos términos? Las fracciones equivalentes se obtienen multiplicando»); pista 2 con el factor guiado («¿Cuántas veces cabe 5 en 15?»); botón «Abrir explorador» en las pistas de equivalencia.
- **Prueba de aceptación:** `4/5 = □/15` con 14 produce un mensaje que menciona multiplicar frente a sumar, y la segunda pista habla del factor 3.

## B3-04 · Banco del objetivo: una sola estructura por tipo, sin tema y con casos triviales — **Media** [AUT] [COD] (criterio de variedad del profesor, ver B2-16)
- Amplificar: 15 fracciones × 3 factores × (numerador/denominador) ≈ 90 variantes numéricas, **una única estructura** y **sin tema** (`world:-1`): 9 distintos en 10 cargas [AUT]. Simplificar: ≈ 20 fracciones × 4 factores; **≈ 12 % son n/n** (3/3, 4/4, 5/5; vistos 3/3 ×3 en el Desafío y 4/4 en la comprobación de la lección) con respuesta «1», muy poco informativos; 15/10, 25/10 sí aparecen (positivo). Los negativos solo aparecen en el 25 % de `signed()` y algunos Desafíos (p. ej. −15/9) sin dibujo.
- La numérica es suficiente; lo que falta es **variedad temática y de formato** (el criterio del profesor: pocas familias, muchas variantes numéricas **y temáticas**). El único contexto del espacio es decorativo/ausente: «¿4/6 de qué?».
- **Observación del profesor:** **no eliminar** las fracciones n/n (entender que representan una unidad es importante); moderar su frecuencia en simplificación. Incorporar impropias y negativos de forma equilibrada. No forzar contextos temáticos cuando el ejercicio directo sea más útil. Negativos: valorar especialmente la **recta numérica**; impropias positivas: **varias unidades de igual tamaño**.
- **Recomendación (sin aplicar, ajustada):** limitar n/n a una frecuencia baja y acompañarlo de una pregunta explícita («¿es 5/5 una fracción irreducible?») («¿es 5/5 una fracción irreducible?»), añadir contextos con unidad (energía de un videojuego, distancia recorrida) y variantes mostrando la barra.

## B3-05 · Redacción del explorador: «área morada» sobre una barra de longitud — **Baja** [OBS]
- **Observación del profesor:** mantener la distinción entre longitud, área, forma y cantidad representada.
- El mismo cuadro dice «La **longitud** total y la parte coloreada no cambian» y, debajo, «el **área** morada sigue siendo la misma». La barra es una longitud (0–1). El marco pide no confundir longitud, área y forma. Además «Esto nos permite usar partes del mismo tamaño al sumar o restar» es una afirmación sobre algo que aún no ha visto (puente a suma/resta correcto pero sin ejemplo).
- Recomendación (sin aplicar): una sola magnitud por texto; si se mantiene el puente, añadir un microejemplo: «¿Cómo sumarías 1/2 + 1/3 si las partes no son iguales?».

## Ampliaciones de hallazgos previos (Bloque 3, objetivo 1)
- **B1-07:** en la pantalla del objetivo «Ejercicios diferentes a la primera y sin pistas: **0/3** (mínimo; uno de cada tipo)» con **solo 2 tipos**: el 3 equivale a las 3 preguntas del Desafío (1 de amplificar + 2 de simplificar), pero la frase «mínimo 3, uno de cada tipo» no lo dice [OBS].
- **B1-03/B2-05 (placeholder):** el campo de las dos familias lleva `placeholder` vacío o no hay (campo «Número que falta»/«Tu respuesta»); `inputmode="text"` también aquí [AUT]. No se repite el ejemplo falso `3/4`: **mejora respecto a Conteo** (un aspecto positivo).
- **B2-02:** ver B3-03 (nuevos ejemplos: aditivo, copiar denominador, fracción entera).
- **B2-16:** ver B3-04 (tamaño de banco y ausencia de variantes temáticas del Obj. 1).
- **B2-19 / observación del profesor:** el explorador del objetivo 1 carece de cierre (B3-02).

## Positivos Bloque 3 (objetivo 1)
- Explorador **de calidad**: referencia fija, `Mismo valor`, ×k/÷k con `4/6 → 8/12 · Multiplicaste ambos por 2`, barra proporcional exacta hasta 36/54, ÷k solo activo si es exacto, aviso «Ya es irreducible» [OBS] [AUT]. Sin errores de consola. Sin desbordamiento en iPad (scrollWidth 820).
- Lección con «Ver un ejemplo resuelto diferente»: muestra **Antes/Después** con barra y el paso («Divide ambos entre 2»), buen modelo de resolución [OBS].
- Validación **correcta de formato**: `−3.0` para −9/3 → «El valor es correcto. Escríbelo como fracción irreducible»; `3/−1` aceptado con la nota de convención («Se prefiere que el denominador sea positivo: −3»); `1` aceptado para 3/3 (y `1/1`); equivalente no reducido → «el valor es correcto, pero la fracción aún se puede simplificar» (`assess()` + `check()`) [AUT].
- Simplificar sin reducir (10/15 → «el valor es correcto, pero aún se puede simplificar») sí tiene mensaje específico (`b3_o1_formato_simplificar.py`).
- Tras 2 pistas aparece «Ver solución» y «Ahora observa la solución y prueba otro ejemplo» (no castiga) [AUT]. Enlaces «Practicar amplificación/simplificación» desde el explorador [OBS].
- La lección enlaza «Practicar»/«Ir al desafío» tras una respuesta [OBS].

---

# BLOQUE 3 — Una cantidad, muchas formas (Espacio 2) · Objetivo 2 «Entiendo qué representa una fracción»
**Prueba:** iPad 820×1180, español, Videojuegos + Deportes. Recorrido como alumno (Aprender ×3, Practicar ×3 con 8 cargas por tipo, pistas, solución, errores plausibles) y después lectura acotada de `def('meaning')`, `def('part')`/`partQ`, `def('wholecheck')`. Referencia: «Significado fracción.pdf» (escaneado; 5 páginas renderizadas a imagen y revisadas visualmente, sin OCR). **No probado:** Desafío de este objetivo (ni jugado ni observado: solo se conoce su composición por la pantalla del objetivo y por código), inglés, otros dispositivos. «Significado fracción.pdf» **no** se había consultado visualmente en el objetivo 1; sí en este.
**Qué plantea la referencia (páginas vistas):** (1) figura sombreada cuya fracción hay que dar respecto de una unidad dibujada, con «Representa 11/10»; (2) un papiro troceado en 5 partes: «si mide 5/3 u, a) dibuja 1u, b) dibuja un papiro de 3/4 u»; (3) cuatro figuras irregulares (triángulo 1/4, figura en T 4/9, figura en L 7/3, rectángulo 5/2) con «1 = ?». Es decir: **representaciones geométricas, unidad que hay que identificar o reconstruir, fracciones impropias y partes iguales en área aunque no en forma.** Nada de esto aparece en el objetivo 2 de la app.

## B3-06 · El objetivo no usa ninguna figura: los tres tipos son enunciados de texto y las prioridades 2, 3, 4, 5, 6, 7 y 8 quedan sin cubrir — **Alta** [OBS] [AUT] [COD]
- **Observación del profesor (se mantiene Alta):** las representaciones deben participar activamente en el aprendizaje y en las preguntas, pero **no todos** los ejercicios necesitan dibujo; además el alumno debe aprender a **construir una representación a partir de un enunciado**.
- **Dónde:** Espacio 2 → objetivo 2 → Aprender y Practicar (observado); Desafío solo por código.
- **Evidencia [OBS][AUT]:** en 24 cargas de Practicar y 3 lecciones **no se vio ninguna figura antes de contestar**. Solo «Parte de una unidad» dibuja, y únicamente **después** de «Ver solución» (no se comprobó tras un acierto directo), una barra de n partes **iguales y rectangulares** (`visual:{kind:'bar'}` en `partQ`, captura `o2_t1_solucion.png`). «Significados» y «La unidad de referencia» no tienen figura en ningún momento (`o2_aprender_0.png`, `o2_aprender_2.png`). La igualdad de las partes se **afirma en el texto** («zonas de igual área»), nunca se comprueba ni se pone en duda.
- **Cobertura frente a las 10 prioridades:** (1) numerador/denominador: solo por el texto de la lección, sin pregunta que lo discrimine; (2) partes iguales respecto de la magnitud: **no**; (3) igualdad de área frente a forma: **no** (aparece la palabra «área», pero nunca dos partes de formas distintas e igual área); (4) unidad de referencia: solo B3-07; (5) fracción > 1: **no** se pregunta ninguna (todos los n<d salvo los casos de B3-07); (6) fracción como número: **no** (sin recta, sin comparación); (7) misma fracción, unidades distintas = cantidades distintas: **no**; (8) visual-verbal-simbólica: **no** hay paso de una a otra; (9) contextos: medida y reparto solo como etiqueta en «Significados»; (10) puente a reconstruir la unidad: **no**.
- **Atajos [AUT]:** «Parte de una unidad» se resuelve copiando del enunciado («2 de 7 zonas» → 2/7); no hay que mirar nada ni contar. «¿Qué fracción está coloreada?» aparece sin nada coloreado a la vista.
- **Impacto:** el alumno puede completar el objetivo sin haber visto nunca una fracción como figura, sin saber que las partes deben ser iguales en la magnitud, y sin que se detecte el error típico «cuento partes sin mirar su tamaño». Contradice el diseño previsto (comprensión profunda del significado) y la referencia escaneada.
- **Causa [COD]:** `partQ` es la única familia con `visual` y solo con barras de ancho uniforme; `meaning` y `wholecheck` son `Q(...)` sin `visual`.
- **Propuesta (sin aplicar):** (a) figura visible **antes** de contestar: rectángulo/círculo/L/triángulo y barra de longitud, con partes iguales en área aunque distintas en forma y partes desiguales «trampa»; (b) preguntas «¿está bien dividida?»/«¿qué fracción es?» con la unidad señalada; (c) fracciones > 1 con **varias unidades de igual tamaño** y recta numérica para fracciones como número (criterio del profesor, B3-04); (d) un tipo de «mismo dibujo, distinta unidad».
- **Prueba de aceptación:** cada tipo muestra una figura antes de responder; al menos una pregunta con partes de formas distintas e igual área y otra con partes desiguales; al menos una con fracción >1.

## B3-07 · «La unidad de referencia» solo calcula una división exacta: el concepto de la lección no se trabaja nunca — **Alta** [AUT] [COD]
- **Observación del profesor (se mantiene Alta):** trabajar tanto **una misma cantidad respecto de unidades diferentes** como **una misma fracción aplicada a unidades de tamaños diferentes**; incorporar resultados propios, impropios y enteros.
- **Dónde:** objetivo 2 → «La unidad de referencia» (Aprender/Practicar observados; Desafío solo por código).
- **Evidencia [AUT]:** en 8 cargas siempre «un tramo mide X m; ahora la unidad mide Y m; ¿cuántas unidades representa?» y la solución es `X ÷ Y = n` entero (4, 2, 4, 5, 3…). La lección promete «la misma cantidad puede ser una fracción distinta si cambia la unidad. Una fracción puede superar 1», pero **no hay ninguna pregunta con resultado fraccionario ni >1 no entero, ni con dos unidades sobre la misma cantidad**. La solución mostrada es «12 ÷ 3 = 4»; el alumno puede acertar sin usar la palabra fracción ni la idea de unidad.
- **Causa [COD]:** `wholecheck`: `n=ri(2,5), d=ri(2,4)`, enunciado con `n*d` y `d`, respuesta `n` (≤12 combinaciones, todas enteras).
- **Errores sin feedback [AUT]:** `3/12` (cociente invertido: unidad entre tramo), `9` (resta), `36` (producto), `12` (repite el dato) → todos «Todavía no. Revisa la idea o prueba otra estrategia.» (ver B2-02, B3-03). El alumno que invierte el cociente —confusión central entre unidad y cantidad— no recibe pista.
- **Pista inadecuada [AUT]:** «La unidad no tiene por qué ser toda la figura» aparece en un ejercicio **sin figura**.
- **Aceptación [AUT]:** `12/3` se acepta como 4 (valor correcto), sin aviso: razonable.
- **Propuesta (sin aplicar):** preguntar por la fracción («¿qué fracción de la unidad es el tramo?») con tramo y unidad no múltiplos (6 m respecto de 4 m → 3/2), y pares «misma cantidad, dos unidades» (6 m es 3/2 de 4 m y 1/2 de 12 m); incluir cociente invertido en el feedback («has dividido la unidad entre el tramo»).
- **Prueba de aceptación:** existe al menos una pregunta cuyo resultado no es entero y otra que compara dos unidades.

## B3-08 · «Significados de la fracción»: se acierta por palabra clave, hay casos ambiguos y la lección menciona un significado que no existe como opción — **Media** [AUT] [COD]
- **Observación del profesor:** reconsiderar el planteamiento de la familia. El objetivo **no** es memorizar etiquetas (operador, medida, reparto); es **interpretar y utilizar** las fracciones en esas situaciones. Las etiquetas pueden formar parte de la explicación, no ser el contenido principal de las preguntas. (Las propuestas de abajo se leen a esta luz: preferir «calcula/usa/interpreta» antes que «nombra».)
- **Evidencia [AUT]:** solo hay 4 enunciados (uno por significado) y cada uno se reconoce por el verbo: «Tomas n de d piezas iguales…» → *Parte de un todo*; «Repartes n litros entre d personas» → *Reparto*; «Reduces la longitud… a n/d de la original» → *Operador*; «n m es la longitud… la expresas como n/d de una unidad de d m» → *Medida*. Solo cambian números (n 2–5, d 6–9) y escena (Zaragoza/Minecraft); las opciones se barajan (positivo) pero la respuesta no exige entender la fracción.
- **Ambigüedad:** «4 m es una longitud… 4/6 de una unidad de 6 m» es medida, pero también parte de la unidad; «Repartes 2 L entre 9» es también un cociente 2÷9. Un alumno que razona bien puede equivocarse y recibe «Todavía no» sin más.
- **Desajuste:** la lección dice «medir, repartir, **comparar**, representar una parte o actuar sobre una cantidad», pero «comparar» no es opción ni pregunta.
- **Solución/pista [AUT]:** pista única «¿Mides, repartes, seleccionas o transformas?»; la solución es solo la palabra (p. ej. «Medida»), sin razonar por qué (captura `o2_t0_solucion.png`). La «Calculadora de comprobación» aparece también en esta pregunta de elegir etiqueta [AUT].
- **Causa [COD]:** `def('meaning')`: `cases` de 4 plantillas indexadas por `k=ri(0,3)`.
- **Propuesta (sin aplicar):** que la tarea sea **interpretar** (qué representa «3/5» en una frase dada: parte, cociente, razón, operador) con justificación mediante una figura o dato, no solo etiquetar; añadir «comparar» o quitarlo; pedir una frase del alumno cuando sea posible (selección múltiple de «¿cuál describe…?»).
- **Prueba de aceptación:** ≥3 contextos distintos por significado y ninguno con una palabra clave que delate la respuesta.

## B3-09 · Microlecciones, ejemplo resuelto, pistas y solución sin contenido explicativo en el objetivo 2 — **Alta** [OBS] [AUT] (amplía B2-02, B3-03; contraste con el explorador del objetivo 1)
- **Observación del profesor (se mantiene Alta):** las microlecciones deben enseñar mediante ejemplos, representaciones, explicaciones y pequeñas comprobaciones. Una respuesta desnuda o una igualdad tautológica **no** es una solución explicada.
- **Evidencia [OBS][AUT]:** cada «Aprende con Nova» son **una frase** y una pregunta; sin figura, sin explorador (`o2_aprender_*.png`). El «Ver un ejemplo resuelto diferente» muestra otro enunciado y su respuesta desnuda: «Parte de un todo» / «2/2 = 1» / «6 ÷ 3 = 2» (sin el Antes/Después con barra que sí tenía el objetivo 1). La solución de «Parte de una unidad» es **«2/7 = 2/7»**, una tautología (`o2_t1_solucion.png`). Las dos pistas de «Parte de una unidad» son la misma frase que la lección («El denominador indica el total de partes iguales» / «…cuántas partes iguales forman la unidad; el numerador, cuántas tomamos»); la de «Unidad» es la de B3-07.
- **Errores plausibles de «Parte de una unidad» sin feedback [AUT]** (enunciado «3 de 4 zonas»): `4/3` (invertida), `3/1` (coloreadas entre sin colorear), `3` (solo numerador), `4` (solo denominador), `0,5` → todos «Todavía no. Revisa la idea…». `3 de 4` → «Introduce una respuesta válida» (error de formato, bien separado; ver B3-03).
- **Impacto:** el alumno que no entiende qué es numerador/denominador recibe la misma definición dos veces, sin figura ni ejemplo, y una solución que no enseña. Es justo el objetivo que más necesita el apoyo visual.
- **Propuesta (sin aplicar):** ejemplo resuelto con figura y dos pasos («cuenta partes iguales → denominador; cuenta las tomadas → numerador»); feedback específico para `d/n` («has puesto las partes tomadas debajo»), `n/(d−n)` («has comparado con las no coloreadas») y solo-un-término; solución explicada con la figura.
- **Prueba de aceptación:** cada error anterior produce un mensaje distinto y el ejemplo resuelto incluye figura.

## B3-10 · «Parte de una unidad»: solo 5 datos reales en toda la app, el de Deportes es 2/2, y solo hay fracciones propias — **Alta** (elevada por el profesor; antes Media) [AUT] [COD] (ver B2-16, B3-04)
- **Observación del profesor:** el problema es la falta de diversidad matemática y contextual. Conservar los datos reales adecuados y con fuente, pero **complementarlos con situaciones hipotéticas coherentes y generadores paramétricos**. No imponer una frecuencia exacta de n/n sin justificarla pedagógicamente (la cifra «n/n ≤ 1 de cada 8» de abajo es solo orientativa).
- **Evidencia [AUT]:** 8 cargas = 7 distintas, pero 2 de 8 son el mismo dato real «Real Madrid 2, Dortmund 0… Parte: 2 goles. Total: 2 goles» (→ **2/2 = 1**). `facts` solo tiene 5 entradas (LEGO 4/12, Pikachu 90/320, Charizard 100/534, Juegos del Hambre 2/24, Champions 2/2); en un mundo con 1 dato, ese dato sale en ~2 de cada 3 cargas (`ri(0,2)!==0`). Para Deportes es siempre 2/2.
- **Matiz:** el profesor pide **no eliminar** n/n (representa una unidad) pero moderar su frecuencia; aquí la frecuencia es muy alta para Deportes y la pregunta («¿qué fracción irreducible…?») no se centra en que 2/2 es la unidad completa. Además «2 goles de 2 goles» confunde: el total es solo los goles del Madrid, no los del partido.
- **Procedimiento:** el resto de cargas son «n de d zonas» con 3≤d≤10, n<d (siempre propia), la respuesta es copiar la pareja del enunciado.
- **Propuesta (sin aplicar):** más datos por mundo; incluir de forma equilibrada n/n con pregunta explícita de unidad, impropias (varias unidades iguales) y fracción como número; evitar «total» ambiguo.
- **Prueba de aceptación:** ≥5 datos distintos por mundo o plantillas paramétricas; n/n ≤ 1 de cada 8 cargas.

## B3-11 · Detalles menores del objetivo 2 — **Baja** [AUT] [COD]
- **Observación del profesor:** de acuerdo; los problemas de placeholder y de herramientas innecesarias se integran en los hallazgos transversales (B1-03/B2-05 para placeholder; la calculadora en preguntas conceptuales se trata como herramienta no pertinente junto a B3-09).
- «**Un tramo de un tramo de entrenamiento del Real Zaragoza** mide 6 km»: duplicación en la plantilla de `wholecheck` (`Un tramo de ${s[0]}` con `s[0]` ya «un tramo de…») [AUT].
- El campo de respuesta lleva `placeholder="3/4"` en «La unidad de referencia» (respuesta entera) y en «Parte de una unidad» [AUT] (ya señalado como patrón en B1-03/B2-05; aquí además sugiere una fracción con 3/4 en una pregunta cuya respuesta es entera).
- «Calculadora de comprobación» presente en preguntas conceptuales de elegir etiqueta [AUT].

## Ampliaciones de hallazgos previos (Bloque 3, objetivo 2)
- **B2-02 / B3-03:** ver B3-07 y B3-09 (cociente invertido, resta, solo un término, `d/n`, `n/(d−n)` con mensaje genérico).
- **B2-16 / B3-04:** ver B3-08 y B3-10 (4 plantillas para «Significados», 5 datos reales para «Parte de una unidad», 12 combinaciones para «Unidad»).
- **B1-07:** la pantalla del objetivo muestra «0/3 (mínimo; uno de cada tipo)» con **3 tipos** = 3 preguntas del Desafío (misma lectura que en el objetivo 1); Desafío no recorrido en este objetivo.
- **B3-02 / observación del profesor sobre explorar:** este objetivo **no tiene exploración alguna**; la propuesta guiada (predicción–comprobación–síntesis) podría aprovecharse aquí para la igualdad de partes y la unidad.
- **B3-03 (formato vs. error matemático):** `3 de 4` → «Introduce una respuesta válida»: mensaje de formato distinto del de error de concepto (si consume intento no se verificó).

## Positivos Bloque 3 (objetivo 2)
- Las opciones de «Significados» se **barajan** en cada carga [AUT]; mundos Deportes/Videojuegos presentes en los tres tipos [AUT].
- El texto «zonas de **igual área**» y «partes iguales» aparece en los enunciados y en las pistas: la terminología es correcta [OBS].
- «Parte de una unidad» dibuja una barra con n/d exactas al revelar la solución [OBS]; `12/3` se acepta como 4 [AUT].
- Los datos de LEGO/Pikachu/Hunger Games/Champions llevan fuente enlazada (`src`) [COD].

## Observación pedagógica global del objetivo 2
Los tres tipos pasan de una **etiqueta** («¿qué uso?»), a **copiar** un par de números y a **dividir** un tramo, sin figura ni unidad dibujada. Para llegar al objetivo 3 («Reconstruyo la unidad») el alumno necesita: identificar la unidad en una figura, ver partes iguales de formas distintas, fracciones > 1 con varias unidades y la pregunta «¿qué pasa si la unidad cambia?». Nada de esto está entrenado todavía; las familias del objetivo 3 (`upbar`, `uparea`, `uptarget`, `uptriangle`) heredarán el vacío.


# BLOQUE 3 — Una cantidad, muchas formas (Espacio 2) · Objetivo 3 «Reconstruyo la unidad»
**Entorno B3-O3:** Playwright + Chromium, iPad 820×1180 táctil, español, mundos Videojuegos + Deportes, perfil limpio por prueba. Scripts `auditoria/scripts/b3_o3_*.py`; capturas `auditoria/capturas/b3/o3_*`. **Método:** recorrido como alumno (pantalla del objetivo, Aprender ×5, herramientas, construcciones válidas/erróneas, pistas, soluciones, ejemplo resuelto, exploración completa); el código se abrió **después** (`upQ`, `visual()`, `assess()`, `exploreItems(5)`). **No ejecutado por interacción:** Desafío (5 preguntas; solo conocido por pantalla y código). Referencia directa: 5 páginas de «Significado fracción.pdf» (papiro 5/3 u con «dibuja 1 u» y «dibuja 3/4 u»; triángulo 1/4; figura en T 4/9; figura en L 7/3; rectángulo 5/2; todas con «1 = ?») y el artículo up and down.
**Estructura:** 5 tipos — `upbar` «Reconstruir una longitud», `uparea` «Reconstruir una superficie», `uptarget` «De una fracción a otra», `uptriangle` «Unidad a partir de un triángulo», «Reconstruir otra superficie» (fracción décimos) — más la exploración «Reconstruye una unidad». Pantalla del objetivo: «0/5 (mínimo; uno de cada tipo)» (coherente con 5 tipos; cf. B1-07).

## B3-12 · Atajo de un solo término: los cinco tipos se aciertan sin mirar la figura dada ni usar el razonamiento «up and down» — **Alta** [AUT] [COD]
- **Qué se probó (iPad):** introducir solo el denominador `b` (longitud), `2·b` (superficie y triángulo), `b·numerador del objetivo` («De una fracción a otra») o el numerador del objetivo (5.º tipo) devolvió «¡Correcto!» en los cinco tipos, **sin usar la figura ni el numerador de la fracción dada**.
- **[COD]** `upQ(w,kind)`: `a=pick([3,4,5,7]); b=pick([2,3,4,5,6,9])`; la respuesta es `b` (`upbar`), `2b` (`uparea`, trozo=2 casillas), `b·h` (`uptarget`), `2b` (`uptriangle`, `a=1`) o `h` (5.º). El tamaño de la figura dada (`a·trozo`) **nunca interviene** en la respuesta: es un dato decorativo.
- **Impacto:** el procedimiento que se quiere enseñar (hallar 1/n a partir de la parte dada y recomponer la unidad) es **innecesario**; un alumno que detecta el patrón «la respuesta es el denominador (o su doble)» acierta sin comprender. La figura dada tampoco condiciona si la unidad es mayor o menor que ella (a<b / a>b), por lo que no se trabaja «ampliar o reducir».
- **Recomendación (sin aplicar):** que la respuesta dependa de ambos términos y del tamaño de la figura (p. ej. figura de 6 cuadrados para 3/4 o 12 para 6/4 de modo que la figura NO sea ni `a` ni `2a` fijo), variar el trozo (1, 2, 3 casillas), pedir la unidad y también una fracción de ella con trozo distinto del visible; incluir preguntas de «¿es la figura mayor o menor que la unidad?» antes de construir.
- **Prueba de aceptación:** dos ejercicios con la misma fracción y figuras distintas tienen respuestas distintas; ningún atajo de un término supera 5 cargas seguidas.
- **Observación del profesor (se mantiene Alta):** la figura debe aportar información matemáticamente necesaria; incluir misma fracción con magnitudes distintas y misma magnitud con fracciones distintas; variar el tamaño de la fracción unitaria. No se eliminan los ejercicios sencillos iniciales: se trata de que el objetivo completo no pueda superarse con un atajo.

## B3-13 · Cobertura frente a «Significado fracción.pdf»: faltan figuras en T, L gruesa, rectángulo 5/2, subdivisión previa y la construcción «3/4 de u» a partir de 5/3 de u — **Alta** [OBS] [COD]
- **Familias de la app:** longitudes siempre como barra horizontal de segmentos; superficies siempre una «L de una casilla de grosor» (gancho) o un triángulo rectángulo de 2 casillas; fracciones `a/b` con `a∈{3,4,5,7}`, `b≤9`, `a≠b`.
- **Ideas del PDF no cubiertas [COD/OBS]:** (1) figuras irregulares con varias partes iguales sin cortes visibles (T/martillo 4/9, L 7/3, rectángulo 5/2) → el alumno debe **subdividir** antes de contar; (2) unidad mayor y menor que la figura **con consecuencias visibles**; (3) papiro: a partir de 5/3 u, **dibuja 1 u** y luego **dibuja 3/4 u** (construir una fracción **no unitaria con denominador distinto** de la unidad); en `uptarget` el objetivo es `b·h` y se escribe sin simplificar (h/d con d∈{2,3}), siempre múltiplo entero de la pieza `1/b`; (4) triángulos: solo `1/b` con área=2 casillas, sin variar el triángulo; (5) ninguna pregunta pide **construir una representación a partir de un enunciado** (solo elegir cuántas casillas: ver B3-17) [nota del profesor en B3-06].
- **Impacto:** el objetivo declarado (reconstruir la unidad con impropias, figuras irregulares y subdivisiones) se reduce a una división exacta; lo que el PDF trata como razonamiento geométrico es aquí aritmética.
- **Recomendación (sin aplicar):** añadir una familia con figuras irregulares (T, L gruesa, rectángulo) donde el alumno elija cuántas subdivisiones hacer; una familia «de una fracción a otra» con fracciones no unitarias (papiro 5/3 → 3/4 u); una pregunta «¿la unidad es mayor o menor que la figura?» y «¿por qué?».
- **Prueba de aceptación:** cada idea matemática de las cinco páginas del PDF aparece en al menos una familia o variante.
- **Observación del profesor (se mantiene Alta):** recuperar figuras irregulares, subdivisiones y la construcción de una fracción a partir de otra con denominador diferente; aprovechar la conexión con las equivalencias del objetivo 1.

## B3-14 · Todos los errores típicos reciben «Todavía no. Revisa la idea o prueba otra estrategia.», incluido devolver la figura dada o añadir/quitar una casilla — **Alta** [AUT] [COD] (amplía B2-02, B3-03)
- **Probado (iPad, 5 tipos):** respuesta = figura dada (p. ej. 14 casillas para 7/5, que **excede** la unidad), una casilla más/menos, solo la unidad fraccionaria `1/b`, resta aditiva `a+(b−a)`, solo el denominador (en un tipo de longitud), `c/e` aplicado a la figura dada, unidad sin aplicar `c/e`, numerador del objetivo: **todos** muestran el mismo mensaje genérico.
- **Impacto:** el alumno no sabe si falla en la **identificación de la unidad**, en la **fracción unitaria**, en el **escalado** o en un error de conteo. «Una casilla más» y «el triple de la figura» se tratan igual. No se explica por qué se rechaza una construcción (petición del profesor: «explica por qué rechaza las incorrectas»).
- **Recomendación (sin aplicar):** mensajes por error: `=figura dada` («esa es la parte que te dan, no la unidad entera»), `±1` («casi: revisa cuántas partes forman cada 1/b»), `=unidad fraccionaria`, aditivo, y para impropias «la figura es mayor/menor que la unidad». El validador ya conoce estas respuestas candidatas (son las que se probaron).
- **Prueba de aceptación:** cada uno de los 6 errores listados produce un mensaje distinto que nombra el paso fallado.
- **Observación del profesor (se mantiene Alta):** diferenciar errores de identificación de la unidad, obtención de la fracción unitaria, reconstrucción, subdivisión y aplicación de la fracción buscada.

## B3-15 · Pistas repetidas, ejemplo y solución sin figura del razonamiento — **Alta** [OBS] [AUT] (amplía B3-09)
- **Pistas reales [OBS]:** tipo 0 (longitud) y 2: la pista 1 es «Primero divide la figura dada en tantas partes iguales como indica su numerador» y la pista 2 **repite la frase de la lección** (la misma en 1, 3 y 4); tipo 4: pista 1 «Divide la figura en partes iguales. Después subdivide cada parte a la mitad.» (sin datos) y pista 2 «Si 7/5 de unidad son siete piezas…» (**regalo de la lección**); tipo 3 (triángulo, `a=1`): «…tantas partes iguales como indica su numerador» = **1 parte**, que no ayuda. «Ver solución» aparece tras 2 pistas, y la pista 2 equivale a la lección.
- **Solución y ejemplo resuelto [OBS]:** texto numérico completo y correcto («Divide 8 entre 4: cada 1/9 mide 2. La unidad mide 18. Selecciona 18.»), pero **sin dibujar** las 4 piezas, ni la unidad de 9 piezas, ni la subdivisión en décimos. El ejemplo resuelto de áreas solo muestra «Figura dada: 8» (nada de la construcción); el de longitud sí marca la construcción. El ejemplo de «De una fracción a otra» pide «3/3 de la unidad» (= la unidad): igualdad tautológica, no ejemplo de construir una fracción distinta.
- **Impacto:** Nova no enseña a **encontrar primero la parte 1/n** (pista 1 lo insinúa; ninguna pista muestra qué pieza sale ni cuántas hay) ni a **rehacer la unidad** con ella; el ejemplo no es independiente de la pregunta (misma estructura, otros números).
- **Recomendación (sin aplicar):** pista 1: «¿cuántas piezas iguales forman la figura? → 4», pista 2: «cada pieza son 2 casillas (8÷4); ¿cuántas piezas forman la unidad? → 9», pista 3: construcción. Dibujar en la solución las piezas resaltadas y la unidad completada. Ejemplo con figura y fracción distinta a la tarea.
- **Prueba de aceptación:** las tres pistas de un tipo aportan datos distintos; la solución muestra la construcción.
- **Observación del profesor (se mantiene Alta):** pistas y soluciones deben representar visualmente las etapas del razonamiento, además de mostrar las operaciones.

## B3-16 · Exploración «Reconstruye una unidad»: tres preguntas guiadas siempre con 5/3 y 2/3, sin predicción ni síntesis — **Alta** [OBS] [COD] (ver B3-02, B2-19)
- **Recorrido completo (iPad) [OBS]:** 3 preguntas conectadas — (1) «tira de N segmentos mide 5/3 de la unidad; ¿cuántos forman 1/3?», (2) «con esa tira, construye la unidad», (3) «ahora representa 2/3 de la unidad». Cada una se responde con el mismo control (stepper). Feedback (primer informe, **corregido**): ver «Comprobación de coherencia» al final de este hallazgo. Final: «¡Actividad terminada! 3/3 resueltas · 3 al primer intento válido sin ayuda… Sigue practicando los tipos de ejercicios que te faltan.»
- **Observaciones:** (a) la secuencia 1/3 → unidad → 2/3 es **la estructura correcta** de up and down (positivo), pero (b) la fracción es **siempre 5/3** y el objetivo **siempre 2/3** (`exploreItems(5)`: `a=5,b=3`, `k=ri(2,4)`; solo cambia k y el tema), (c) no hay predicción previa, ni comparación con la figura, ni **síntesis de la regla** («para recuperar la unidad: dividir entre el numerador y multiplicar por el denominador»), pese al subtítulo «Tres preguntas conectadas para descubrir una regla». El cierre es el genérico, sin mención de lo descubierto.
- **Impacto:** es práctica guiada, no exploración; el alumno puede completarla copiando la secuencia sin enunciar la regla (cf. B3-12). Mismo patrón que B3-02 y B2-19.
- **Recomendación (sin aplicar):** añadir, tras la pregunta 3, una síntesis («¿Qué hiciste primero? ¿Y después?») con comprobación; variar la fracción (3/4, 7/5, 2/5) entre rondas; incluir una pregunta de predicción («¿la unidad será mayor o menor que esta tira?»).
- **Prueba de aceptación:** al final aparece una frase de síntesis conectada con el contenido; dos rondas usan fracciones distintas.
- **Observación del profesor:** conservar la secuencia de preguntas conectadas e incorporar predicción, variedad y síntesis.

**Comprobación de coherencia (petición del profesor; sin nueva prueba de la app):** la sospecha es un **ERROR DEL INFORME, no de la aplicación**. Evidencia: (1) en `b3_o3_explora.py` hubo **dos ejecuciones**: la 1.ª (N=15) solo llegó a mostrar «15 ÷ 5 = 3» y la 2.ª (N=20, la salida completa) mostró «20 ÷ 5 = 4», «3 × 4 = 12», «2 × 4 = 8»; el informe unió el primer mensaje de una con los otros dos de la otra. (2) La salida de la 2.ª ejecución es coherente: 20 segmentos = 5/3 → 4, 12 y 8. Con N=15 la secuencia esperada es 3, 9, 6. (3) **[COD]** `exploreItems(5)` calcula un único `k=ri(2,4)` y lo reutiliza en las tres preguntas (`given=5k`; respuestas `k`, `3k`, `2k`; solución `3 × k`, `2 × k`), con la misma `visual.given`: las preguntas conectadas **conservan** los datos de partida. Estado: error del informe, corregido; error de la aplicación **no confirmado ni observado**. Pendiente menor (no probado): comprobar con N=15 y N=10 que el dibujo mantiene la misma tira en las tres preguntas (lo garantiza el código, no se ha visto en captura).

## B3-17 · La «construcción» es un recuento de casillas: el validador no comprueba geometría y las longitudes solo ofrecen un stepper — **Media** [AUT] [COD]
- **Probado (iPad) [AUT]:** en superficies, 18 casillas se aceptan en bloque, en columnas, o **dispersas como un tablero de ajedrez sin conexión**; el mismo número se obtiene pintando con toques (sin arrastrar) o con el stepper (pinta las primeras n). **Una casilla más o menos se rechaza**; la figura dada con otra forma pero igual número de casillas se acepta. En longitudes (`upbar`, `uptarget`) no hay segmentos que tocar: solo stepper + deslizador; el SVG solo etiqueta «Figura dada: N; construcción: k».
- **[COD]** `assess()`: `build` solo compara `val(p.v)` con `q.answer`; la rejilla `paintcell` es independiente de la figura dada y no se dibuja a la escala de la figura; `adjust()` limita a `visual.max`.
- **Valoración:** coherente con «no exigir una forma concreta» (**positivo**: acepta construcciones geométricamente distintas, también la de «1 casilla de ancho»), pero convierte «construir una figura» en «elegir un número»; la app no puede distinguir una figura continua de casillas sueltas, ni conserva la figura inicial como parte de la construcción, ni decide si «mismo área, distinta forma» es una conclusión del alumno. Para longitudes no se puede probar «misma longitud, otra posición/orientación».
- **Recomendación (sin aplicar):** mantener la libertad de forma; añadir (a) una pregunta de elección entre figuras de igual área y distinta forma, (b) una familia donde la unidad deba ser **continua** (condición explícita), (c) segmentos tocables en longitudes.
- **Prueba de aceptación:** una tarea con enunciado de continuidad rechaza casillas aisladas con mensaje explicativo; las longitudes admiten toques.
- **Observación del profesor (se mantiene Media):** aceptar cualquier construcción que cumpla las condiciones matemáticas explícitas; continuidad, forma, posición o conservación de la figura inicial solo se comprueban cuando se soliciten. Conservar los controles numéricos como alternativa accesible a la manipulación directa.

## B3-18 · Variedad matemática y temática reducida (ver B2-16, B3-10) — **Alta** [AUT] [COD]
- **Datos [COD]:** 5 tipos, todos con `a∈{3,4,5,7}`, `b∈{2,3,4,5,6,9}`, trozo fijo por tipo (1 en longitud, 2 en superficie, 2 en triángulo; 1/d en el 5.º), forma de la figura **fija** (L de una casilla de grosor; triángulo recto de lado 2), objetivo siempre entero múltiplo de la pieza, `uptriangle` con `a=1` (siempre 1/b), `uptarget` con 2/2 o 3/3 (la propia unidad) en 2 de las 8 combinaciones `h∈2..5, d∈{2,3}`; el 5.º tipo pide siempre `h` casillas de 1/(2b) (la respuesta es el numerador del objetivo).
- **Temas:** los textos de «Situación simulada» varían (Real Zaragoza, Minecraft, Barça…), pero la figura es siempre una tira o la misma L; la etiqueta de contexto no cambia el razonamiento.
- **Impacto:** `uparea` y `uptriangle` son casi la misma pregunta con distinta ilustración; no hay negativos (no necesarios) pero tampoco fracciones impropias con figura irregular; no hay generador de figuras.
- **Recomendación (sin aplicar):** parametrizar la forma (L gruesa, T, rectángulo, triángulos distintos), el trozo y el tipo de fracción; moderar `n/n` como objetivo; ver B2-16/B3-10 (generadores paramétricos, datos reales respaldados por fuente + situaciones hipotéticas coherentes).
- **Prueba de aceptación:** 20 cargas de una familia muestran ≥ 6 formas de figura distintas y ≥ 8 pares (a,b) distintos.
- **Observación del profesor (se mantiene Alta):** variar formas, dimensiones, fracciones, subdivisiones y magnitudes. **Los umbrales de la «Prueba de aceptación» (≥ 6 formas, ≥ 8 pares) son orientativos y no deben tomarse como criterio arbitrario:** el criterio de aceptación debe justificarse pedagógicamente (cubrir cada idea matemática y cada error esperable).

## B3-19 · Detalles menores del objetivo 3 — **Baja** [OBS] [COD]
- Lección de `upbar`: «Si 5/3 son cinco piezas…» con ejemplo 7/2 (la lección y el ejemplo usan fracciones distintas). Lección del triángulo: «un triángulo representa 1/4, cuatro piezas…», pregunta con 1/3 o 1/5.
- Pista 1 del triángulo («tantas partes como el numerador») con numerador 1: carece de significado.
- Código: el enunciado generado dice «¿Cuántas casillas necesitas?» pero la interfaz muestra «Construye la unidad completa».
- **Observación del profesor:** usar números distintos en el ejemplo y en la pregunta **no es una incoherencia**: se desean ejemplos independientes. Se retira ese punto como defecto; queda la distinción entre una explicación referida al ejercicio actual (pistas, solución) y un ejemplo diferente (lección). Solo se mantiene lo que es genuinamente inconsistente (p. ej., la pista del «numerador» cuando el numerador es 1).

## Ampliaciones de hallazgos previos (Bloque 3, objetivo 3)
- **B2-02 / B3-03:** el feedback genérico se repite en los 5 tipos (B3-14).
- **B3-09:** pistas que repiten la lección, soluciones sin figura (B3-15).
- **B3-02 / B2-19:** la exploración termina sin síntesis (B3-16).
- **B2-16 / B3-10:** banco corto (a,b)×formas (B3-18).
- **B1-07:** la etiqueta «0/5 (mínimo; uno de cada tipo)» coincide aquí con 5 tipos, pero no se comprobó si el Desafío (5 preguntas) sigue la misma cuenta.
- **B3-06 (nota del profesor):** no hay tarea de construir una representación a partir de un enunciado (B3-13).

## Positivos Bloque 3 (objetivo 3)
- El enunciado dice «piezas de **igual área**» y «partes iguales»; la lección habla de «construir la unidad con piezas de igual área, aunque cambie la forma» [OBS].
- El validador **acepta construcciones distintas** (bloque, columnas, casillas aisladas) y se puede pintar **tocando** casillas (sin arrastrar); el stepper pinta las primeras n [AUT].
- Fracciones impropias presentes (≈ 40 % con a>b) y unidades menores que la figura (7/2, 14 casillas para 7/5) [AUT].
- Tras responder bien aparece «Explica tu estrategia (opcional)» con modelo y casilla «He revisado si mi explicación indica qué hago y por qué», sin corrección automática [OBS].
- Las soluciones dan los pasos numéricos completos («Divide 8 entre 4: cada 1/9 mide 2…») [OBS].
- La exploración recorre la secuencia correcta 1/3 → unidad → 2/3 [OBS].

## Observación pedagógica global del objetivo 3
Las cinco familias contienen la **intención** de up and down (parte → 1/n → unidad → fracción), pero el motor la reduce a un número que depende solo del denominador. Es el objetivo prioritario de la app y el que, tal como está, puede superarse sin haber razonado. Lo que ya sirve: enunciados claros, construcción con toques, aceptación de formas distintas, soluciones numéricas completas. Lo que falta: que la figura importe (B3-12/B3-13), que el error se nombre (B3-14), que las pistas y la solución enseñen la parte 1/n (B3-15), y que la exploración cierre con la regla enunciada (B3-16).


# BLOQUE 3 — Una cantidad, muchas formas (Espacio 2) · Objetivo 4 «Cambio de representación y unidad»
**Entorno B3-O4:** Playwright + Chromium, iPad 820×1180, español, Videojuegos + Deportes, perfil limpio. Scripts `auditoria/scripts/b3_o4_*.py` (`scan`, `valida`, `ayudas`, `desafio`); capturas `auditoria/capturas/b3/o4_*`. **Método:** pantalla + Aprender ×4 + ejemplo + 6 cargas de Practicar por tipo; validación de formatos y errores; pistas/soluciones; **Desafío completo (4/4, respondido bien, «¡Objetivo conseguido!»)**; código después (`def('decimal'|'unit'|'percent'|'recurring')`, `decimalFacts`). Referencias: adecuación curricular «Unidad 2 MathBits A2-A3-A4» (según ella la unidad **no** desarrolla porcentajes, proporcionalidad ni aproximación sistemática; sí la conversión decimal ↔ fracción irreducible con signo) y lomloe/criterios.
**Estructura:** 4 tipos — `decimal` «Decimal y fracción», `unit` «Conversiones», `percent` «Conexión con porcentajes», `recurring` «Exacto o periódico». **No hay exploración asociada** (0 botones «Explorar»). Contador «0/4 (mínimo; uno de cada tipo)» coherente con 4 tipos.

## B3-20 · El objetivo «Cambio de representación» no usa ninguna representación visual ni reutiliza unidades, equivalencias ni figuras de los objetivos 1-3 — **Alta** [OBS] [COD]
- **Qué vive el alumno:** las cuatro familias son enunciados de una línea con campo de respuesta («Expresa 0,83 como fracción irreducible», «dura 45 s… en minutos», «Expresa 75 % como fracción», «¿es 0,04 el resultado exacto?»). Ni barra, ni recta, ni cuadrícula de 100, ni figura; los ejemplos resueltos tampoco (svg: 0). Tampoco hay tarea de **elegir** o **construir** una representación (p. ej. sombrear 35/100, situar 0,35 en la recta) ni de **interpretar** una misma cantidad en dos formas.
- **Carencias de los objetivos 1-3 que NO cubre [OBS]:** unidad de referencia y misma cantidad respecto de unidades distintas (B3-07) → «Conversiones» solo usa 60 s = 1 min; representación activa (B3-06) → ninguna; equivalencias del objetivo 1 → no se conecta «0,5 = 5/10 = 1/2» ni «25/100 = 1/4» (se pide simplificar, ver B3-24); casos < / = / > 1 → mayoría < 1 (ver B3-21); recta numérica con negativos (valorada por el profesor) → ausente (el espacio la trata en otro objetivo, no se auditó aquí).
- **Impacto:** «cambio de representación» queda reducido a un algoritmo (contar cifras decimales, dividir entre 60 o 100); el alumno no ve por qué 0,25, 25 % y 1/4 son la misma cantidad.
- **Recomendación (sin aplicar):** al menos una variante por familia con barra o cuadrícula de 100 y la recta; preguntas «¿cuál de estas representaciones muestra 0,35?», «sombrea 3/4 → ¿qué % es?»; conectar con la fracción equivalente del objetivo 1 («escribe 0,6 con denominador 5 y con 10»). Ajustar los porcentajes a lo que la adecuación admite (conexión, no unidad de porcentajes).
- **Prueba de aceptación:** una pregunta del objetivo exige interpretar o construir una representación y su feedback la cita.
- **Nota del profesor:** **mantener Alta.** Incorporar representaciones activas y conexiones entre fracciones, decimales y porcentajes, reutilizando las herramientas de los objetivos anteriores (barra, rejilla, recta, explorador de equivalencias) cuando sea posible.

## B3-21 · «Conversiones»: una sola relación (s → min, ÷60), 7 valores y casi siempre cantidades menores que la unidad — **Alta** [AUT] [COD] (ver B2-16, B3-10, B3-07)
- **Observado:** 6 cargas → 5 valores distintos (18 s dos veces); **[COD]** `x∈{24,12,18,36,45,90,200}` (solo 90 y 200 superan 1 min); un único sentido (s → min; la lección habla de «minutos a segundos» y nunca se pregunta); un caso real de Haikyu!! (24 min → fracción de hora) y otro de Spotify (200 s); el resto es un contexto decorativo («un registro de un camino de bloques…») que no cambia nada.
- **Impacto:** no se trabaja «una misma cantidad respecto de unidades diferentes» más allá de ÷60, ni la misma fracción sobre cantidades distintas, ni unidades de longitud/dinero/%; el contexto no ayuda a razonar.
- **Recomendación (sin aplicar):** parametrizar magnitud y relación (h↔min, m↔cm, kg↔g, €↔céntimos), ambos sentidos, resultados <1, =1 y >1; mantener datos reales con fuente y complementar con situaciones hipotéticas coherentes y generadores (nota del profesor en B3-10).
- **Prueba de aceptación:** el objetivo incluye más de una relación de unidades, ambos sentidos y los tres casos respecto de la unidad, justificado pedagógicamente.
- **Nota del profesor:** **mantener Alta.** Variar magnitudes, relaciones entre unidades, sentidos de conversión y resultados menores, iguales y mayores que la unidad.

## B3-22 · Bancos pequeños y casi sin contexto en las cuatro familias — **Alta** [AUT] [COD] (ver B2-16, B3-10, B3-18)
- **[COD]** `decimal`: denominador 10/100/1000 y `n∈[−99,99]` (incluye 0 y enteros como «Expresa 9»); solo **3** datos reales (Pikachu, Charizard, Rare Beauty), `world:-1` en el resto; `percent`: 9 valores (1, 5, 12, 25, 40, 75, 125, 150, 0,5) sin contexto (150 % apareció 2 veces en 6 cargas); `recurring`: `1/d` con `d∈{2,4,5,8,10,20,25}` exactos y `{3,6,7,9,11}` aproximados; el numerador es siempre 1.
- **Positivo:** `decimal` incluye negativos e impropias (−41/10, −6,2); `percent` incluye 125 % y 150 % (>1).
- **Impacto:** bancos de decenas de combinaciones por familia (no muestreados exhaustivamente); «Nueva ronda» repite pronto (cf. B2-16); ningún contexto cuantitativo (receta, descuento, tiempos, medidas) en `percent` ni `recurring`.
- **Recomendación (sin aplicar):** generadores paramétricos con contexto (recetas, descuentos, tiempos…), numeradores >1 en `recurring` (3/8, 5/6), % de una cantidad cuando la unidad lo requiera.
- **Prueba de aceptación:** cada familia produce situaciones diferentes en lo matemático (no solo en el nombre) y en el contexto, justificado según la adecuación curricular.
- **Nota del profesor (matiz):** distinguir **variedad numérica** de **variedad conceptual y temática**. El generador `decimal` (`n∈[−99,99]` sobre 10/100/1000, signo, impropias) tiene una amplitud numérica **considerablemente mayor** que las otras familias; «Conversiones», `percent` y `recurring` son los realmente pequeños. No describir los cuatro bancos como igualmente pequeños: en `decimal` el problema es conceptual y temático (solo 3 datos reales, resto sin contexto), no numérico.

## B3-23 · «Exacto o periódico»: se resuelve mirando el decimal y no explica por qué termina o no — **Media** [AUT] [COD]
- **Observado (6 cargas):** «¿es 0,167 / 0,091 / 0,333 el resultado exacto?» → «No, es una aproximación»; «0,5 / 0,25 / 0,1 / 0,05 / 0,04» → «Sí, el decimal termina». El valor se redondea a 3 decimales (`toFixed(3)`): los no exactos siempre muestran 3 cifras iguales o parecidas (0,333, 0,167, 0,143…); los exactos son cortos, salvo 1/8 = 0,125.
- **Atajo:** «decimal largo y raro → aproximación» basta. Las opciones mezclan «termina» y «es aproximación» (dos criterios). La solución dice «tiene cifras que se repiten» sin vincularlo al denominador (2 y 5) ni mostrar la división.
- **Matiz:** según la adecuación, la unidad **no** profundiza en exactitud/aproximación (se deja a 3.º y a otras unidades), por lo que no se exige notación periódica ni fracción generatriz; el defecto es la falta de razonamiento, no la falta de contenido.
- **Positivo [OBS]:** la pista «Multiplica el decimal por el divisor. ¿Obtienes exactamente 1?» es una comprobación real y verificable.
- **Recomendación (sin aplicar):** pedir también «¿es 3/8 = 0,375 exacto?» (numerador >1), un caso con 4 decimales y una pregunta de comprobación por multiplicación; vincular con el denominador solo de forma intuitiva.
- **Prueba de aceptación:** una pregunta no se resuelve por la longitud del decimal; la solución muestra la comprobación.
- **Nota del profesor:** mantener un tratamiento **introductorio** de decimales exactos y periódicos, con comprobaciones comprensibles (multiplicar, dividir). **No** introducir fracciones generatrices algebraicas de periódicos ni contenidos reservados a 3.º ESO.

## B3-24 · Validación del objetivo: formatos bien resueltos, pero «25 %» no se acepta, el decimal se admite donde se pide fracción y los errores matemáticos reciben el mensaje genérico — **Media** [AUT]
- **Probado (iPad):** `0,83` vs `83/100`; `166/200` → «El valor es correcto, pero la fracción aún se puede simplificar»; `0,83` donde se pide irreducible → «El valor es correcto. Escríbelo como fracción irreducible»; decimal con punto (`0.054`) y con coma (`0,4`) aceptados; `27/500` donde se pide decimal → «Escríbelo en forma decimal». Esto **distingue bien formato y matemática** (**positivo**).
- **Detectado:** (a) `25%` (con el símbolo) → «Introduce una respuesta válida…», aunque el enunciado muestra «25 %» y no hay tecla «%»; el mensaje no dice qué falla [AUT]. (b) En «Conversiones» se pide «como fracción» y **`0,4` se acepta** como correcto para 24 s (0,4 min), mientras en `percent` y `decimal` el formato equivocado se corrige; criterio inconsistente (leve, el valor es correcto) [AUT]. (c) `45/60` (sin reducir) se acepta en «Conversiones» (adecuado: no se pedía simplificar) [AUT]. (d) Errores matemáticos típicos (`100/83`, `183/100`, `1440` por multiplicar en vez de dividir, `5/2` inversa, `1/25` para el 25 %) → «Todavía no. Revisa la idea…» [AUT] (ver B2-02, B3-14).
- **Recomendación (sin aplicar):** aceptar `%` (o decir «escribe la fracción, no el símbolo»); decidir y unificar si «como fracción» admite decimal; mensajes específicos: «has multiplicado en vez de dividir», «has invertido la fracción», «el 25 % es 25 de 100, no 1 de 25».
- **Prueba de aceptación:** cada error listado nombra el fallo; `%` no produce «respuesta no válida».
- **Nota del profesor (criterio de validación):** distinguir **valor matemático**, **representación solicitada** y **sintaxis de entrada**. (1) Si se pide expresamente una fracción y el alumno escribe un decimal equivalente: reconocer que el valor es correcto y pedir la representación adecuada (hoy se acepta sin más, punto b). (2) Aceptar fracciones equivalentes sin reducir cuando no se exige simplificar (ya ocurre, punto c). (3) Aceptar el símbolo `%` en respuestas porcentuales e interpretarlo correctamente (punto a). (4) Admitir coma y punto decimal (ya ocurre).

## B3-25 · Microlecciones, ayudas y soluciones mínimas; sin exploración; el Desafío se supera con un solo intento por tipo — **Media** [OBS] [AUT] (amplía B3-09)
- **Microlecciones:** una frase por tipo («Porcentaje significa por cada 100. Un valor puede superar el 100 %.»). Ejemplos resueltos independientes (otros números: **correcto**, ver nota del profesor en B3-19) pero **solo con la igualdad**: «Expresa 1 % … 1 ÷ 100 = 1/100», «−17/10 = −1,7», «12 s … 12/60 = 1/5 min» (corregido: el informe original mezclaba el enunciado de 36 s con un ejemplo de 12 s; ver «Nota del profesor y comprobación» en B3-25). Sin dibujo ni explicación del porqué (por qué 60, por qué ÷100) y sin comprobación.
- **Pistas:** hint 1 específico y correcto («Divide el porcentaje entre 100», «Cuenta las cifras decimales» en código); hint 2 **repite la lección**; la solución es la misma igualdad. Solo `recurring` da una comprobación.
- **Exploración:** ninguna (0 botones); el objetivo no recoge «descubrir» la relación decimal–fracción–porcentaje.
- **Desafío [OBS]:** 4 preguntas (una por tipo) respondidas bien → «¡Actividad terminada! 4/4 … ¡Objetivo conseguido!». No se probaron errores ni «Ya sé hacerlo»/progreso persistente en este objetivo.
- **Recomendación (sin aplicar):** ejemplo con barra/cuadrícula y la regla enunciada con el porqué; pistas distintas de la lección; una exploración corta con predicción y síntesis (p. ej. mover una barra y leer fracción, decimal y %), aplicando B3-16.
- **Prueba de aceptación:** pistas distintas entre sí y de la lección; la solución explica el porqué; existe una tarea de síntesis.
- **Nota del profesor:** mejorar microlecciones, pistas y soluciones. **No** es obligatorio que cada objetivo tenga una exploración independiente: se pueden integrar pequeñas exploraciones dentro de «Aprende con Nova». Mantener porcentajes y aproximación como contenidos **secundarios**, conforme a la adecuación curricular.
- **Corrección tras comprobación puntual (8 cargas de «Aprender» de «Conversiones», `b3_o4_ejemplo_unit.py`):** el «36 s … 12/60 = 1/5 min» era un **error de transcripción del informe**, no de la aplicación. El enunciado era «dura 36 s» y el ejemplo resuelto independiente, con otros números, era «dura 12 s … 12/60 = 1/5 min». En las 8 cargas, el ejemplo es coherente consigo mismo (12→1/5, 90→3/2, 200→10/3, 18→3/10, 24→2/5, 36→3/5), y la solución de 36 s sería 36/60 = 3/5 min. El ejemplo sale de la misma lista de 7 valores (ver B3-21).

## Ampliaciones de hallazgos previos (Bloque 3, objetivo 4)
- **B2-16 / B3-10 / B3-18:** bancos pequeños y contextos decorativos también aquí (B3-21, B3-22).
- **B2-02 / B3-03 / B3-14:** feedback genérico para errores matemáticos de conversión (B3-24).
- **B3-06 / B3-07:** no se cubre la representación activa ni la unidad de referencia (B3-20).
- **B3-09 / B3-15:** soluciones y pistas solo simbólicas (B3-25).
- **B1-03 / B2-05:** campo `inputmode="text"` con teclas «− / . ,» en lugar de teclado numérico; sin tecla «%» (B3-24).

## Positivos Bloque 3 (objetivo 4)
- Aceptación de equivalencias, coma/punto decimal, fracciones sin reducir cuando no se pide simplificar, y mensajes **distintos** para error de formato («simplifica», «escribe decimal/fracción») [AUT].
- Negativos e impropias en `decimal` (−41/10, −6,2) y valores >100 % (125 %, 150 %) [AUT].
- Pista de comprobación por multiplicación en «Exacto o periódico» [OBS].
- Datos reales con fuente en `decimalFacts`/`unit` [COD].
- El Desafío se completa con 4 preguntas, una por tipo, y cierra con «¡Objetivo conseguido!» [OBS].
- Ejemplos resueltos con números distintos de la pregunta (independientes), conforme al criterio del profesor [OBS].

# SÍNTESIS DEL BLOQUE 3 — «Una cantidad, muchas formas» (objetivos 1-4)
**Veredicto:** el Bloque 3 puede cerrarse **con cobertura razonable para una primera auditoría** (los 4 objetivos recorridos como alumno en iPad/ES con el material principal), **no como un bloque «sin pendientes»**: los Desafíos de los objetivos 2 y 3 no se ejecutaron, el del objetivo 1 se hizo a medias y solo el del objetivo 4 se completó (con respuestas correctas, sin errores).

1. **Contenidos y destrezas cubiertos (según lo observado):** amplificar/simplificar con valor constante y explorador con fracción de referencia (obj. 1); significado parte-todo, unidad de referencia por cálculo y reparto/operador/medida como enunciados (obj. 2); reconstrucción de la unidad por número de piezas en longitud y superficie, incluidas impropias, y construcción de otra fracción desde la parte dada (obj. 3); conversión decimal ↔ fracción irreducible con signo, s → min, % → fracción y exacto/aproximado (obj. 4).
2. **Carencias curriculares:** representaciones activas (figuras, recta, rejilla de 100) casi ausentes; figuras irregulares y subdivisiones (T, L, rectángulo 5/2, papiro 3/4 u); unidad de referencia **variable** con consecuencias (misma fracción/otra unidad; misma cantidad/otra unidad); distinción área/longitud/forma como pregunta; construir una representación desde un enunciado; conversiones en ambos sentidos y otras magnitudes; fracción → % y % de una cantidad (opcional según la adecuación); conexión explícita con equivalencias del obj. 1 y con la suma/resta posterior.
3. **Problemas pedagógicos transversales:** (a) **bancos pequeños y contextos decorativos** (B2-16, B3-04, B3-10, B3-18, B3-21, B3-22); (b) **atajos de un término** (B3-12, B3-08, B3-23); (c) **feedback genérico** ante errores matemáticos (B2-02, B3-03, B3-14, B3-24); (d) **microlecciones/pistas/soluciones solo simbólicas**, pista 2 = lección (B3-09, B3-15, B3-25); (e) **exploraciones sin predicción ni síntesis** (B2-19, B3-02, B3-16; el obj. 4 no tiene); (f) objetivos 1, 2 y 4 sin representación (B3-01, B3-06, B3-20); (g) placeholder/teclado/sin tecla % (B1-03, B2-05).
4. **Conviene conservar:** construcción por toques y por control numérico, aceptación de construcciones distintas (B3-17), solución textual completa en obj. 3, «Explica tu estrategia», explorador con referencia fija, aceptación de equivalentes y de coma/punto, mensajes de formato diferenciados, pista de comprobación de «Exacto o periódico», ejemplos independientes con números distintos, secuencia 1/3 → unidad → 2/3, datos reales con fuente.
5. **Pruebas pendientes (conservadas en COBERTURA.md):** Desafío de los obj. 1 (tercera pregunta, −15/9), 2 y 3 (no ejecutados) y verificación de progreso/«Ya sé hacerlo»; solo iPad/ES (móvil, PC, inglés); explorador con N distintos en captura (B3-16); negativos con entero en obj. 1; texto de «−» en `decimal`; teclado/lector en obj. 3-4; contraste visual de las fichas completas del PDF; muestreo estadístico de bancos.

---

# BLOQUE 4 — Más allá del cero (Espacio 3) · Objetivo 1 «Coloco racionales en la recta»
**Entorno B4-O1:** Playwright + Chromium, iPad 820×1180 táctil emulado, español, Videojuegos + Deportes, `localStorage` limpio por prueba. Scripts `auditoria/scripts/b4_*.py` (`common`, `o1_scan`, `o1_dom`, `o1_banco`, `o1_leer`, `o1_colocar`, `o1_ejemplo`, `o1_desafio`); capturas `auditoria/capturas/b4/`. **Método:** pantalla del espacio y del objetivo; Aprender ×2 + ejemplo (8 cargas por tipo); Practicar ×12 cargas por tipo; formatos y errores plausibles; pistas y soluciones; Desafío completo con un fallo deliberado; código **después** (`def('line')`, `def('place')`). Respuestas correctas deducidas de la **posición del marcador** en el DOM o del enunciado, sin usar las soluciones internas. Referencias: adecuación «Unidad 2 MathBits A2-A3-A4» (el capítulo trabaja «ubicación exacta de fracciones y decimales positivos y negativos en la recta, subdivisión de intervalos, longitudes de segmentos y desplazamientos»; porcentajes en la recta no se integran) y «Números racionales 2º ESO MathBits» (recta, fichas 16-20: puntos a leer en fracción y decimal, decimales como −2,7 o −16,6 y fracciones como 7/13 o −37/3).
**Estructura del espacio (3 objetivos):** 1 «Coloco racionales en la recta» (2 tipos: `line` «Leer la recta», `place` «Colocar un racional») · 2 «Comparo y encuentro números intermedios» (3 tipos) · 3 «Distingo opuesto, valor absoluto y distancia» (3 tipos). (Los objetivos 2 y 3 se auditaron después; ver sus secciones.) Sin exploración (0 botones «Explorar»). Contador «0/3 (mínimo; uno de cada tipo)» en la pantalla del objetivo con 2 tipos: la cifra 3 es el nº de preguntas del Desafío (ver B4-05).

## B4-01 · «Colocar un racional» se resuelve sin la recta (escribiendo el número dado) o contando pulsaciones; «Leer la recta» exige solo contar marcas — **Alta** [OBS] [AUT] [COD]
- **Probado [AUT]:** en «Coloca P en 5/3», escribir `5/3` en el campo sin tocar el marcador → «¡Correcto!». El propio enunciado ofrece la respuesta, y el texto bajo el control dice «También puedes escribir el valor». El stepper desplaza **exactamente 1/d** y el mensaje lo dice («Cada pulsación desplaza 1/4 de unidad»): basta pulsar |n| veces. La solución es literalmente «Desde 0, 7 marcas de 1/4 a la izquierda».
- **Leer la recta [OBS]:** las marcas pequeñas están ya dibujadas (d∈{2,3,4,5}); el alumno cuenta marcas desde el 0. La pista 1 («Cada marca pequeña vale 1/3») ya da la división; el único paso de razonamiento es contar y escribir n/d.
- **Impacto:** no se trabaja lo que pide la prioridad pedagógica: **decidir** la graduación, interpretar la distancia entre marcas como parte de la unidad, situar un número sin que la recta o el enunciado lo regalen. El alumno puede acertar sin saber qué significa 7/4 (atajo) y nunca se le pide justificar.
- **Recomendación (sin aplicar):** que el campo de texto no sea el modo de respuesta de «Colocar» (o que el enunciado use otra representación: decimal, mixto, equivalente, «dos marcas más allá de −1»); que la recta aparezca con graduación no determinada por la respuesta; que el alumno elija la subdivisión; tareas en ambos sentidos (leer ↔ colocar) con distinto formato.
- **Prueba de aceptación:** «Colocar» no se supera escribiendo el número del enunciado ni pulsando un contador de pasos preconfigurado sin interpretar la graduación.

## B4-02 · Recta fija y banco muy reducido: siempre de −2 a 2, solo fracciones/enteros con d∈{2,3,4,5}, graduación igual al denominador, ~37 % de enteros — **Alta** [AUT] [COD] (ver B2-16, B3-22)
- **[COD]** `d=pick([2,3,4,5]); n=ri(−2d, 2d)` en ambos tipos; `visual:{kind:'line', d}`. **[AUT]** en 12 cargas por tipo: rango siempre «Recta de −2 a 2» (`viewBox` 360×95, unidad = 75 px); valores en [−2, 2]; en «Leer» 5 de 12 cargas tenían P en un entero (0, 1, 2) y en «Colocar» al menos 3 de 12 pedían un entero (−2, −1, 2); en el código el ~37 % de las combinaciones lo son (5/9, 5/13, 5/17, 5/21 según d); sin decimales, sin valores fuera de [−2,2] ni lecturas como −2,7 o 7/13 de las fichas 16-20 de MathBits.
- **Lo que no aparece:** (a) **graduación distinta del denominador de la respuesta** en «Leer» (siempre coincide: P = n/d sobre marcas de 1/d, sin necesidad de decidir la subdivisión); (b) decimales en la recta; (c) escalas con marcas cuya distancia no es 1/d de la unidad (p. ej. marcas cada 0,5 o cada 2 unidades) ni zero descentrado o ejes con otra unidad de referencia; (d) |valor|>2 y números lejanos al cero; (e) **posiciones equivalentes** («¿qué otra expresión indica P?»); (f) identificar la unidad y el cero cuando no vienen etiquetados.
- **Banco [COD]:** 9+13+17+21 = 60 combinaciones n/d por tipo; los equivalentes repiten posición (0, ±1, ±2 aparecen con varios d). **Sin contexto:** `world:-1`; ni temperatura, altitud, deuda (que la adecuación cita como motivación de los negativos).
- **Matiz [AUT]:** el rango de ±2 sí incluye números menores que −1 y mayores que 1 (−7/5, 7/4) y negativos con ambos signos (positivo).
- **Recomendación (sin aplicar):** parametrizar rango, unidad visible, graduación (múltiplos o submúltiplos del denominador), decimales y fracciones impropias grandes; contextos de temperatura/altitud/saldo; tareas de equivalencia («el mismo punto: −3/2 y −1,5 y −6/4»).
- **Prueba de aceptación:** el objetivo incluye al menos un cambio de escala, un decimal, un valor fuera de [−2,2] y una pregunta de posición equivalente; el contexto cambia el razonamiento, no solo el nombre.
- **Observación del profesor (B4-02, mantiene Alta):** variar graduación, extremos, posición del cero, formatos numéricos y equivalencias; incorporar contextos solo cuando aporten significado matemático; **no eliminar los enteros**, pero evitar que predominen en las actividades de representación de fracciones.

- **Observación del profesor (B4-01, mantiene Alta):** copiar el número del enunciado no demuestra saber representarlo; en cambio, contar intervalos *tras interpretar su tamaño* sí es una estrategia matemática válida (no penalizar el conteo en sí). Conservar la recta y los controles accesibles e incorporar una **progresión de dificultad**.

## B4-03 · Microlecciones, ejemplo resuelto, pistas y soluciones mínimos; «Colocar» con pista 1 vacía; ejemplo sin explicar la equivalencia — **Alta** [OBS] [AUT] (amplía B3-09, B3-25) *(elevado de Media por el profesor)*
- **Observación del profesor (B4-03, elevado a Alta):** las microlecciones deben enseñar a **identificar la unidad, interpretar la graduación, determinar el sentido y localizar el número**, aprovechando explícitamente las equivalencias del Espacio 2.
- **Microlecciones:** una frase por tipo («Localiza 0. Cada intervalo entre enteros se divide en partes iguales», «El signo determina el lado del cero; el denominador indica el tamaño de cada subdivisión»); sin figura que muestre un ejemplo completo con el procedimiento.
- **Ejemplo resuelto «diferente» [OBS, 16 cargas]:** «Leer» solo repite «P = −9/5.» (sin pasos); «Colocar» muestra «Desde 0, N marcas de 1/d». **En 1 de 8 cargas el ejemplo de «Colocar» es «Coloca P en 0 … 0 marcas de 1/2»** (trivial) y en 6 de 8 pide un entero; en «Leer», 3 de 8 ejemplos son enteros (−2, −1, 2). En un caso el ejemplo decía «Coloca P en 3/2 … 6 marcas de 1/4»: la fracción del enunciado está **reducida** y la graduación es otra; la solución es correcta (3/2 = 6/4) pero **no explica la equivalencia** ni la conecta con el objetivo B3.
- **Pistas [AUT]:** «Leer»: pista 1 «Cada marca pequeña vale 1/d» (útil), pista 2 = la microlección (como B3-25). «Colocar»: pista 1 «**Divide cada unidad en partes iguales**» cuando la recta **ya está dividida** (no ayuda), pista 2 = microlección. Tras dos pistas aparece «Ver solución».
- **Solución:** «P = −4/3.» (Leer) sin decir «4 marcas a la izquierda de 0, cada una 1/3»; «Colocar» sí lo dice, pero solo con la fórmula «N marcas de 1/d», sin dibujo del recorrido ni marcador final destacado.
- **Sin exploración:** 0 botones «Explorar». No es obligatorio (nota del profesor en B3-25), pero la recta se presta a integrar en «Aprende con Nova» un marcador arrastrable que muestre a la vez fracción, decimal y equivalentes con predicción y síntesis (ver B3-16).
- **Prueba de aceptación:** el ejemplo muestra el razonamiento (cero, unidad, tamaño de marca, cuántas marcas, sentido) sobre la recta; ninguna pista repite la microlección; la pista 1 de «Colocar» no es vacía.

## B4-04 · Feedback genérico ante errores típicos de signo, orden y conteo — **Media** [AUT] (amplía B2-02, B3-03, B3-14, B3-24)
- **Nota del profesor:** se incorpora al hallazgo transversal **B2-02** como manifestación de errores de **signo, orientación, tamaño del intervalo y conteo**. Las causas listadas abajo son *plausibles*: no se afirma con certeza cuál fue el razonamiento del alumno (el mensaje debería orientar sin presuponerlo).
- **Probado (iPad):** en «Leer» (P=2 con d=3) y «Colocar» (−7/4): signo opuesto (`−2`, `7/4`), contar desde el entero (`3/4`, `fracción sin signo`), una marca de más/menos (`−3/2`, `−2`), solo numerador (`6`, `−7`), denominador equivocado (`6/4`), fracción invertida (`3/6`), decimal desviado (`2.1`) → todos «**Todavía no. Revisa la idea o prueba otra estrategia.**». Entrada vacía → «Introduce una respuesta válida. Usa una fracción, decimal o entero según se pida.» (el mensaje de entrada no válida persiste visible al pedir pistas: se apila con la pista).
- **Impacto:** el alumno no sabe si falló el lado del cero, la cuenta o el tamaño de marca; es justo el tipo de error de signo y orden que se quiere detectar (prioridad «Razonamiento»).
- **Recomendación (sin aplicar):** mensajes específicos («está al otro lado del 0», «cuentas desde −1, no desde 0», «una marca más allá»), y que la pista referencie la recta.
- **Prueba de aceptación:** cada error listado produce un mensaje distinto que nombra el fallo.

## B4-05 · Entrada de respuesta y Desafío: detalles — **Baja** [AUT] [OBS]
- **Observación del profesor (reformula el hallazgo):** tres preguntas para dos tipos **no es un defecto por sí mismo**: el criterio previsto exige ≥3 ejercicios diferentes y uno de cada tipo; se **mantiene provisionalmente** y solo se pide **explicar mejor** la política en pantalla. Que el Desafío registre el primer intento tampoco es un defecto. **Mixtos:** no introducirlos como contenido obligatorio sin respaldo curricular; si no se admite la sintaxis, informar bien del problema de formato (el defecto real es solo la falta de explicación del rechazo).
- **Número mixto:** `1 3/5` para 8/5 → «Todavía no» (sin explicar que no se admite el mixto); los demás formatos son correctos [AUT]. Si el mixto no es parte de la unidad, decirlo; si lo es, aceptarlo.
- **Desafío [OBS]:** 3 preguntas (**Leer, Colocar, Leer**: solo 2 tipos); un único intento por pregunta (como en B3-25): un fallo revela la solución («P = 0.») y cierra la pregunta. Al final: «¡Actividad terminada! 2/3 resueltas · 2 al primer intento válido sin ayuda… Sigue practicando los tipos de ejercicios que te faltan.» (coherente). **No se probó** Desafío 3/3, «Nueva ronda» tras él ni «Ya sé hacerlo».
- **Contador de la pantalla del objetivo:** «Ejercicios diferentes a la primera y sin pistas: 0/3 (mínimo; uno de cada tipo)» con solo 2 tipos; la cifra parece corresponder a las 3 preguntas del Desafío y no a los tipos, lo que sería una leve incoherencia con la leyenda «uno de cada tipo» [SOSP; **[COD]** no comprobado].

## Ampliaciones de hallazgos previos (Bloque 4, objetivo 1)
- **B2-02 / B3-03 / B3-14 / B3-24:** feedback genérico también en errores de signo y conteo en la recta (B4-04).
- **B2-16 / B3-04 / B3-10 / B3-22:** banco pequeño y sin contexto (`world:-1`) (B4-02).
- **B3-09 / B3-15 / B3-25:** pista 2 = microlección; solución sin figura del razonamiento (B4-03).
- **B3-12:** atajo de un solo término: aquí, escribir el número del enunciado (B4-01).
- **B3-01 / B3-06 / B3-20:** las representaciones activas existen aquí, pero **sin** conexión con equivalencias, decimales ni porcentajes (B4-02).
- **B1-03 / B2-05:** campo de «Leer» con `inputmode="text"` y teclas «− / . ,»; el de «Colocar» usa `inputmode="decimal"` con stepper (inconsistencia de teclado entre los dos tipos del objetivo) [OBS].

## Positivos Bloque 4 (objetivo 1)
- La recta se dibuja con graduación **correcta** (marcas a 1/d, 0 y enteros etiquetados, marcador sobre la marca exacta) en las cargas observadas (≥24 en Practicar y 16 de ejemplo); el marcador de «Colocar» **no aparece hasta que el alumno actúa** [OBS][DOM].
- Negativos, números menores que −1 y mayores que 1, y equivalentes en la **entrada**: `1,8`, `1.5`, `10/8`, `14/8`, `+5/3`, `−2.0` aceptados [AUT].
- Stepper con topes en −2 y 2; campo y botones coherentes; cada pulsación indica su valor («1/4», «−1/4») [OBS].
- «Colocar» pide a veces la fracción **reducida** sobre otra graduación (3/2 con cuartos), lo que puede forzar equivalencia (aunque no se explique, B4-03) [OBS].
- `aria-label` del `svg`: «Recta de −2 a 2, subdivisiones de 3» (no revela la posición de P) [DOM].
- Hay Desafío funcional con resumen final y botón «Nueva ronda» (sin pulsar) [OBS].

## Observación pedagógica global del objetivo 1
Bien construido técnicamente, pero **demasiado pequeño y algorítmico** para la prioridad «representación y orden»: se cuenta o se copia el número, sin decidir la graduación, sin decimales ni escalas distintas, sin equivalencias y sin contexto. Conviene conservar la recta, el marcador y las entradas flexibles, y aumentar el reto con las ideas de B4-01 y B4-02.

---

# BLOQUE 4 — Más allá del cero (Espacio 3) · Objetivo 2 «Comparo y encuentro números intermedios»

**Alcance:** 3 tipos (`compare` «Comparar», `between` «Densidad», `order` «Ordenar racionales») y la exploración «¿Siempre hay otro número?». iPad/español. Método: recorrido como alumno (`b4_o2_scan.py`, `b4_o2_densidad.py`, `b4_o2_comp_ord.py`) y después código (`def('compare'|'between'|'order')`, `parseNum`, `assess`, `exploreItems(9)`). Etiquetas: [AUT] automatización, [COD] código, [OBS] observado, [SOSP] pendiente. Sin cambios en el HTML. Ninguno de los tres tipos usa recta ni figura (`world:-1`, 0 svg) [OBS].

## B4-06 · Densidad: los extremos son siempre décimos consecutivos y la media es el único método enseñado, pedido y premiado — **Alta** [AUT] [COD] (ver B2-16, B3-22)
- **[COD]** `a=F(ri(−10,10),10), b=a+1/10`: extremos siempre a distancia 1/10, con denominador 10 (tras reducir, 5, 2, 1 o entero; 0 y 1 salen como enteros), rango [−1, 1.1], 21 pares. **Nunca** denominadores distintos, equivalentes, decimales, extremos lejanos ni valores fuera de [−1, 1.1]. La exploración usa el mismo generador reducido (a∈[−0.5,0.5]).
- **Muestreo [OBS]:** −3/5…−1/2, −1/10…0, 3/10…2/5, 9/10…1, 1/5…3/10, −9/10…−4/5, 0…1/10.
- **Atajo/único método:** la microlección dice «Por ejemplo, su media»; pista 1 «Puedes calcular la media»; solución «(a+b)÷2 = …»; el ejemplo de Aprender también es la media. Con la pista 1 la tarea es una suma y un ÷2; no se pide otra estrategia (otro décimo→centésimo, decimal, equivalentes con denominador mayor), que sería lo que lleva a entender la densidad.
- **No se comprueba que el alumno no dependa de la media:** el validador acepta cualquier número intermedio (positivo, ver «Positivos»), pero el diseño lo empuja hacia la media.
- **Recomendación (sin aplicar):** extremos con denominadores distintos, representaciones distintas (decimal/fracción/entero), extremos negativos, muy próximos y «de distinto tamaño de paso»; pista 1 que sugiera estrategias (pasar a decimales/centésimos, equivalentes con denominador mayor) y no el algoritmo; la media como **una** opción entre varias en la solución («Otras respuestas válidas: …»).
- **Prueba de aceptación:** varias cargas con extremos de denominadores distintos y distinta representación; ninguna pista reduce la tarea a «calcula la media»; la solución muestra más de una respuesta válida.
- **Observación del profesor (B4-06, mantiene Alta):** calcular la media es una estrategia **válida y generalizable**; no debe tratarse como atajo indeseable. El problema es enseñarla como **único** método: complementarla con equivalencias, decimales, subdivisiones y representaciones visuales. **Aclaración:** los extremos se generan como **décimos consecutivos**; al simplificarlos pueden aparecer denominadores distintos (1/5 y 3/10), pero eso no es variedad real de denominadores de partida.

## B4-07 · «Comparar»: banco pequeño, el «=» nunca es correcto y no se trabajan equivalentes, decimales, cercanía a 0 ni estrategias distintas del denominador común — **Alta** [AUT] [COD] (ver B2-16, B3-22, B3-12)
- **[COD]** `a,b=signed()` con `ratio=F(ri(1,9),pick([2,3,4,5,6,8,10,12]))` y signo aleatorio; `a≠b` se fuerza por igualdad exacta, así que **«=» es siempre un distractor y nunca la respuesta**: no se trabaja que dos expresiones equivalentes (2/4 y 1/2, 0,5 y 1/2) son el mismo número. Opción múltiple de 3 (`>`, `<`, `=`): con una elección al azar acierta 1 de cada 2 una vez descartado «=».
- **No aparecen:** decimales, fracciones del mismo numerador a propósito (salen por azar, p. ej. 7/10 y 7/12 [OBS]), números cercanos a 0, valores absolutos grandes (num ≤ 9, den ≤ 12), orden en la recta ni conversión decimal. Enteros solo si la fracción simplifica (p. ej. «Compara 2 y 9/4», «−1 y −3» [OBS]), de modo que el entero puede salir con facilidad.
- **Atajos:** positivo frente a negativo se resuelve solo por el signo (la mitad de los pares tiene signos opuestos); esto es una estrategia válida y comprensible, pero no se **enseña** ni se distingue de la comparación con denominador común. La única pista «Utiliza un denominador común o la recta» no sugiere referencia a 0 o a 1, mismo numerador/denominador ni decimales (nota del profesor: no exigir denominador común si hay estrategias más simples).
- **Recomendación (sin aplicar):** incluir pares equivalentes con «=» como respuesta correcta; decimales, enteros y fracciones mezclados; pares muy próximos y cercanos a 0; mismo numerador/denominador; una pregunta de «¿qué estrategia?»; justificación breve (reason).
- **Prueba de aceptación:** en 20 cargas aparece «=» como respuesta correcta, un decimal, un entero comparado con fracción y un par cercano a 0; la pista orienta según el caso.
- **Observación del profesor (B4-07, mantiene Alta):** «=» debe poder ser respuesta correcta; incorporar equivalentes, decimales y estrategias adaptadas a los números. **Distinguir amplitud numérica del generador (numeradores ≤9, denominadores ≤12, ±) de la diversidad conceptual** (equivalencia, decimales, cercanía a 0, referencia a 1), que es lo realmente ausente.

## B4-08 · «Ordenar racionales»: siempre 2 negativos + 2 positivos, tres opciones con distractores fijos (inverso e intercambio de los dos primeros) y atajo «negativos primero» — **Media** [OBS] [COD] (ver B3-12)
- **[COD]** numeradores = permutación de {−7,−3,2,5} con denominador `ri(2,6)` por número; 4 valores distintos; 3 opciones: la correcta, su **inversa** y la de **intercambiar los dos primeros**. **[OBS]** (3 cargas): «−1/2, 1/2, −7/5, 1», «−3/5, 5/4, 1/3, −7/6», «5/4, −1, 2/3, −7/5».
- **Atajo:** la pista 1 es «Los negativos van antes que los positivos» y la inversa siempre los pone al final: se descarta sin comparar. Queda por decidir el orden entre los dos negativos (−7/5 vs −1/2) y entre los positivos, que es el aprendizaje real (negativos invertidos); la opción de «intercambiar los dos primeros» es justo ese error, así que el distractor es pedagógicamente razonable [OBS].
- **No aparecen:** decimales, enteros múltiples, igualdades/equivalentes (no hay valores iguales), cero, solo positivos o solo negativos, más de 4 números, valores cercanos entre sí, ordenar de mayor a menor, ni la recta. El orden en la recta es solo una pista («Ordena de izquierda a derecha»), sin figura.
- **Formato [OBS]:** las opciones mezclan «−» tipográfico (−7/5) con «-» ASCII (−1 aparece como «-1», p. ej. «-1 < −7/5 < 2/3 < 5/4»), con espacio irregular alrededor del signo; el alumno ve dos signos distintos para lo mismo (hallazgos anteriores sobre el formato del signo no revisados aquí).
- **Prueba de aceptación:** al menos un orden con decimales/equivalentes, uno solo con negativos, uno con cero y uno con valores muy próximos; los distractores incluyen «ordenar por valor absoluto» y «ordenar solo por numerador/denominador».
- **Observación del profesor (B4-08):** separar primero positivos y negativos **es una estrategia válida** (no es un atajo indeseable). El problema real es la **estructura fija** de todas las preguntas (2+2) y la **escasa comparación dentro de cada grupo**. Variar signos, incluir el cero y ofrecer formatos de ordenación accesibles (arrastrar tarjetas, colocar en recta, elegir posiciones) que no dependan solo de escoger una secuencia completa entre tres.

## B4-09 · Densidad y comparación: los errores reciben «Todavía no», incluido elegir un extremo o salirse por poco — **Media** [AUT] (**integrado en B2-02** por indicación del profesor; amplía B4-04)
- **Observación del profesor:** en densidad, distinguir especialmente **elegir un extremo**, **quedarse por debajo** y **superar el extremo superior**.
- **Probado [AUT]** (Densidad, entre 1/5 y 3/10): extremo inferior `1/5`, superior `3/10`, el extremo en decimal `0.2`, el extremo sin reducir `5/25`, `0.199999`, `0.300001`, `19/100`, `31/100`, `2/5` → siempre «**Todavía no. Revisa la idea o prueba otra estrategia.**» No distingue «has elegido un extremo» de «te has salido» (el error explícito del enunciado: «estrictamente», «No uses los extremos» solo aparece en la pista 1). `entre` y `1/0` → «Introduce una respuesta válida. Usa una fracción, decimal o entero según se pida.» (correcto).
- **Comparar/Ordenar [AUT/OBS]:** una respuesta incorrecta (p. ej. `<` para 5/3 y 1/5, o un orden con distractor) da el mismo «Todavía no»; no se orienta hacia «compara solo numeradores/denominadores», «invierte negativos» o «confunde orden y distancia al cero». Como las opciones son 3 fijas, el mensaje no puede dar pistas sin revelar la respuesta, pero sí nombrar la estrategia a revisar.
- **Recomendación (sin aplicar):** en Densidad, mensajes «ese número es uno de los extremos» / «queda fuera: mayor que …» / «queda por debajo de …»; en Comparar/Ordenar, mensajes según el distractor (inverso, negativos al revés, valor absoluto). Sin afirmar el razonamiento del alumno.
- **Prueba de aceptación:** elegir un extremo, salirse por arriba y salirse por abajo producen tres mensajes distintos.

## B4-10 · Exploración «¿Siempre hay otro número?»: 3 preguntas conectadas, pero P2 no usa la respuesta del alumno, la regla descubierta es «la media» y no hay síntesis — **Media** [OBS] [COD] (ver B3-16, B2-19)
- **Observación del profesor (ampliación):** preferentemente P2 debe **aprovechar el número encontrado por el alumno** como nuevo extremo; si se mantiene un punto intermedio preestablecido, **explicar la transición** («tomamos la mitad del intervalo…»). Conservar la aceptación de cualquier respuesta válida y **añadir síntesis matemática** (el proceso no termina).
- **Observación del profesor:** conservar las preguntas conectadas y la idea de reducir progresivamente el intervalo; incorporar **predicción, representación visual y síntesis**; **no eliminar la media, complementarla**.
- **Recorrido ejecutado una vez [OBS]** (`b4_o2_explorar.py`, capturas `o2_explorar_*`): P1 «Encuentra un racional entre −1/10 y 0»; respondí −9/100 (≠ media) → «¡Correcto! Por ejemplo, su media es −1/20» (válida, pero el modelo ignora mi respuesta). **P2 «Ahora encuentra otro entre −1/10 y −1/20»**: usa el **punto medio preestablecido (−1/20), no mi respuesta (−9/100)**; el texto no explica por qué el intervalo es ese y, si el alumno hubiera respondido p. ej. −1/100, el «otro» no tendría relación con su número. Respondí −1/12 (otro valor de (−1/10, −1/20)) → «¡Correcto! La media es −3/40» (de nuevo el modelo no coincide con mi respuesta). P3 (opción múltiple, «Sí, siempre» presente) → «La media de dos racionales diferentes es otro racional entre ellos». **Final:** «¡Actividad terminada! 3/3 resueltas · 3 al primer intento válido sin ayuda… Sigue practicando los tipos de ejercicios que te faltan.»
- **Coherencia:** matemáticamente correcta (el intervalo se reduce a la mitad y sigue habiendo números), pero la transición «otro entre a y mid» es **opaca**: no se dice «el intervalo se ha hecho la mitad de pequeño», no hay recta y la respuesta del alumno se descarta. La pantalla final es la genérica de actividad (con el texto «los tipos de ejercicios que te faltan» fuera de lugar tras una exploración), sin síntesis ni frase de generalización.
- **[COD]** `exploreItems(9)`: P1 «Encuentra un racional entre a y b» (décimos consecutivos), P2 «otro entre a y mid», P3 opción múltiple «¿Podríamos seguir encontrando números intermedios?» con «Sí, siempre» frente a «No, cuando haya muchos decimales» y «Solo si los dos son positivos». Explicación: «La media de dos racionales diferentes es otro racional entre ellos.»
- **Valor:** el paso P1→P2 (repetir con un intervalo más pequeño) ofrece el **descubrimiento** de la densidad, y P2 es matemáticamente distinto; las dos distractoras de P3 atacan ideas erróneas reales (los decimales se «acaban», los negativos). El validador de P1/P2 es el mismo de Densidad (acepta cualquier intermedio).
- **Limitaciones:** P2 acota el intervalo (a…mid) pero no pide explícitamente *repetir* el proceso ni compara los tamaños; no hay una recta que muestre cómo el intervalo se acorta; la opción «Sí, siempre» es evidente para un alumno que acaba de hacer dos y la explicación vuelve a la media (refuerza B4-06); sin síntesis propia ni pregunta de predicción («¿cuántos hay?»). Nunca se ensaya un par **muy próximo** (a distancia 1/1000).
- **Estado:** recorrida una vez con interacción (ver arriba); el Desafío del objetivo sigue sin ejecutar.
- **Prueba de aceptación:** la exploración incluye un par de extremos muy próximos y pide un número entre ellos y otro más, mostrando (recta o tabla) que el proceso no termina, y termina con una frase del alumno sobre la regla general, no solo «la media».

## B4-11 · Microlecciones, ejemplo, pistas y soluciones mínimos; sin representación (amplía B3-09, B3-25, B4-03) — **Alta** [OBS] [AUT] *(elevado de Media por el profesor, por coherencia con B4-03)*
- **Observación del profesor:** las explicaciones deben **enseñar estrategias de comparación** y relacionarlas con la **recta** y las **equivalencias**.
- **Microlecciones [OBS]:** «Compara usando una representación común. Ordena de izquierda a derecha» / «Más a la derecha significa mayor. Entre negativos, el de mayor valor absoluto es menor.» / «Entre dos racionales distintos siempre hay otro. Por ejemplo, su media.» La regla de los negativos se enuncia sin figura que la muestre y mezcla dos ideas (valor absoluto, orden) sin ejemplo.
- **Pistas [AUT]:** Comparar: pista 1 «Utiliza un denominador común o la recta» (la recta no está en pantalla); pista 2 = microlección. Ordenar: pista 1 «Los negativos van antes que los positivos» (atajo, B4-08); pista 2 = «Compara usando una representación común». Densidad: pista 1 «Puedes calcular la media. No uses los extremos.»; pista 2 = microlección. **Ninguna pista referencia una recta o un cálculo concreto sobre los números dados.**
- **Soluciones [AUT/OBS]:** Comparar «2 < 9/4.» (sin razón); Ordenar «−7/5 < −1/2 < 1/2 < 1» (sin cómo); Densidad «(1/5+3/10)÷2 = 1/4.» Ninguna solución usa recta o equivalentes del Espacio 2 (denominador común, decimales). Tras «Ver solución» aparece un cuadro «Explica tu estrategia (opcional) … Compara tu explicación con el modelo de arriba»: **no hay modelo** (solo el cálculo), así que la frase «el modelo de arriba» es la solución simbólica.
- **Recomendación (sin aplicar):** microlecciones con recta o ejemplo resuelto (mismo denominador, mismo numerador, negativos, signos opuestos, decimales); pistas por niveles que nombren la estrategia sin dar la respuesta; soluciones con el paso (equivalencia, referencia a 0, decimales).
- **Prueba de aceptación:** cada tipo tiene un ejemplo con su estrategia; la pista 2 no es la microlección; la solución muestra el paso.

## B4-12 · Detalles menores — **Baja** [AUT] [COD]
- **Observación del profesor (mantiene Baja):** no se necesita precisión decimal ilimitada, pero sí **mensajes comprensibles** cuando se supera un límite técnico (p. ej. «usa como máximo 7 decimales / números de hasta 7 cifras»).
- **Precisión:** `0.399999999999` (12 decimales) como respuesta de Densidad → «Introduce una respuesta válida» (por el límite de 10⁷ de `parseNum`); no es un error de la app (una respuesta tan precisa es extrema), pero el mensaje no explica el límite.
- **Mensaje de límite [AUT]:** `0.399999999999` (12 decimales) → «Introduce una respuesta válida…» sin decir que el máximo son 7 decimales.
- **Respuesta con denominador grande** `2000001/10000000` (entre 1/5 y 3/10) → «¡Correcto!» (válida), pero el «Un ejemplo» mostrado es la media, sin referencia a la respuesta del alumno.
- **Contador 0/3 «(mínimo; uno de cada tipo)»:** aquí 3 tipos = 3 preguntas; la política explicada en B4-05 es coherente (nota del profesor).

## Ampliaciones de hallazgos previos (Bloque 4, objetivo 2)
- **B2-02 / B3-14 / B4-04:** feedback genérico en comparación, orden y densidad (B4-09, integrado en B2-02).
- **B2-16 / B3-22 / B4-02:** bancos pequeños: Densidad = 21 pares de décimos; Comparar = ratio de 9×8 y signo; Ordenar = 4! permutaciones de un conjunto fijo de numeradores (B4-06…B4-08).
- **B3-09 / B3-25 / B4-03:** pista 2 = microlección y solución solo simbólica (B4-11).
- **B3-12:** atajo de un solo término: «negativos primero», media (B4-06, B4-08).
- **B3-16 / B2-19:** exploración con 3 preguntas y sin síntesis (B4-10).

## Positivos Bloque 4 (objetivo 2)
- **Observación del profesor sobre el validador de densidad:** conservar [b4_o2_validador.js](scripts/b4_o2_validador.js) como **prueba de regresión**. El mecanismo actual funciona satisfactoriamente **dentro del dominio comprobado** (extremos décimos, parser de ≤10⁷). **Revisar la garantía** si se amplían los denominadores de los extremos o los límites del parser. No confundir «comparación sin tolerancia» con «aritmética exacta» (es coma flotante IEEE-754).
- **Validación de Densidad [AUT]:** acepta cualquier racional estrictamente intermedio: media, otro punto del intervalo, no reducido (`−130/200`), decimal exacto (`0.05`, `−0,45`, punto y coma), valores a 10⁻⁶ de los extremos (`−0.399999`, `−0.800001`) y denominadores de 7 cifras; **rechaza** ambos extremos (en fracción, decimal y no reducido) y valores **fuera** del intervalo incluso por 10⁻⁶ y por 1/100. **Mecanismo preciso (corrige la redacción anterior):** `parseNum` convierte la entrada en un par de enteros reducido (exacto), pero `assess` compara con `val=a=>a[0]/a[1]`, es decir **divisiones en coma flotante (IEEE-754 doble)** con `>` y `<` estrictos y **sin tolerancia**; no usa productos cruzados. «Sin tolerancia» no equivale a «aritmética exacta». **Riesgo dentro de los límites del parser (|n|,|d|≤10⁷; decimales ≤7 cifras):** no reproducible. Argumento: los extremos tienen denominador ≤10 y valor en [−1, 1.1]; dos racionales distintos con denominadores q≤10 y s≤10⁷ difieren al menos 1/(q·s)≥10⁻⁸, mientras que el error de redondeo de un cociente cercano a 1 es ≈10⁻¹⁶; los racionales iguales reducen al mismo par y dan el mismo doble. Comprobado con `scripts/b4_o2_validador.js`: 6 286 413 respuestas (n/d, d≤10⁷, a ±2 unidades de cada extremo, 21 pares) comparando coma flotante con productos cruzados en `BigInt` → **0 discrepancias**. Riesgo teórico solo si se ampliaran los límites del parser o se usaran extremos con denominadores grandes. Los resultados positivos se conservan.
- Los extremos incluyen negativos y cero; el mensaje de formato inválido distingue «no es un número» (`entre`, `1/0`).
- Comparar incluye negativos entre sí, signos opuestos, enteros y fracciones; Ordenar mezcla enteros y fracciones con negativos; el distractor «intercambiar los dos primeros» es un error plausible de signo.
- Tres tipos distintos con una exploración asociada (la densidad es el concepto matemático central del objetivo).

## Observación pedagógica global del objetivo 2
El objetivo cubre los tres conceptos correctos (comparar, ordenar, densidad), y la validación de la respuesta abierta es **matemáticamente rigurosa y flexible**; el problema es el **diseño**: pares casi idénticos (décimos consecutivos), la media como camino único, comparación sin «=» ni decimales, orden con estructura fija, ninguna recta y mensajes genéricos. Antes que añadir contenido conviene **diversificar los casos y las estrategias** (referencia a 0 y 1, equivalentes, decimales, misma estructura de signo) y que las pistas orienten sin dar el algoritmo.

### Pendiente en este objetivo
- (Exploración ya recorrida una vez, B4-10.) Desafío de 3 preguntas; las 3 opciones de «Comparar» y las dos distractoras de «Ordenar» por tipo; arrastre/teclado; móvil, PC e inglés (ver COBERTURA.md).


---

# BLOQUE 4 — Más allá del cero (Espacio 3) · Objetivo 3 «Distingo opuesto, valor absoluto y distancia»

**Alcance:** 3 tipos (`opp` «Opuesto», `abs` «Valor absoluto», `dist` «Distancia entre posiciones»); 0 exploraciones (0 botones «Explorar») [OBS]. iPad/español. Método: recorrido como alumno (`b4_o3_scan.py`: pantalla, Aprender ×3 con ejemplo, 4 cargas por tipo; `b4_o3_errores.py`: errores, pistas y solución; `b4_o3_desafio.py`: Desafío con un fallo deliberado) y después código (`def('opp'|'abs'|'dist')`, `assess`, `parseNum`). Pruebas reutilizadas de B4-09/B4-12 no se repiten. Sin cambios en el HTML. Referencias: la adecuación curricular y MathBits (valor absoluto, opuesto, distancia, segmentos y desplazamientos) ya leídas en sesiones anteriores; no se introducen ecuaciones con valor absoluto.

## B4-13 · «Opuesto» y «Valor absoluto»: tareas de un paso, sin cero, sin contraste entre ambos conceptos y con respuestas idénticas cuando el número es negativo — **Alta** [OBS] [AUT] [COD] (ver B2-16, B3-22, B3-12)
- **Observación del profesor (confirmada Alta):** conservar los ejercicios directos; incorporar positivos, negativos, cero, decimales, equivalentes y preguntas que **contrasten opuesto y valor absoluto**. Evitar exigir expresiones compuestas que no aporten valor pedagógico.
- **[COD]** ambos usan `a=signed()` (= `ratio()` con signo): numerador 1…9, denominador ∈{2,3,4,5,6,8,10,12}, **nunca cero**, nunca decimales, siempre reducido (`fs`). Enteros solo si la fracción simplifica (−3, 1, 3 [OBS]). Una sola operación por pregunta; `world:-1` (sin contexto).
- **Contraste ausente [AUT]:** para `a<0`, `−a` y `|a|` son **el mismo número**. En «Opuesto» de −1/5, la respuesta 1/5 (que un alumno puede dar creyendo que «el opuesto es el valor absoluto») es correcta y recibe «¡Correcto!»; en «Valor absoluto» de −3/2 y −1/6, «cambiar el signo» da la respuesta correcta. Como ≈50 % de las cargas son negativas, **la confusión opuesto/valor absoluto no se detecta en la mitad de las preguntas**, y nunca se pide el opuesto *del valor absoluto*, dos números distintos con el mismo valor absoluto, ni comparar |a| con |b|.
- **Casos no cubiertos:** el opuesto y el valor absoluto de **0**; decimales; enteros grandes; expresiones equivalentes (|−2/4|, −(−0,5)); distinguir «mayor número» de «mayor valor absoluto»; |a|=|b| con a≠b. Los enteros de la prioridad del curso aparecen casi solo por azar.
- **Errores probados [AUT]:** opuesto de 3 → `3` (mantener signo), `1/3` (inverso) y `3.0` → todos «Todavía no» genérico; valor absoluto de 1 → `−1` (cambiar siempre el signo) → «Todavía no» genérico (ver B4-16).
- **Prueba de aceptación:** en 20 cargas aparecen cero, un positivo, un negativo, un decimal y una pareja «mismo valor absoluto, distinto número»; para cada pregunta, «mantener signo» y «cambiar siempre el signo» no pueden dar ambas respuestas correctas por azar.

## B4-14 · «Distancia entre posiciones»: los dos números tienen siempre signo opuesto, así que «sumar valores absolutos» es siempre correcto; no hay mismo signo, igualdad ni orientación — **Alta** [OBS] [AUT] [COD] (ver B3-12, B2-16)
- **Observación del profesor (confirmada Alta):** trabajar distancia con posiciones del mismo signo, de signos opuestos, iguales y con cero; distinguir **distancia no negativa** y **desplazamiento orientado**. Sumar los valores absolutos es una estrategia correcta cuando los extremos están a lados opuestos del cero: el problema es aplicarla indiscriminadamente.
- **[COD]** `a=F(−ri(1,9),2)` (negativo, múltiplo de 1/2), `b=F(ri(1,9),2)` (positivo): 81 pares, **siempre un negativo y un positivo**, siempre semienteros. Respuesta `b−a = |a|+|b|`. **[OBS]** pares como −9/2 y 3/2, −2 y 7/2, −1 y 4, −7/2 y 1/2 (con unidades km, m).
- **Consecuencia [AUT]:** la fórmula del enunciado («valor absoluto de la diferencia») y el atajo «suma de valores absolutos» dan **siempre** la misma respuesta; no se puede saber si el alumno entiende la distancia. No se trabaja nunca la distancia entre dos números del mismo signo (donde sumar los valores absolutos es incorrecto y sí aparece «restar absolutos»), entre dos números iguales (distancia 0) ni una posición en 0. Errores probados con signo opuesto: `−4` (distancia negativa), `2` (|b|−|a|), `2` (a+b), `3` (solo |b|) → todos «Todavía no» (B4-16).
- **Distancia frente a desplazamiento:** el enunciado pregunta solo «¿qué distancia hay entre ellas?»; nunca se pide el desplazamiento orientado (de a a b o de b a a) ni se contrasta con la longitud del segmento; la pista 2 es «el valor absoluto de su diferencia» sin distinguir orientación.
- **Contexto [OBS]:** hay un contexto temático («Real Zaragoza», «Tilted Towers») con unidades km/m, pero es solo cobertura: el cálculo no cambia con el contexto y no aparecen altitud, temperatura ni diferencias respecto a una referencia que den significado a los negativos. «Dos posiciones respecto al cero» sí da sentido a la distancia, pero el ejemplo «−2 y 7/2 m» mezcla enteros y fracciones sin dibujar el eje.
- **Prueba de aceptación:** al menos una carga de cada: mismo signo, signos opuestos, iguales, una posición en 0 y distinto orden (a>b); el enunciado incluye una pregunta de desplazamiento orientado.

## B4-15 · Sin recta, simetría ni figura: ninguno de los tres tipos usa representación y no hay exploración — **Alta** [OBS] [COD] (ver B3-02, B4-03, B4-11)
- **Observación del profesor (confirmada Alta):** reutilizar **un motor común de recta numérica** (posición, orden, equivalencias, simetría, valor absoluto, distancia, operaciones aditivas). No crear herramientas ni apartados independientes innecesarios.
- **[OBS]** svg 0 en Aprender, ejemplo y práctica de los tres tipos; 0 «Explorar». **[COD]** `world:-1` en `opp`/`abs`; `sim:true` en `dist` sin `visual`.
- **Impacto:** la definición «valor absoluto = distancia al cero» y «opuesto = simétrico respecto del cero» nunca se muestra en la recta que el alumno acaba de aprender a leer (B4-01). La representación no interviene ni siquiera como ilustración: la distancia se calcula solo con símbolos. No puede interpretarse la simetría ni la distancia entre dos puntos.
- **Recomendación (sin aplicar):** reutilizar la recta del objetivo 1 con dos marcadores (a y −a), un segmento entre dos posiciones y una pregunta de desplazamiento orientado; integrar una exploración breve en Aprende con Nova («arrastra a y mira −a y |a|»), con predicción y síntesis (no es obligatorio un objetivo de exploración independiente, nota B3-25).
- **Prueba de aceptación:** al menos una tarea de cada tipo se resuelve y se explica sobre la recta; la solución dibuja el segmento o la simetría.

## B4-16 · Feedback genérico en opuesto, valor absoluto y distancia; unidad rechazada sin explicación — **Media** [AUT] (amplía B2-02, B4-04, B4-09)
- **Observación del profesor:** integrar en **B2-02 y en la política transversal de validación**. Si la unidad ya está junto al campo, permitir escribir solo el valor; valorar aceptar también la unidad correcta escrita. **Una confusión de formato no es un error conceptual.**
- **Probado [AUT]:** mantener signo, inverso y decimal equivalente en «Opuesto»; `−1` en «Valor absoluto»; distancia negativa, `|b|−|a|`, `a+b` y solo `|b|` en «Distancia» → todos «**Todavía no. Revisa la idea o prueba otra estrategia.**» sin distinguir el error. Ver B2-02.
- **Formato:** `4 m` (con unidad) → «Introduce una respuesta válida. Usa una fracción, decimal o entero según se pida.»; el mensaje no dice que la unidad ya está en el enunciado.
- **Ayuda de ejemplo:** el feedback mostrado tras un fallo en «Opuesto» incluye la prueba aritmética (1/6 + (−1/6) = 0), útil, pero tras el error se ve la respuesta correcta sin pedir nueva reflexión (en Desafío es un solo intento, ver B4-05).
- **Prueba de aceptación:** «mantener el signo del opuesto», «cambiar siempre el signo del absoluto» y «distancia negativa» producen mensajes distintos que nombran la idea a revisar (sin presuponer el razonamiento).

## B4-17 · Microlecciones, pistas y soluciones: definiciones de una frase, pistas que dan el algoritmo, soluciones simbólicas (amplía B3-09, B3-25, B4-03, B4-11) — **Alta** [OBS] [AUT]
- **Observación del profesor (confirmada Alta):** conservar las definiciones correctas y la comprobación «número + opuesto = 0»; mejorar con **ejemplos contrastados y representaciones**.
- **Microlecciones [OBS]:** «El opuesto de a es −a: la suma de ambos es cero» (regla operativa; nunca se muestra qué significa «simétrico»); «El valor absoluto es la distancia al cero. Nunca es negativo» (empieza por el significado, bien, pero sin figura ni ejemplo); «La distancia entre a y b es el valor absoluto de su diferencia» (fórmula antes del significado). **Nova no explica el significado antes de dar la regla en opuesto y distancia**, y en ninguno de los tres se contrastan opuesto y valor absoluto.
- **Ejemplo resuelto [OBS]:** «Escribe el opuesto de −1/8: −1/8 + (1/8) = 0», «Calcula |−2/3| = 2/3», «|7/2 − (−2)| = 11/2 m», sin recta ni explicación del paso.
- **Pistas [AUT]:** «Opuesto»: pista 1 «Cambia el signo, no el tamaño» (algoritmo), pista 2 = microlección; «Valor absoluto»: pista 1 «La distancia es no negativa» (no ayuda a calcular); «Distancia»: pista 1 «La distancia no es negativa», pista 2 = microlección. Ninguna orienta según el error.
- **Soluciones [AUT]:** «3 + (−3) = 0», «|b − a| = …» (con mezcla ASCII/tipográfica de signos, p. ej. `3 + (-3)`, `|3 − (-1)| = 4 m`, ver B4-08); la solución de distancia ofrece «Calculadora de comprobación» además del cuadro «Explica tu estrategia» sin modelo (B4-11).
- **Identificar errores ajenos y justificar:** ningún ejercicio pide valorar la respuesta de otro ni justificar («Ana dice que |−3|=−3: ¿tiene razón?»).
- **Prueba de aceptación:** la microlección explica el significado con la recta antes de la regla, contrasta opuesto y valor absoluto con un ejemplo; las pistas orientan por el error; la solución muestra la recta.

## B4-18 · Detalles menores — **Baja** [OBS] [AUT]
- **Observación del profesor:** **unificar el signo menos** en las expresiones visibles. No se consideran defectuosos los ejercicios iniciales sencillos ni la política de primer intento del Desafío.
- **Mezcla de signos:** el enunciado muestra `-2` (guion ASCII) junto a `−9/2` (menos tipográfico) en la misma frase de «Distancia» («posiciones… son -2 y 9/2 m») y en «Opuesto de -3»; igual que en B4-08.
- **Desafío [OBS]:** 3 preguntas (una por tipo: Opuesto, Valor absoluto, Distancia), un único intento; con un fallo deliberado en la primera → «¡Actividad terminada! 2/3 resueltas · 2 al primer intento válido sin ayuda» y el texto «Sigue practicando los tipos de ejercicios que te faltan». Consistente con la política de B4-05.
- **Ejemplo trivial:** en Aprender, la pregunta inicial «Escribe el opuesto de 1» tiene la misma estructura que el ejemplo y no necesita equivalencias.

## Ampliaciones de hallazgos previos (Bloque 4, objetivo 3)
- **B2-02 / B3-14 / B4-04 / B4-09:** feedback genérico (B4-16).
- **B2-16 / B3-22 / B4-02 / B4-06 / B4-07:** bancos con amplitud numérica limitada (numeradores ≤9, denominadores ≤12) y poca diversidad conceptual (B4-13, B4-14).
- **B3-12:** atajos de un solo término: «cambiar el signo» y «sumar absolutos» (B4-13, B4-14).
- **B3-09 / B3-25 / B4-03 / B4-11:** pistas = microlección, soluciones solo simbólicas (B4-17).
- **B3-02 / B4-01:** representación activa disponible en el objetivo 1 pero no reutilizada aquí (B4-15).

## Positivos Bloque 4 (objetivo 3)
- Los tres conceptos (opuesto, valor absoluto, distancia) están separados en tipos con vocabulario correcto; «el valor absoluto es la distancia al cero» y «nunca es negativo» se enuncian con precisión.
- «Distancia» usa contexto de posiciones respecto a una referencia, con unidades, y fracciones y enteros [OBS].
- Validación de formato flexible (fracción, entero, decimal, coma, signo tipográfico) y mensaje claro cuando la entrada no es un número [AUT]; la solución del opuesto incluye la comprobación aritmética que da sentido a la definición [OBS].
- El Desafío cubre uno de cada tipo y registra honestamente el primer intento [OBS].

## Observación pedagógica global del objetivo 3
El objetivo nombra bien los tres conceptos, pero los trabaja como **cálculos aislados de un paso, sin representación** y con bancos donde las confusiones típicas (opuesto = valor absoluto, «sumar absolutos», distancia como longitud sin orientación) **coinciden con la respuesta correcta** o no pueden detectarse. Conviene conservar los tres tipos y el contexto de posiciones, y añadir recta, cero, mismo signo, decimales, equivalentes, contraste opuesto/valor absoluto y retroalimentación específica. Sin ecuaciones ni inecuaciones con valor absoluto.

### Pendiente en este objetivo
- Error «mantener el signo» en valor absoluto de un negativo y valor absoluto negativo en pares con a<0 no probados uno a uno; «Nueva ronda», progreso y «Ya sé hacerlo»; muestreo pequeño (4 cargas por tipo, el resto por código); teclado iOS, móvil, PC, inglés.

---

# SÍNTESIS DEL BLOQUE 4 — «Más allá del cero» (objetivos 1-3, B4-01…B4-18)

**1. Contenidos y destrezas cubiertos**
- Lectura y colocación de fracciones/enteros en una recta de −2 a 2 con graduación igual al denominador (objetivo 1) [OBS][AUT].
- Comparar dos racionales, ordenar cuatro y encontrar un racional intermedio (objetivo 2); validación de respuestas abiertas rigurosa [OBS][AUT]; exploración de la densidad con 3 preguntas conectadas [OBS, un recorrido].
- Opuesto, valor absoluto y distancia entre una posición negativa y otra positiva con contexto (objetivo 3) [OBS][AUT].

**2. Carencias curriculares** (respecto a A.4 y MathBits fichas 16-23)
- Recta con graduación, extremos y cero variables, decimales y equivalencias en la recta (B4-01, B4-02); comparación con «=», decimales, cercanía a 0 y orden de más de 4 números con cero y signos variables (B4-07, B4-08); densidad con extremos distintos (B4-06); cero, decimales y contraste opuesto/valor absoluto, distancia entre números del mismo signo o iguales y desplazamiento orientado (B4-13, B4-14); contextos significativos (altitud, temperatura, diferencias respecto a una referencia) y longitudes de segmentos como en MathBits.

**3. Problemas pedagógicos transversales**
- Feedback genérico (B2-02: B4-04, B4-09, B4-16). Bancos de amplitud numérica limitada y de poca diversidad conceptual (B2-16, B3-22: B4-02, B4-06…B4-08, B4-13, B4-14). Microlecciones, pistas y soluciones mínimas, sin conectar con recta ni equivalencias (B3-09, B3-25: B4-03, B4-11, B4-17). Atajos de un solo término, a distinguir de estrategias válidas (media, separar signos, contar intervalos tras interpretar el tamaño). Ausencia de representación en los objetivos 2 y 3 (B4-15). Formato de signo inconsistente (B4-08, B4-18).

**4. Funcionalidades que conviene conservar**
- La recta con marcador y stepper accesible; las entradas flexibles (coma/punto, equivalentes, fracción/decimal) y los mensajes de formato; la validación de Densidad (cualquier racional intermedio, rechazo de extremos y valores fuera, equivalentes y decimales); la media como estrategia válida (complementarla, no eliminarla); la exploración de densidad con preguntas conectadas; los distractores plausibles en Ordenar; el contexto de posiciones en Distancia; la política provisional de «≥3 ejercicios, uno de cada tipo» (mejorar su explicación).

**5. Pruebas pendientes de los tres objetivos**
- Obj. 1: Desafío 3/3, «Nueva ronda», progreso, arrastre real del marcador, errores fuera del muestreo. Obj. 2: Desafío, errores uno a uno de «Comparar»/«Ordenar», pares muy próximos (no generables). Obj. 3: errores restantes de valor absoluto, «Nueva ronda», progreso. General: teclado iOS, lector de pantalla, móvil/PC/inglés, muestreo estadístico del banco. Ver COBERTURA.md.

**Valoración:** el Bloque 4 **puede considerarse cerrado con cobertura razonable**. Hay interacción directa en los 3 objetivos con exploración, errores plausibles, pistas, soluciones y Desafío; los hallazgos de diseño (bancos, ausencia de representación y feedback) se confirman por código o patrón repetido. Lo no probado son comprobaciones de detalle y entornos, no hipótesis que cambien las conclusiones.
**Tipos de evidencia:** *interacción* (iPad/Playwright): B4-01…B4-05, B4-06…B4-12 (Densidad, Comparar y Ordenar, exploración), B4-13…B4-18. *Código*: alcance de bancos, `assess`/`parseNum`, mecanismo de comparación en coma flotante (verificado además con 6,3 M casos). *Hipótesis* ([SOSP]): ninguna abierta que sustente un hallazgo; los distractores de Ordenar y la política exacta del contador de «Nueva ronda» siguen por verificar.


---

# BLOQUE 5 — Todo cambia (Espacio 4) · Objetivo 1 «Comprendo los signos»

**Estructura del Espacio 4 (4 objetivos, 11 tipos):** 1 «Comprendo los signos» (`signadd` «Sumar un negativo», `signsub` «Restar un negativo»; 0 exploraciones) · 2 «Sumo y resto fracciones y decimales» (`add` «Suma de fracciones», `sub` «Resta de fracciones», `decadd` «Decimales con signo»; 0 exploraciones) · 3 «Quito paréntesis y elijo estrategias» (`brackets`, `strategy`, `erroradd`; **1 exploración «Deshacer un cambio»**) · 4 «Resuelvo problemas de cambios» (`balance` «Cambios de cantidad», `missing` «Cambio desconocido», `estimate` «Estimar y comprobar»; 0 exploraciones) [OBS en pantalla, `b5_o1_scan.py`]. **Solo se audita el objetivo 1**; los otros tres no se han abierto más allá del listado.
**Alcance y método:** iPad 820×1180 táctil, español, Videojuegos+Deportes, `localStorage` limpio. Recorrido como alumno (`b5_o1_aprender.py`: Aprender ×2 con ejemplo, 8 cargas por tipo; `b5_o1_errores.py`/`b5_o1_heuristica.py`: 9 errores plausibles por tipo en 2 cargas, pistas, solución, formatos; `b5_o1_pistas.py`; `b5_o1_desafio.py`: Desafío 3/3) y después inspección localizada (`opQ`, `feedback`, `def('signadd'|'signsub')`, `ratio`/`signed`) y réplica del generador (`b5_o1_banco.py`, 200 000 casos por tipo). Referencias: MathBits «Sumas y restas de números racionales» (los cuatro casos: sumar/restar un positivo y un negativo, con la deducción «cuando b = 0») y la adecuación A2-A3-A4 (aciertos: justificación razonada de los signos y «restar un número equivale a sumar su opuesto»). Sin cambios en el HTML.

## B5-01 · Los signos se enseñan como regla sobre cálculos aislados: sin cantidad inicial/cambio/final, sin contexto y sin recta — **Alta** [OBS] [COD] (ver B4-15, B4-17)
- **Qué vive el alumno [OBS]:** Aprender: «Sumar un número negativo equivale a restar su valor absoluto» / «Restar un número equivale a sumar su opuesto. Restar un negativo supone sumar un positivo» + un ejemplo que es **solo el cálculo** (`−4/5 + (−3/5) = −7/5`; `1/8 − (−4/8) = 5/8`) y la pregunta «Calcula −1/2 + (−1/2)». Nada explica *por qué* (qué ocurre con una cantidad que aumenta o disminuye), y ninguna de las pantallas (lección, ejemplo, práctica, solución, Desafío) tiene recta, barra ni contexto: 8+8 cargas de Practicar son todas «Calcula a ± (−b)» [OBS], `world:-1` (sin tema) [COD].
- **Significado de la operación:** no se distingue cantidad inicial, cambio y cantidad final; no se interpreta un aumento, una disminución o un desplazamiento; el signo del número («−b») y el signo de la operación («+», «−») aparecen siempre juntos (`a + (−b)`, `a − (−b)`) sin que se pida separarlos o contrastarlos; «restar = sumar el opuesto» se enuncia pero **no se muestra** (la solución nunca escribe `a − (−b) = a + b`).
- **Frente a MathBits:** el material deduce las reglas desde `a + (b − 1,5) = a + b − 1,5` y desde «cuando b = 0», es decir, con sentido; aquí se parte del enunciado de la regla.
- **Recomendación (sin aplicar):** reutilizar el motor común de recta (observación B4-15): `a` en la recta y un desplazamiento (hacia la derecha/izquierda); una situación de cambio (cantidad inicial, cambio, final) en al menos una variante; ejemplo con el paso «a − (−b) = a + b» y su recta; el sentido (dos negativos que se «suman» se alejan del cero; quitar una deuda…) antes de la regla.
- **Prueba de aceptación:** una tarea de cada tipo se explica sobre una recta o en una situación de cambio, y la solución escribe el paso de signos antes de operar.

## B5-02 · Bancos de un solo patrón: el segundo término es siempre negativo y el nombre del tipo ya dice qué hacer — **Alta** [AUT] [COD] (ver B2-16, B3-22, B4-13; observación del profesor sobre signos)
- **[COD]** `opQ(w,'+'|'−',false,true)`: `a=signed()` (±n/d, n∈1…9, d∈{2,3,4,5,6,8,10,12}, reducida) y **`b=neg(ratio())`: siempre negativo**; nunca cero, nunca decimal. La operación es la del tipo.
- **Réplica del generador (200 000 casos/tipo) [AUT]:** a entero 16,6 % (b entero 16,6 %, solo por simplificación); resultado **entero 8,6 %**, **cero 1,7 %**, impropio 60 %; **el signo del resultado es predecible**: en «Sumar un negativo» sale negativo el 74 % de las veces; en «Restar un negativo» positivo el 74 %. Relación de denominadores: múltiplos 47 %, coprimos 33 %, iguales 13,5 %, otros 6 %.
- **Consecuencia:** quien aplique «sumar un negativo → restar el número; restar un negativo → sumar» **por la palabra del título** acierta el 100 % sin interpretar signos; no existen «sumar un positivo» ni «restar un positivo» (los otros dos casos de MathBits), ni un primer término con operación implícita (`−a − b`), ni decimales, ni el 0 (el caso de deducción de MathBits). El contraste que da sentido a la regla («+(−b) frente a −(−b) frente a +(+b)») no se puede trabajar.
- **Errores no provocados:** «restar un negativo como si fuera positivo» y «confundir signo del número y de la operación» solo se producen si el alumno ya los tiene; el banco no los distingue de la respuesta correcta porque el contraste no aparece.
- **Recomendación (sin aplicar):** en Practicar y Desafío mezclar las cuatro combinaciones (+(+b), +(−b), −(+b), −(−b)) con tipos que no revelen la operación; incluir a=0, b=0 y enteros; mantener los ejercicios directos actuales como base.
- **Prueba de aceptación:** en 20 cargas aparecen las cuatro combinaciones, un cero, un entero y un resultado de cada signo sin patrón fijo por tipo.

## B5-03 · Feedback: solo se detecta «sumar denominadores»; el resto, incluido cualquier error de signo, recibe «Todavía no» (y esa única rama puede atribuir mal) — **Alta** [AUT] [COD] (amplía B2-02, B4-04; ver B4-16)
- **Comprobado por interacción en 4 cargas [AUT]** (2 por tipo; mensajes copiados del `role=status`):
  - `suma de numeradores y de denominadores` (`2/7`, `−17/11`, `1/3`, `−1/6`) → «Parece que has sumado denominadores. Busca partes del mismo tamaño.» ✔ orienta (nombra la idea de partes iguales).
  - **Ignorar el signo del 2.º término** (`a+|b|`), **resultado con signo cambiado**, **operación contraria** (`a−b` por `a+b`), **amplificar solo el denominador** (`2/12`), **denominador común sin transformar el numerador** (`−8/15`, `4/72`) y «restar numeradores y denominadores» (`4/1`) → todos «**Todavía no. Revisa la idea o prueba otra estrategia.**» [AUT]. En un objetivo **dedicado a los signos ni un mensaje habla de signos**.
  - **Falsos atribuidos [OBS+COD]:** (a) `0/15` en `−2/3 − (−2/5)` (la respuesta 0, que no es sumar denominadores) recibe «has sumado denominadores» porque la rama compara por valor (`eq(p,(a₀±b₀)/(a₁+b₁))` y esa fracción vale 0); (b) con **denominadores iguales** (`−8/3 − (−7/3)`) la respuesta `−1/6` recibe «Busca partes del mismo tamaño», cuando las partes ya son iguales y lo que falla es que el denominador no cambia.
  - Fuera de `÷` (inversión del dividendo), no hay más ramas específicas: los errores de signo, de amplificación y de operación no tienen soporte.
- **Valor:** la rama existente es correcta para su error y la comparación por valor admite equivalentes.
- **Recomendación (sin aplicar):** mensajes que nombren la idea a revisar sin presuponer razonamiento: «¿Sumas o restas el valor sin signo?» (a±|b|), «Comprueba el signo del resultado respecto a la posición de a», «Cambia el denominador común: ¿multiplicaste también el numerador?», y en denominadores iguales «el denominador no cambia».
- **Prueba de aceptación:** `a+|b|`, resultado opuesto, operación contraria y «amplificar solo el denominador» producen cuatro mensajes distintos; `0` no se interpreta como suma de denominadores.

## B5-04 · Pistas y soluciones sin el paso de signos: la pista 1 habla de decimales y de denominador común, la pista 2 es la microlección — **Alta** [OBS] [AUT] [COD] (amplía B3-09, B4-11, B4-17)
- **[OBS]** Pista 1 (idéntica en los dos tipos): «En fracciones usa denominador común. En decimales alinea las comas.» (`opQ`: el mismo texto para `+` y `−`, también cuando el ejercicio **no tiene decimales** ni nada que ver con el signo). Pista 2 = microlección («Sumar un número negativo equivale a restar su valor absoluto» / «Restar un número equivale a sumar su opuesto…»). No hay pista que oriente según el error ni que use el ejemplo concreto.
- **Solución [OBS]:** `5/15 + (−27/15) = −22/15`, `3/8 − (−12/8) = 15/8`, `−10/15 − (−6/15) = −4/15`: **solo** el resultado de pasar a denominador común (`steps` de `opQ`) y la operación final; el paso del objetivo (quitar el paréntesis: `+(−b) = −b`, `−(−b) = +b`) **nunca aparece**; tampoco dice cómo se obtuvo el denominador común (amplificar; ver B5-05). En un ejemplo con entero (`3 + (−1)`, primera carga de Aprender) el paso se muestra como `3/1 + (−1/1) = 2` [OBS, texto leído «3 1 + ( −1 1 ) = 2»]: los enteros se escriben como fracciones de denominador 1 sin que haga falta.
- **Recomendación (sin aplicar):** pista 1 sobre el signo («Primero decide si el resultado queda a la derecha o a la izquierda de a»), pista 2 sobre el denominador común, solución con las tres líneas (signos → denominador común → resultado) y recta; no mostrar `/1`.
- **Prueba de aceptación:** la solución muestra el paso de los signos y la pista 1 no menciona decimales cuando el ejercicio no los tiene.

## B5-05 · Conexión con equivalencias y simplificación: el procedimiento usa amplificación pero no la nombra; la respuesta sin reducir se acepta en silencio — **Media** [OBS] [COD]
- **Denominador común:** `opQ` calcula `common=a₁·b₁/mcd(a₁,b₁)`, es decir, **siempre el mínimo común denominador**, y la solución lo muestra sin decir «mínimo»; no se contrasta con «un denominador común cualquiera» (`a₁·b₁`), aunque la validación **sí admite** cualquier procedimiento válido [AUT]: `−118/60` para `−59/30` → «¡Correcto!»; `26/24` para `13/12` → «¡Correcto!»; `−0.85` (decimal exacto) → «¡Correcto!».
- **Equivalencias:** el enunciado y la pista nombran «partes del mismo tamaño» solo en el mensaje de sumar denominadores; la solución muestra `1/3 = 5/15` **sin decir que 5/15 es equivalente a 1/3** ni enlazar con el explorador de amplificar del Espacio 2. En este objetivo no hay botón «Repasar fracciones equivalentes» (ver Regresión pendiente, COBERTURA.md).
- **Simplificación:** el enunciado «Calcula» no exige respuesta reducida y acepta cualquier equivalente: **conforme a la política del proyecto** (solo se exige simplificar cuando la tarea lo pide); el mensaje «¡Correcto!» no avisa de que `26/24` se puede simplificar (la reducción es presentación opcional, pero convendría decirlo) [OBS].
- **Decimal no exacto [OBS]:** `−1,8333…` (ya ver B4-12) → «Introduce una respuesta válida…», mensaje de formato correcto pero no explica que la respuesta no es un decimal exacto.
- **Prueba de aceptación:** la solución dice «5/15 es equivalente a 1/3 (amplificamos ×5)» y, cuando la respuesta correcta no está reducida, un mensaje «Correcto. También puedes escribirlo como …».

## B5-06 · Detalles menores — **Baja** [OBS] [AUT]
- **Signo menos (ver B4-18):** el enunciado mezcla ASCII y tipográfico: `Calcula 3 + (-1)`, `−9/2 + (-2)`, `-4 − (−3/8)`, `5/6 − (-1)`.
- **Contador «0/3 (mínimo; uno de cada tipo)»** en un objetivo de **2 tipos** (el Desafío tiene 3 preguntas: signadd, signsub, signsub en la ejecución observada) [OBS]; coherente con la política (≥3 ejercicios, uno de cada tipo; ver B1-07, B4-05) pero el texto «uno de cada tipo» con 2 tipos y mínimo 3 no se entiende sin explicación.
- **Placeholder fijo «3/4»** en el campo de respuesta de todos los ejercicios (también cuando la respuesta es −59/30 o un decimal); ver B1-03 [OBS].
- **Contador de Practicar «1/1»** durante el ejercicio (no refleja progreso real; ver B2-16) [OBS].

## Ampliaciones de hallazgos previos (Bloque 5, objetivo 1)
- **B2-02 / B4-04 / B4-09:** solo la rama «sumar denominadores» orienta; el resto es «Todavía no» (B5-03).
- **B2-16 / B3-22 / B4-13:** el segundo término siempre negativo y el tipo anuncia la operación (B5-02).
- **B3-09 / B4-11 / B4-17:** pistas = microlección, soluciones simbólicas sin el paso conceptual (B5-04).
- **B4-15 y observación del profesor (motor común de recta):** sin recta también en el Espacio 4 (B5-01).
- **B4-18, B1-03, B1-07:** signo menos mixto, placeholder fijo y texto del contador (B5-06).

## Positivos Bloque 5 (objetivo 1)
- **Validación [AUT]:** acepta equivalentes sin reducir (`−18/20`, `26/24`) y decimales exactos (`−0.85`, `−3.7`), rechaza opuestos y errores de signo y reconoce entradas no numéricas (`cero`, vacío) con «Introduce una respuesta válida» sin penalizar como error matemático.
- **Desafío [AUT]:** 3 preguntas, un intento, resumen «3/3 resueltas · 3 al primer intento válido sin ayuda» y «¡Objetivo conseguido!»; el objetivo pasa a «Ya sé hacerlo» y ambos tipos se marcan ✓ en la pantalla del objetivo.
- **Contenido:** denominadores iguales, múltiplos y coprimos aparecen todos; hay enteros y fracciones y resultados de ambos signos; el enunciado separa con paréntesis el signo del número del signo de la operación (`a − (−b)`).
- **Procedimiento mostrado:** la solución pasa a denominador común antes de operar (conecta con amplificar), aunque sin nombrarlo (B5-05).

## Observación pedagógica global del objetivo 1
El objetivo acierta en aislar el caso difícil (restar un negativo) y en dejar espacio a procedimientos distintos, pero **entrena una regla de signos sin sentido**: solo se presentan dos de los cuatro casos de MathBits, siempre con el segundo término negativo, el título anuncia la operación, no hay recta ni situación de cambio y los errores de signo reciben «Todavía no». Conviene conservar los ejercicios directos y la validación flexible, y añadir el contraste de los cuatro casos, una representación común y feedback que nombre la idea de signo. Los objetivos 2-4 del Espacio 4 (suma/resta de fracciones y decimales, paréntesis y estrategias, problemas de cambio) **no se han auditado**.

### Pendiente en este objetivo
- Aprender: error probado solo en el ejemplo, no en la pregunta final; «Prefiero practicar» en Desafío; «Nueva ronda» y progreso persistente; arrastre/teclado iOS; móvil, PC e inglés.

---

# BLOQUE 5 (cont.) — Espacio 4, objetivos 2-4 (auditoría abreviada)
Metodología: recorrido representativo en iPad/español (Aprender + 3 cargas de Practicar por tipo; script `b5_o234_scan.py`), regresión (`b5_regresion_repasar.py`) y lectura localizada del código. No se repiten los transversales (feedback genérico B2-02/B5-03, microlecciones y pistas mínimas B3-09/B4-11/B4-17, ausencia de síntesis, ausencia de recta B4-15, bancos pequeños B2-16/B3-22, signo menos mixto B4-18/B5-06); aplican también a `add`, `sub`, `decadd`, `brackets`, `strategy`, `erroradd`, `balance`, `missing` y `estimate`. Los Desafíos 2-4 no se ejecutaron (mismo mecanismo que el del objetivo 1).

## B5-07 · Los problemas de cambios no exigen interpretar: el valor inicial es siempre positivo y el cambio siempre una disminución; la operación la anuncia el tipo — **Alta** [OBS] [COD] (ver B5-02, B1-03; prioridades «cantidad inicial/cambio/final»)
- `changeQ` (l.118): inicial = `F(10..20, 2)` (>0), cambio = `−(1..8)/2` (siempre negativo). Así, `balance` da siempre «final = inicial − algo» (final siempre positivo) y `missing` da siempre una respuesta **negativa**. Nunca hay aumento, cero, cantidad inicial negativa ni **cantidad final negativa ≠ disminución** (confusión que el temario pide trabajar).
- El tipo se llama «Cambios de cantidad» / «Cambio desconocido» y la microlección da la fórmula: el alumno no elige operación, ni distingue cambio, combinación y comparación; falta «cantidad inicial desconocida». Se resuelve por plantilla («valor inicial… cambio de… valor final»), no por palabras clave, pero sin necesidad de interpretar.
- El «contexto» es una ficha «Registro de un camino de bloques en Minecraft / tramo de entrenamiento del Real Zaragoza» con m/km: un solo tipo de magnitud (longitud) para toda la serie y sin sentido de «cambio con signo» (¿ganar/perder?). `missing` pide «cambio con signo» sin decir qué significa el signo.
- **Implementación:** parametrizar signo y orden (inicial/cambio/final), incluir aumentos, cero y finales negativos, preguntas de elección de operación y de interpretación del signo (disminución vs. final negativo), magnitudes variadas (temperatura, saldo, nivel).

## B5-08 · Suma y resta de fracciones: sin negativos ni impropias en la representación, un único denominador común (el mcm calculado por el programa) y contextos de «unes/retiras» siempre positivos — **Media** [OBS] [COD] (ver B5-02, B5-05)
- `opQ`: denominadores de `{2,3,4,5,6,8,10,12}` (se cubren iguales, múltiplos y coprimos) y signos aleatorios, pero la guía `commonDenominatorGuide` (l.254) usa **siempre** `a·b/mcd` (= mcm) y la rotula «Misma unidad, mismo tamaño de parte»: no se distingue *denominador común* de *mínimo común denominador* ni se muestra el producto de denominadores como alternativa válida (el validador sí acepta cualquier equivalente). Las **barras** solo se dibujan con fracciones propias positivas y d ≤ 30; con negativos o impropias (la mayoría del banco) solo hay texto.
- Contextos de Practicar (`unes 1 km y 3/8 km`, `retiras 3/8 km`): plantillas «unes/retiras» con operandos positivos y unidad km; el resto son cálculos directos. Se valora que existan, pero la operación vuelve a ir anunciada por el verbo (B5-07).
- `decadd` mezcla cálculo directo con decimales y, cuando hay datos (`measureFacts`), diferencias de medidas con unidades (positivo). La pista/ejemplo convierte a fracciones /100 sin explicar la alineación decimal que anuncia la microlección.

## B5-09 · «Repasar fracciones equivalentes»: conserva el estado, pero el explorador está desconectado del ejercicio y solo aparece tras una pista o un intento — **Media** [INT] [COD]
- **Regresión ejecutada (iPad):** `add` en Practicar con 1 intento fallido, 1 pista y respuesta parcial «7/» sin comprobar → botón «Repasar fracciones equivalentes» → explorador (×2…×6, ÷2…÷6, «Practicar amplificación/simplificación») → «Volver» → **se conservan** enunciado, datos, respuesta parcial (`draft`), pista, intento y estado (`attempts=1, hints=1, checked=false`). Verificado en pantalla y en `localStorage`. La navegación usa `state.eqBack`. El clic en «×2» del script no se resolvió (el nombre accesible es «× 2»); la manipulación se revisó en el código: `eqmultiply/eqdivide` solo modifican `labData()`, no `state.work` ni los registros.
- **Reconocimiento del dominio:** por código, el botón solo se muestra si `guided && (learn || x.hints || x.attempts)`, es decir, cuando el alumno ya ha recibido ayuda o fallado; el explorador no escribe en `record`/`practiced`. Consultarlo no añade ni resta dominio por sí mismo (compatible con las reglas del proyecto), pero tampoco queda registrado.
- Defectos: (1) el explorador arranca con una fracción de ejemplo (4/6), **no con las fracciones del ejercicio**: válido como recurso independiente, pero no ofrece ayuda específica con los operandos. (2) Cabecera «ESPACIO 2 · Una cantidad, muchas formas» sin indicar que se vuelve al Espacio 4; el botón es «Volver» a secas. (3) No aparece al primer vistazo ni en el Desafío sin asistencia. **Matiz (profesor):** que el explorador use un ejemplo independiente no es en sí un defecto (es un recurso formativo autónomo); el defecto es solo la falta de ayuda específica con los operandos del ejercicio cuando se accede desde él, y la rotulación del retorno.
- **Implementación:** abrirlo precargado con las dos fracciones y mostrar la pareja equivalente con denominador común; rotular el retorno («Volver al ejercicio»).

## B5-10 · Objetivo 3: cada tipo entrena un único patrón y `erroradd` tiene distractores absurdos — **Media** [OBS] [COD]
- `brackets`: siempre `a − (b + (c))` (ver estructura en el generador): no hay `a + (b − c)`, paréntesis anidados ni decimales; el paso explicado (`a + (−b) + (−c)`) es correcto y muestra el signo menos distribuido (positivo).
- `strategy`: la «pareja que se cancela» siempre son a y su opuesto (ítems 1.º y 3.º); la microlección promete también «parejas que suman un entero» y no aparece. Elección entre 3 con azar 33 %; no se pide calcular.
- `erroradd`: el error es siempre `1/a + 1/b = 2/(a+b)` (numeradores 1, denominador sumado), con respuestas «Usar denominador común» (correcta), **«Invertir el divisor»** (distractor de división, sin relación) y «Nada». No cubre amplificar solo el denominador, no transformar numeradores, error de signo o resultado no simplificado, y el alumno no corrige: solo elige. La solución («La suma correcta es …») no explica por qué se equivocó.
- `estimate`: Sí/No (50 %); sumandos siempre del mismo tipo (ambos >1/2 o ambos <1/2) y con denominadores fijos 8 y 9; sin negativos, sin restas, sin casos frontera ni justificación escrita; la ayuda («compara con 1/2») basta para resolverlo mecánicamente. La solución explica bien el razonamiento (positivo).
- **Implementación:** más estructuras de paréntesis; análisis de errores con varios errores plausibles de la lista de la tarea y corrección pedida; estimación con casos que exijan 0, 1/2 y 1 y con restas.

## B5-11 · «Deshacer un cambio»: matemáticamente correcta pero estrecha y sin representación — **Media** [COD] (inspección; no ejecutada) (ver B4-15)
- `exploreItems(13)`: posición inicial `a` (2..9 mitades, positiva), cambio `b` negativo; pregunta 2 reutiliza `a`, `b` y `r` («Deshaz el cambio b desde r») → la relación inversa es coherente: `r − (b) = a`; pregunta 3: regla «a − (−b) = a + b» (opción correcta «Sumar su opuesto»). Positivo: reutiliza los datos de la pregunta anterior y enlaza con «deshacer = restar».
- Limitaciones: solo cambios negativos, posiciones positivas, sin cero ni recta pese a hablar de «posición» (B4-15). La pregunta 3 enuncia la regla sin que el alumno contraste casos con cambio positivo; distractor «Cambiar el signo del primer número». «a − (−b)» se entiende como «deshacer una disminución», pero el ejemplo no dice «deshacer resta del opuesto del cambio».

## Positivos Bloque 5 (objetivos 2-4) — conservar
- Ejemplo de `add`/`sub` «Misma unidad, mismo tamaño de parte» con la equivalencia visible (`1/1 = 5/5`) y frase «al cambiar las particiones no cambian las cantidades»: **conexión explícita equivalencias ↔ denominador común**.
- «Repasar fracciones equivalentes» conserva respuesta parcial, pistas, intentos y estado (B5-09).
- Validación flexible: cualquier fracción o decimal equivalente aceptado, sin exigir el mcm.
- Banco de `add`/`sub` con denominadores iguales, múltiplos y coprimos, y signos positivos/negativos; ejercicios directos junto a contextos.
- `decadd` con diferencias de medidas contextualizadas (`measureFacts`); `estimate` con explicación de la regla de comparación con 1/2.
- `brackets`: la solución muestra la distribución del signo.

## Cierre del Bloque 5
La app trata bien el cálculo simbólico de fracciones/decimales y conecta la suma con las equivalencias, pero la parte «Todo cambia» (cantidad inicial/cambio/final, interpretación y elección de operación) está **casi ausente**: solo disminuciones sobre cantidades positivas (B5-07), sin rectas (B4-15), con errores limitados y feedback genérico (B5-03, B2-02). **Prioridades de implementación:** (1) B5-07 + B5-01 con un motor común de recta/barras (B4-15), (2) B5-10 análisis de errores con feedback específico, (3) B5-09 explorador precargado.
Pendiente (no probado): Desafíos 2-4, estimación y `erroradd` con respuesta incorrecta en la app, «Explorar: Deshacer un cambio» en pantalla, móvil/PC/inglés/teclado iOS.


# BLOQUE 6 y 7 — «Multiplica y transforma» / «El poder de los números» (auditoría abreviada, principalmente estática)
**Método:** [COD] lectura de los 24 generadores (`def(...)`, `exploreItems(16|20)`, `assess`, `parseNum`) + [INT] muestra de 300 generaciones por familia en la página (iPad 820×1180, es-ES; `scripts/b67_muestra.py`): 0 excepciones, 0 respuestas no finitas. Transversales ya conocidos (feedback genérico B2-02, sin representación B3-06/B4-15, pistas que dan el algoritmo B4-17, bancos pequeños B3-22) **no se repiten**. No se ejecutaron Desafíos, Aprender en pantalla ni respuestas incorrectas.
**Adecuación curricular:** sin adelantos de 3.º ESO (no hay exponentes negativos, notación científica, raíces no cuadradas ni raíces de negativos). Los validadores aceptan equivalentes (3/6, 0,5) sin exigir irreducible: correcto. Carencia de cobertura frente a MathBits: decimales y mixtos en × y ÷, simplificación cruzada, expresiones largas, estimación de raíces no exactas, potencias de 10.

## B6-01 · × y ÷ solo con fracciones puras y sin trabajar lo que la lección promete — **Media** [COD] [INT]
- `multiply`/`divide` = `opQ(w,'×'|'÷')` sin `dec`: solo fracciones «signed» (a veces enteros por reducción); sin decimales, números mixtos, factor entero explícito, ni más de dos factores. La microlección dice «simplifica antes o después» pero no hay ejercicio ni feedback sobre simplificación cruzada. Paso mostrado `a₀ × b₀ / (a₁ × b₁)` se lee ambiguo (sin paréntesis de fracción) y con enteros sale `2 × 3 / (1 × 1)`.
- Por qué ÷ = × inverso no se justifica con el cuadro de `divcontext` (ver B6-03).

## B6-02 · Se acierta sin comprender: `effect`, `signmul`, `model`, `divzero`, `diverror` — **Alta** [COD] [INT] (ver B2-04, B3-12)
- `effect`: la pregunta pide solo calcular `a × 1/k`; nunca se pide decidir «¿mayor o menor?», ni se usa factor >1, no unitario o negativo, pese a `reason:true`. Es una multiplicación más.
- `signmul`: «Cero» nunca es correcta (50 % de azar con el resto); solo dos signos, sin regla para ≥3 factores.
- `model`: elección entre Multiplicación/División/«Suma» (Suma nunca correcta); se resuelve por palabra clave («cuántas veces cabe» ⇒ ÷, «necesitas … de esa cantidad» ⇒ ×); no se calcula ni hay resta.
- `divzero`: una sola opción con texto («No está definido») frente a «0» y n; no se trabaja 0 ÷ n = 0 ni 0 ÷ 0.
- `diverror`: siempre las mismas tres opciones; la correcta es la única con «inverso del divisor» (atajo textual) y no se corrige un cálculo erróneo concreto.

## B6-03 · `divcontext`: la respuesta siempre es el numerador — **Media** [COD]
- Dividendo `n/d`, divisor `1/d` (mismo d): resultado = n (3..9). Nunca divisor no unitario, resto ni reparto («cuánto toca a cada uno»). El atajo «cuenta las partes» evita comprender por qué ÷ 1/d = × d.

## B6-04 · Jerarquía y «fracción de»: plantillas fijas y paréntesis que anulan la prueba de prioridad — **Media** [COD]
- `mixed`: solo 3 plantillas; en `a + (b) × (c)` los paréntesis redundantes rodean cada factor y no se ve cuándo sobra o falta uno; sin empate × ÷ (izquierda a derecha, que la lección sí enuncia), sin decimales ni anidados. La plantilla 3 mezcla `(b)²` que adelanta potencias (aún no enseñadas, Bloque 7), aceptable pero conviene avisar.
- `fractionof`/`remain`: solo fracciones unitarias 1/2..1/5; `fractionof` nunca «fracción de una cantidad concreta» (la lección lo promete); `remain` es correcto matemáticamente (`(1−a)(1−b)`) pero el alumno nunca elige entre sumar y multiplicar fracciones (error típico sumar a+b).

## B6-05 · Exploración del espacio: solo «inversos»; nada para multiplicación, división ni jerarquía — **Media** [COD] (no ejecutada en pantalla)
- Única `exploreItems(16)`: inverso de 1/k, inverso del entero b, regla «0<a<1 ⇒ inverso >1». Coherente matemáticamente. Carencias: solo positivos; no hay a>1 ⇒ inverso <1, 1 y −1 (autoinversos), ni se contrasta con el opuesto; sin recta/área. `inverse` en Practicar sí usa negativos.

## B7-01 · Base 1 convierte varios ejercicios en ambiguos o triviales — **Alta** [COD] [INT]
- `lawQ` usa `a=F(ri(1,4),ri(2,5))` y `b=F(ri(2,5),ri(2,5))`: sale 1 con alta frecuencia. Muestra (300 generaciones, textos con «(1)»): `samebase` 23 %, `samebasediv` 16 %, `powerpower` 23 %, `sameexp` 44 %, `sameexpdiv` 36 %, `power` 19 %, `zero` 4 %. Ejemplo real: «Expresa (1)^2 ÷ (1)^2 como una potencia de base 1. Escribe solo el exponente»: **cualquier** exponente es correcto matemáticamente, pero el validador (`eq` con la respuesta fija) solo admite uno ⇒ puede marcar mal una respuesta correcta. En `sameexp*` base 1 elimina el cálculo. Solución sencilla de implementar: excluir base 1 (y 0).

## B7-02 · Potencias: exponentes 2-4, `zero` siempre «1», sin los casos que causan error — **Media** [COD]
- `power`/`powerneg`: n 2..4, sin exponente 1 ni mayor; `powerneg` siempre usa el paréntesis explícito: no aparece la forma ambigua `−2²` frente a `(−2)²` (solo `−(2)^2`). `zero`: siempre se teclea 1; sin `−a⁰` ni `0⁰`. Positivo: `powerneg` distingue base dentro/fuera con explicación.

## B7-03 · Propiedades: se responde exponente/base sin operar y el error detectado es único — **Media** [COD]
- `samebase`, `samebasediv`, `powerpower` piden solo el exponente: no se comprueba con el valor numérico ni se contrastan reglas (suma vs. producto de exponentes) salvo `powererror`, que usa siempre base 2, `n+m` vs `n·m`, con distractor absurdo («Multiplicar las bases») y respuesta con texto único. No hay propiedades con bases negativas ni potencia de un cociente.

## B7-04 · Raíces: solo cuadrados exactos de fracciones; sin estimación ni cuadrados enteros — **Media** [COD]
- `root`: `√(a²)` con a=p/q (p≤7,q≤8; a puede ser 1 o entero), contexto del lado de un cuadrado; sin raíces no exactas (aproximar entre dos enteros es contenido de 2.º ESO), sin enteros 49, 144, ni comprobación por cuadrado. `rootmeaning`: la correcta es la única que no tiene «−» ni «±»; atajo posicional. Positivo: enseña explícitamente la raíz principal (no ±).

## B7-05 · Exploración «Potencias que crecen o disminuyen»: solo base <1 — **Media** [COD]
- `exploreItems(20)`: factor 1/k (k 2..4), a² y a³ correctos, regla «disminuye». El título promete «crecen», pero no hay base >1 (sí en `pattern` de Practicar). Pregunta 3 es de 3 opciones y se acierta sin recorrer el patrón. Está asociada al objetivo 3 (patrones/raíces), aunque trata del 1.º.
- Sin exploración para propiedades (obj. 2) ni raíces.

## Positivos Bloques 6-7 — conservar
- Contextos de escala (`effect`, `pattern`, `root`) y de medida (`divcontext`) con `scene(w)`; `remain` con cambio de referencia («lo que queda»); `diverror` conceptual sobre inversión del divisor; `divzero` explícito; validación flexible por valor; solución de `powerneg` y `rootmeaning` (raíz principal); sin adelantos de 3.º ESO; 0 errores/respuestas no finitas en 7 200 generaciones.

## Pendiente (no probado)
Desafíos, Aprender y ejemplos en pantalla de ambos espacios; ejecución de las exploraciones 16 y 20; respuestas incorrectas; móvil/PC/inglés; frecuencia exacta de base 1 con la regex afinada (la medición cuenta «(1)» literal).

## Prioridades de implementación (B6-B7)
1) B7-01 (excluir base 1/ambigüedad). 2) B6-02 (efecto/modelo/signo: pedir decisión y justificar). 3) B6-01/B6-03 (variedad: decimales, divisores no unitarios). 4) Exploraciones B6-05, B7-05. 5) Raíces/estimación B7-04.


# BLOQUE 8 — Progreso, repasos, continuidad y recompensas (auditoría estática + pruebas de lógica)
**Base:** `racionalesMYP3.html`, SHA-256 `6f5103dcb2e8d87d55d2bcc244a559db21ff3dd691aeaa5ae9c40d60885df9e2`, blob Git `0c2de043005057641a3d65f61f681807342dcd0f`. No modificado. **Método:** [COD] lectura dirigida de líneas 200-282; [AUT-lógica] ejecución del JavaScript original en Node.js con DOM y almacenamiento simulados, perfiles desechables y funciones reales del programa. No equivale a recorrido de alumno. Chromium/Playwright no permitió navegar en este entorno (ERR_BLOCKED_BY_ADMINISTRATOR); no se declara probado el navegador. Script `scripts/b8_estado.js`; resultados `resultados_b8.json`.

## B8-01 · Importación/recuperación acepta estados estructuralmente inválidos — **Alta** [COD] [AUT-lógica]
- `validState` (línea 203) permite `explored:null` y `rewardConfig:{}`. Ambos estados pasan el filtro; al combinar con `fresh()` y abrir respectivamente `progress()` o `pkm()`, se producen errores (`null.length`, lectura de `space1` en `ids` inexistente). El flujo de importación real sustituye el estado tras validar y confirmar (línea 276). No se ejecutó el selector de archivos en navegador.
- No basta validar que existan contenedores: comprobar tipos, claves, fechas, modos, rangos de índices, familias, preguntas, respuestas y campos anidados. Migrar explícitamente los campos antiguos que faltan; no aceptar `null` o estructuras malformadas como si fueran válidas.
- **Aceptación:** una partida válida se restaura sin perder borradores; una inválida se rechaza antes de modificar memoria/almacenamiento. Verificar estas dos reproducciones y estados con preguntas incompletas, configuraciones PKM inválidas, registros duplicados y pantalla/actividad incoherente. No presentar la validación como mecanismo de seguridad de evaluación.

## B8-02 · La novedad de un ejercicio queda congelada al crear la sesión — **Alta** [COD] [AUT-lógica]
- `item(q)` calcula `seenBefore` una vez (línea 221); `start` no excluye todas las preguntas de otras sesiones pendientes (línea 224). `evidence` (línea 259) comprueba `r.auto` y el `seenBefore` guardado, no que la firma haya sido practicada entretanto.
- Reproducción con funciones reales `start`, `check`, `go`: generar desafío de Conteo, abrir práctica de árbol, conseguir por generación la misma firma, resolverla en práctica, regresar al desafío y acertar. Resultado: `practiceCorrect:true`, `challengeCorrect:true`, `seenBefore:false`, `credited:true`. También se reprodujo mediante un par de ítems con la misma firma en suma.
- **Aceptación:** reevaluar la novedad contra el historial vigente antes de otorgar evidencia, sin confundir la actividad actual con una vista anterior. Evitar coincidencias con sesiones pendientes cuando haya alternativas. Conservar el trabajo a medias; informar si pasa a revisión. Los casos de corrección del mismo ejercicio y cambios meramente temáticos no otorgan una evidencia nueva. Extender la prueba a repaso espaciado, global, lecciones y múltiples sesiones.

## B8-03 · Desafío global cuenta repeticiones en el resultado y en el logro — **Media** [COD] [AUT-lógica; decisión pedagógica]
- `startGlobal()` crea 18 ítems (3 por espacio). `summary()` calcula el éxito por primer intento sin pistas ni asistencia, pero no comprueba `seenBefore`. Con 18 ítems marcados como vistos y aciertos simulados, `globalDone:true` mientras las evidencias nuevas (`auto`) suman 0. Esta es una prueba de condición lógica, no un recorrido natural de agotamiento de bancos.
- El criterio de 15/18 y al menos 2/3 por espacio se conserva. La app no promete explícitamente en esa pantalla que los 18 sean inéditos. Diferenciar repaso global de demostración sobre preguntas nuevas; decidir si el logro global exige novedad o permite ejercicios previamente vistos. No alterar automáticamente un logro ya conseguido. Evitar un logro imposible en bancos agotados (B2-16).

## B8-04 · El logro de repaso puede contabilizar una recuperación en Desafío — **Baja** [COD] [AUT-lógica; coherencia de mensaje]
- La descripción «Resuelve dos preguntas nuevas de repaso de tipos distintos» sugiere el modo Repasar. `evidence()` también añade a `reviewed` cuando una respuesta nueva sin ayuda resuelve un error anterior desde `auto`/`global`. Prueba: error previo y acierto nuevo en `auto` → `reviewed:true`, error eliminado.
- No es necesariamente un defecto: reconocer la mejora en cualquier modalidad es coherente con el diseño. Preferencia propuesta: conservar el comportamiento y explicar que cuenta una recuperación demostrada aunque se produzca fuera de Repasar. No premiar provocar errores; conservar el camino sin errores anteriores mediante repaso libre.

## B8-05 · Un guardado local ilegible se reemplaza al arrancar sin conservar copia ni aviso — **Alta** [COD] [AUT-lógica]
- Al cargar (línea 204), JSON ilegible/estructura no válida activa `storageWarn` y deja `state=fresh()`. `render()` guarda al terminar, incluso durante el arranque; `save()` reemplaza la clave original y borra el aviso si la escritura funciona (líneas 205, 267, 278). Prueba de arranque con JSON truncado: `overwritten:true`, `notice:""`, `storageWarn:false`.
- **Aceptación:** preservar el valor original hasta que el usuario decida restaurar, importar o reiniciar; advertencia persistente y opción de exportar copia de recuperación. Separar error de lectura/validación de error de escritura. Probar también cuota agotada y almacenamiento bloqueado en navegador real, sin datos de alumnos.

## Ampliaciones de hallazgos existentes
- **B7-01 [COD] [AUT-lógica]:** además de la base 1 en ejercicios de completar exponentes, `sameexp` y `sameexpdiv` piden una base sin restringirla a positiva. Para un exponente par, la base negativa opuesta también produce el mismo valor. Ejemplo comprobado: `(1/5)^2 × (2)^2` permite base `2/5` y `−2/5`; `assess` solo admite la primera. En la última ejecución, `(2/3)^4 × (1)^4` rechazó `−2/3`. Resolver de forma explícita: pedir base positiva o aceptar ambas cuando corresponda. No eliminar los ejercicios conceptuales con base 1.
- **Preferencias temáticas (anticipación del Bloque 9):** el archivo auditado coincide byte a byte con `level-up-racionales-2eso-v1.5.html`; existe una v1.6 de referencia que corrige preferencias en sesiones guardadas. Prueba de lógica: actividad sin empezar con Anime, cambio a Deportes y reanudación: v1.5 conserva mundo 5; v1.6 lo cambia a 7. Incorporar selectivamente las correcciones de v1.6 durante la implementación y verificar que preservan borradores y casos conectados; no sustituir la base auditada sin una revisión del diff. El resto de la auditoría temática sigue pendiente.
- **B1-07/B2-07:** `mastered` exige al menos tres firmas autónomas y una de cada familia, no necesariamente tres tipos. `studied` se activa por lección hecha, práctica o evidencia autónoma; la exploración puede contribuir a través de `practiced`. Explicar la diferencia entre aprendizaje y dominio; conservar los criterios acordados.
- **B2-19:** `summary` agrega `explored` solo al alcanzar el resumen con todas las preguntas correctas; la marca no se concede por abrir la exploración. No se ejecutó este camino en navegador en B8.
- **B2-16:** `startSpaced` descarta candidatos cuya firma coincide con el historial y con sesiones guardadas; cuando el banco se agota, ofrece repaso libre. Ampliar bancos para evitar que no puedan alcanzarse los reconocimientos posteriores.

## Positivos verificados y funcionalidad a conservar
- [AUT-lógica] Pregunta asistida: `practiced=1`, `auto=0`; fallo posterior a dominar un objetivo: dominio conservado, error pendiente.
- [AUT-lógica] Repaso espaciado: un objetivo dominado no produce preguntas debidas el mismo día; al simular >24 h aparecen `signadd` y `signsub`; una práctica no cambia `first`; se crea una sesión de dos preguntas y se retoma idéntica desde Inicio. No se ejecutó el ciclo de 24h en navegador ni el cierre completo.
- [COD] La cola limita a cinco preguntas, conserva la sesión pendiente y ofrece posponer 24 h. El dominio y `globalDone` son acumulativos. Las recompensas principales no requieren consolidación espaciada. El indicador `consolidated` se concede también con un acierto autónomo nuevo tras 24 h en otros modos: comportamiento compatible con reconocer aprendizaje duradero, no restringirlo sin motivo a un único botón.
- [COD] Nova prioriza actividad a medias, microlección pendiente, error y objetivo siguiente; conserva acceso libre a espacios. La prueba anterior B2 verificó parte de la lógica por interacción. No se probaron todos los escenarios de prioridad en B8.
- [COD] La importación solicita confirmación antes de sustituir y el reinicio solicita confirmación; exportación serializa el estado. Corregir B8-01/B8-05 conservando estas protecciones.
- [COD] Pokemáticos: `pkmCrc8`, `pkmCrc32` y `generateRewardCode` coinciden exactamente con `racionales.html` (app de 3.º ESO de referencia). Configuración por defecto `null`; 11 claves de recompensa (6 espacios, global y 4 logros), sin source/Activity ID definitivos. [AUT-lógica] código de prueba ficticio determinista (34 caracteres incluidos separadores), distinto para diferente Activity ID. No se han acordado IDs reales ni probado canje en Pokemáticos. Preservar el generador exacto y la advertencia de que los códigos locales no son evidencia segura.
- [COD] Las preferencias visuales se guardan en una clave aparte del progreso; la exportación JSON no incluye esa clave. Valorar incluirlas en la futura política de exportación sin mezclar el respaldo de progreso con el HTML offline. No se ha comprobado exportación/importación con navegador.

## Cierre de la pasada B8
Cobertura razonable de la lógica central para planificar correcciones; tres defectos de prioridad Alta reproducidos a nivel unitario (B8-01, B8-02, B8-05), dos cuestiones de coherencia/decisión (B8-03 y B8-04), más ampliación matemática de B7-01. No declarar B8 funcionalmente exhaustivo: pendientes importación/exportación, cancelación, reinicio, copia de seguridad, recarga de múltiples sesiones, recorrido real de repasos y logros, fallo de escritura, teclado/iPad físico y canje externo. Estas pruebas se deben concentrar después de las correcciones, mediante Codex/Playwright. Siguiente: Bloque 9, auditoría abreviada de contextos, traducción y accesibilidad/coherencia; después síntesis y plan de implementación. No modificar HTML ni activar Pokemáticos sin acuerdo.


# BLOQUE 9 — Contextos, idiomas y accesibilidad (abreviado)
**Método:** [COD] inspección de HTML/JS, [AUT-lógica] Node.js con DOM y almacenamiento simulados (mismo enfoque B8), una generación por familia y mundo/modo directo, más casos dirigidos. Se conserva el HTML auditado v1.5, SHA-256 `6f5103dcb2e8d87d55d2bcc244a559db21ff3dd691aeaa5ae9c40d60885df9e2`. Comparación puntual con v1.6. Scripts `scripts/b9_contextos.js`, resultados `resultados_b9.json` y `resultados_b9_v16.json`. No pruebas de navegador, carga de imágenes o lector de pantalla.

## B9-01 · Las sesiones guardadas mantienen un mundo que ya no está seleccionado — **Alta** [COD] [AUT-lógica]
- Formaliza la anticipación de B8, no una segunda causa. v1.5: crear `uparea` con Anime (5), cambiar a Deportes (7), regresar a sesión sin empezar → sigue 5. v1.6 → cambia a 7. Las preguntas nuevas de la muestra respetan la selección.
- Aceptación: portar selectivamente la corrección v1.6; en todos los modos, preguntas sin empezar se adaptan, comenzadas se conservan con aviso, datos de exploraciones enlazadas intactos, idioma no regenera. Verificar en navegador y con partidas históricas.

## B9-02 · La firma matemática contiene números de la ambientación y concede novedad falsa — **Alta** [COD] [AUT-lógica]
- `coreSig()` incorpora números extraídos de `q.ask[0]`. Se eliminan algunas referencias concretas (3D, Distrito 8, etc.), no todas. Con aleatoriedad controlada, `make('routes',3)` y `make('routes',11)` generan idéntica cuadrícula (3 pasos derecha, 2 arriba), respuesta 10, visual `{kind:'routes',a:3,b:2}`. La segunda incluye «Distrito 12» y firma con [12,3,2] en vez de [3,2].
- Dos ítems correctos simulados mediante `evidence(...,'auto')` dejan `record('routes').auto.length=2`; segundo `seenBefore=false`. También ocurre en v1.6. Distinto de B8-02: no solo cuándo se comprueba la novedad, sino cómo se define.
- Aceptación: clave matemática desde datos estructurados, independiente de ambientación/idioma, preservando variantes genuinas. Migración conservadora de firmas antiguas; no revocar logros ni borrar borradores. Ver prueba I1.

## B9-03 · El parser concatena grupos de dígitos separados por espacios — **Alta** [COD] [AUT-lógica]
- `parseNum()` elimina todo espacio interno. `1 3/5` se convierte en `13/5` (no 8/5), `1 2` en `12`; `1 / 2` sí se interpreta correctamente. Con una pregunta sintética de respuesta 13/5, `assess` acepta `1 3/5`; esto demuestra el mecanismo, no que se haya encontrado esa pregunta exacta en el banco real. Amplía B4-05 y B3-24.
- Aceptación: no concatenar números; aceptar espacios sintácticamente legítimos alrededor de `/` y signo, rechazar notación ambigua con mensaje de formato que no gaste intento. Si se admite mixto posteriormente, implementar su gramática de forma explícita.

## B9-04 · La descripción alternativa de una recta omite el marcador — **Alta** [COD] [AUT-lógica]
- `visual()` produce un SVG `role=img` con `aria-label` genérico «Recta de −2 a 2, subdivisiones de d». Dos marcadores en posiciones distintas dentro del mismo rango generan SVG diferentes con idéntica descripción. En «Leer la recta», el enunciado es «¿Qué número indica P?»; la descripción no permite deducir P. No se ha usado lector de pantalla real; el defecto es del marcado, no una afirmación sobre un producto asistivo particular.
- Aceptación: alternativa de igual reto (graduación y ubicación, por ejemplo número de marcas desde una referencia), no solución desnuda. Reutilizar controles con nombre accesible, teclado/foco, comprobar también áreas, tablas y árboles en I2–I5.

## B9-05 · El respaldo no incluye las preferencias de ilustraciones — **Baja** [COD] [AUT-lógica]
- Formaliza la nota positiva/limitación de B8. `artVisible` y `artRemote` se guardan en `levelup-ration-visual-v1`; `exportState` serializa solo `state`. En perfil simulado, desactivar ambos deja la clave aparte con `false` y ninguno de los dos campos en el estado exportable. En otro navegador se puede recuperar progreso pero no esos ajustes, con imágenes remotas activas por defecto en el HTML de referencia.
- Aceptación propuesta: incluir ajustes de visualización en respaldo versionado (sin mezclar imágenes binarias ni cambiar la política offline), importar de forma compatible y conservar selección. No se ejecutó importación real.

## B9-06 · Redacción y localización requieren revisión contextual — **Baja** [COD] [AUT-lógica]
- Ejemplos observados en generación: «En un plano didáctico de el Distrito 12 de Panem…»; `samebasediv` enseña «Aquí el resultado nunca es negativo / Here the result is never negative», donde conviene especificar que la diferencia de exponentes es no negativa en los ejercicios actuales. La navegación principal tiene `aria-label="Navigation"` fijo también en español. Son ejemplos concretos, no una revisión lingüística integral. B1-03/B2-05/B3-11/B4-18 ya recogen otros detalles; agrupar en una revisión, no duplicar tareas.
- Aceptación: composición gramatical por idioma (no anteponer artículos indiscriminadamente), precisión matemática y etiquetas localizadas; revisión ES/EN de casos representativos y cada plantilla modificada.

## Positivos y límites de B9
- [AUT-lógica] 67 familias × 13 configuraciones forzadas (12 mundos y directo) = 871 generaciones. 34 familias produjeron alguna variante temática; 493/871 fueron directas (incluidas las 67 de modo directo). 0 mundos incompatibles en preguntas nuevas, 0 `ask`/`solution`/`hint` vacíos o sin pareja ES/EN, 0 opciones duplicadas o sin correspondencia única con la clave correcta en el idioma, 0 referencias `ART` de otro mundo. Cambiar `state.lang` y renderizar preserva el ítem activo con borrador 7/, intento y pista en la prueba dirigida. Esto no demuestra corrección matemática de todos los casos ni ausencia de ambigüedad conceptual, calidad de traducción o veracidad de referencias externas.
- [COD] Catálogo de 48 imágenes con identificadores, alternativa de texto, `loading=lazy`, `referrerpolicy=no-referrer`, opciones de ocultar/cargar o preparar HTML offline. No comprobar identidad de archivos descargados ni permisos/fuentes web en esta fase. El fallo de carga puede dejar iconos repetidos (B1-09); conservar el aprendizaje sin imagen, mejorar degradación.
- [COD] `contextLabel` distingue simulación y dato de referencia; buena base. Las plantillas decorativas/escasas ya están documentadas en B2–B7. Evitar contexto forzado y revisar datos/unidades al crear variantes. No repetir muestreos de bancos de la versión antigua.
- [COD] Controles accesibles básicos: etiquetas, radio nativos, botones, stepper, alternativa numérica, texto grande y ausencia de cronómetro. No concluir que cumple accesibilidad completa. B1-02/B1-12 y B9-04 requieren regresión de navegador y, cuando sea posible, dispositivo físico/lector de pantalla.

## Matiz curricular previo a la implementación (B7-04 y B6-01)
- `AUDITORIA_Level_Up_2ESO.md` §4 fija raíces exactas como núcleo y excluye exponentes negativos, generatrices algebraicas y radicales avanzados. La adecuación MathBits A2-A3-A4, sección A.3, respalda potencias naturales y raíz como inversa de cuadrado. En MathBits, actividad 51 (p. 21–22 impresas; texto extraíble de esa sección), se menciona que la raíz de un racional no siempre es racional, pero los cálculos pedidos son raíces exactas racionales. No se confirma como requisito de la unidad calcular aproximaciones de raíces ni enseñar notación mixta/potencias de 10 como unidad nueva. Ampliar raíces exactas de enteros y fracciones y, si el profesor aprueba, estimación simple entre cuadrados consecutivos como refuerzo; no bloquear dominio por contenido no acordado. No introducir notación científica. Este matiz no retira la carencia de diversidad de B7-04.

# BLOQUE 10 — Síntesis
Auditoría diagnóstica cerrada con cobertura razonable, **no auditoría exhaustiva ni certificación de aplicación lista**. 107 IDs, 21 objetivos/6 espacios revisados con métodos desiguales. Principales causas: protección del estado, corrección/novedad/formatos, microlecciones insuficientes, feedback genérico, representaciones pasivas, patrones de respuesta/variedad, contextos, navegación y accesibilidad. Positivos: motor racional y aceptación de equivalentes en muchos casos, progresión y guardado de sesiones, explorador de equivalencia con referencia fija, estructuras visuales existentes, aceptación geométrica flexible, selección de mundos, arquitectura bilingüe, Pokemáticos opcional. Conservar y corregir, no reescribir sin motivo.

Plan de implementación y decisiones pendientes: `PLAN_IMPLEMENTACION.md`. Matriz de asignación por ID: `MATRIZ_PLAN.csv`. Primer paquete: I1 (guardado, corrección, identidad y preferencias), solo tras aprobación docente. Las pruebas extensas pendientes se realizan sobre la versión mejorada; no se presentan como ejecutadas. No se ha modificado HTML ni hecho commit/push desde ChatGPT.
