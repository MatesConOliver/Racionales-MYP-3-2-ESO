# F1a — Pruebas de aceptación y regresión

**Revisión probada.** HTML `racionalesMYP3.html`, SHA-256 `a29b1b313b7ba9f2576aa037cad03d9ea10f9aebfb964c11ff19e1d1dcaf29f1`. Chromium 156.0.8078.79 con Playwright. Las pruebas lógicas usan Node.js y la aplicación extraída del propio HTML. [Guion lógico](../scripts/f1a_logica.js) · [Guion de navegador](../scripts/f1a_navegador.py)

## Antes de la corrección

Se ejecutaron los casos originales `agotamiento` y `novedad-entre-objetivos` sobre el HTML auditado de `main`, con perfil de iPad. Practicar los nueve pares de dimensiones dejó Caminos pendiente en dos rondas. En otra partida, responder 16/81 en cada objetivo dio una evidencia en I7a y otra en I7c. El guion F1 y sus tres informes permanecen disponibles en el commit histórico. [Evidencia F1](https://github.com/MatesConOliver/Racionales-MYP-3-2-ESO/tree/e4ef42eeb651a1d77445ff1730d9b06396de7d95/auditoria/final)

## Después de la corrección

| Conjunto | Resultado |
| --- | --- |
| Regresión I1–I7c | 307 pruebas lógicas anteriores superadas. Se conservaron las expectativas originales. |
| Aceptación F1a | 13 pruebas lógicas nuevas superadas. Incluyen comprobaciones con estado limpio, histórico, agotado y con preguntas pendientes. |
| Chromium iPad emulado, 820 × 1180 | 10 recorridos superados con perfil táctil de iPad de 7.ª generación. |
| Chromium PC, 1280 × 800 | Los mismos 10 recorridos superados. |
| Chromium móvil, 390 × 844 | Los mismos 10 recorridos superados con tacto y modo móvil. |
| Integridad PKM | Los 1082 bytes entre `function pkmCrc8` y `const mascot` coinciden con la base. SHA-256 `b51714ed6188171cbf09517cb49b5e5a7fcd76c07dca6fe55198b58300ef7495`. |

Los diez recorridos por perfil son `caminos`, `anotaciones`, `ida`, `vuelta`, `continuidad`, `global_18`, `errores`, `espaciado`, `historica_15` e `historica_16`. La prueba de Caminos reproduce primero el fallo con el HTML anterior, conserva su almacenamiento y recarga el HTML nuevo en el mismo origen. Las respuestas y los cambios de pantalla pasan por la interfaz. Para forzar pares de preguntas exactos se preparan datos de sesión controlados. El guion global prepara los objetivos previos y contesta las 18 preguntas mediante sus controles.

## Trazabilidad de las 14 condiciones de aceptación

| Nº | Aserción comprobada | Evidencia |
| --- | --- | --- |
| 1 | Un alumno con las nueve cuadrículas históricas practicadas puede dominar el objetivo. | `caminos` comprueba el historial al actualizar, el nuevo crédito de routes y el objetivo conseguido. |
| 2 | Consumir la práctica mantiene ejercicios inéditos. | Se cargan todos los casos ordinarios de las diez familias de conteo. La práctica siguiente es repaso y el desafío obtiene otra identidad. |
| 3 | Un fallo en desafío deja otra oportunidad dentro de la reserva. | Un fallo seguido de un acierto en las diez familias. En predicción se consumen dos intentos reservados antes de acreditar el tercero. También se comprueba el aviso al agotar realmente Caminos. |
| 4 | Rotar una cuadrícula conserva la identidad. | 8 × 3 y 3 × 8. El oráculo independiente cuenta palabras con el número requerido de pasos horizontales y verticales para las 19 dimensiones. El navegador usa `math.comb` para la respuesta. |
| 5 | La potencia equivalente acredita sólo la primera respuesta. | `ida` y `vuelta` comprueban 16/81 en la interfaz. La lógica prueba además 0,5, 2/4 y 3/6. |
| 6 | Una demanda distinta puede acreditar. | Tras una potencia de exponente cuatro, la predicción de comportamiento puede acreditar. La comparación de signos sigue disponible. Dos cálculos con resultado 1/16 y bases distintas conservan identidades diferentes. |
| 7 | La tabla y los ejemplos resueltos revelan operaciones. | Se comprueban el cuadrado y el cubo mostrados por una tabla, un ejemplo retirado, un producto de factores iguales y las potencias mostradas al verificar una propiedad. También se contrasta el borrador de una predicción con su solución terminada. |
| 8 | Una reserva abierta reevalúa la novedad al responder. | El ejercicio reservado se crea antes de la exposición equivalente. Se verifica el crédito final. El caso global incluye otra sesión de práctica intercalada. |
| 9 | El desafío global mantiene su distribución y umbrales. | 18 preguntas, tres en cada uno de seis espacios. Se prueba el límite de 15 aciertos autónomos y el mínimo de dos por espacio. |
| 10 | Persisten el error y su recuperación, y el repaso espaciado. | `errores` comprueba el fallo, la ayuda y el acierto autónomo posterior. `espaciado` adelanta la antigüedad un día, recarga el borrador y termina el repaso. |
| 11 | Se conserva el progreso histórico. | Migración 1.5 y 1.6, partida real del HTML auditado, créditos duplicados conservados en la regresión I1, exportación e importación con comparación del estado. |
| 12 | Tema e idioma conservan borradores y pendientes. | `anotaciones` compara las notas y las familias pendientes antes y después en 8 × 3. Mide la altura mínima de 44 px y el ancho del documento. `continuidad` cubre tres sesiones y microlección. |
| 13 | El generador Pokemáticos es idéntico byte por byte. | Comparación binaria con el commit auditado y con la referencia histórica del navegador. |
| 14 | Se revisan los demás bancos pequeños y las restricciones por destreza. | Agotamiento sintético de los diez bancos de conteo, predicción agotada, entrada de práctica y microlección de las 67 familias, validación de candidatos de recuperación. La matriz distingue enumeración y muestreo. |

## Reproducción

Ejecutar desde la raíz de la rama. El guion de navegador lee el script F1 con `git show`. En un clon de una sola rama, obtener también la rama histórica con `git fetch origin auditoria/f1-transversal`. Se necesitan Python, Playwright, Chromium y el historial de las revisiones indicadas. `CHROMIUM` permite elegir el ejecutable.

```bash
node --test --test-concurrency=1 auditoria/scripts/i*_logica.js auditoria/scripts/f1a_logica.js
node auditoria/scripts/f1a_logica.js --bancos
python auditoria/scripts/f1a_navegador.py
sha256sum racionalesMYP3.html
```

La opción `--bancos` emite los datos numéricos de la matriz en JSON. Las cifras de la muestra usan una semilla fija. El archivo CSV añade condiciones, equivalencias, riesgo y recuperación. Los recuentos se refieren a una partida inicialmente limpia.

## Pendiente de revisión

Se probó Chromium en los tres perfiles. Quedan Safari/WebKit, iPad físico y observación docente con alumnado para valorar si la dificultad de las cuadrículas ampliadas es comparable. Las familias muestreadas mantienen abierta la cardinalidad total. La publicación se entrega a revisión del profesor y ChatGPT. Las aserciones de DOM, almacenamiento y dimensiones sustentan los resultados sin necesidad de capturas.
