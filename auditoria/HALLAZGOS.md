# HALLAZGOS — Auditoría de «Level Up: Números racionales» (racionalesMYP3.html)

**Estado:** Bloque 1 completado · Bloques 2+ pendientes.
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
