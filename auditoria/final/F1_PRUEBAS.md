# F1 — Pruebas y evidencia reproducible

**Revisión probada.** `6d7f459958c2aee7f9f968bd27e1e44efa5ad07c`. SHA-256 `c12422c9b4936a907b37d5fd157e8d7f158727b13e511269d4330f33978c2094` antes y después.

| Nivel | Qué se verificó |
| --- | --- |
| Estática (E) | Revisión de documentos, accesos, guardado, comparación binaria de PKM, identidad semántica y diferencias de ramas. |
| Lógica (L) | Node 24.22.3 con las 307 pruebas del repositorio. Usa DOM y almacenamiento simulados. Incluye oráculos aritméticos, estructura, umbrales, novedad e historial. |
| Navegador (N) | Chromium 156.0.8078.79, Playwright 1.62.0, Python 3.12.14. El navegador ejecuta los bytes del HTML servido por intercepción local. Los clics, el teclado, los diálogos de importación, las descargas, la recarga y el almacenamiento pertenecen al motor real. |
| Pendiente | Safari/WebKit, dispositivos físicos, lector de pantalla, cuotas reales de distintos navegadores, apertura `file://` end-to-end, validación lingüística completa y observación con alumnado. |

### Ejecución

Desde la raíz del repositorio, con Chromium instalado. `CHROMIUM` permite seleccionar el ejecutable. Los recorridos nuevos pueden filtrarse con `--vista ipad|pc|movil` y `--caso`. [Guion transversal](f1_navegador.py)

```bash
node --test auditoria/scripts/i*_logica.js
python auditoria/final/f1_navegador.py
python auditoria/scripts/i7c_navegador.py
sha256sum racionalesMYP3.html
```

I7c y los recorridos I2 que generan capturas se ejecutaron con copias idénticas del HTML y de cada guion en un directorio temporal para mantener limpio el árbol auditado. Las capturas temporales no forman parte del commit. F1 registra aserciones de DOM y valores reproducibles para los hallazgos.

### Resultados

| Conjunto | Resultado |
| --- | --- |
| Suite lógica I1–I7c | 307/307, 0 fallos, 0 omitidas. |
| F1 nuevo · iPad emulado 820 × 1180 | 17/17 recorridos completados. |
| F1 nuevo · PC 1280 × 800 | 17/17 recorridos completados. |
| F1 nuevo · móvil 390 × 844 | 17/17 recorridos completados. |
| I7c anterior | 3/3, iPad emulado, PC y móvil. Patrones, raíces, investigación, cinco destrezas y respaldo. |
| I2a e I2b anteriores | 6/6 recorridos, ambos guiones en los tres tamaños. Modos, navegación e historial, microlección, apoyo, refuerzo y dominio. |
| I1 anterior | Se detuvo en el primer recorrido de iPad buscando `equivlab` visible. Se reutilizaron por separado almacenamiento ilegible y las dos migraciones, y se recrearon en F1 continuidad, cuota y repaso con controles vigentes. |
| I2c anterior | Se detuvo en el primer recorrido de iPad al imponer `q.visual` del modelo histórico a una recta I5a. La alternativa actual, el foco y MathML se comprobaron en F1. |

«Completado» en los recorridos F1-01 a F1-04 significa que el guion reprodujo el defecto. El iPad usa perfil táctil de Playwright y viewport de 820 × 1180. El móvil activa viewport, tacto y modo móvil. Se usó Chromium en los tres casos.

### Recorridos de navegador

Cada fila de esta tabla se ejecutó en los tres tamaños. Las semillas fijan la variación de ejemplos. Se emplearon perfiles ficticios aislados. Algunas preguntas se fijaron con las funciones de la aplicación para reproducir una colisión o cubrir una variante. La prueba interactúa con la UI para contestar y comprobar los resultados.

| Caso | Perfil | Evidencia observable |
| --- | --- | --- |
| `continuidad` | 1, 3 y 4 | Escoge un mundo y después varios, cambia a mixto y directo, alterna ES/EN, deja Practica, Desafío y Explora I7c abiertos y una raíz en Aprende con Nova con pista. Conserva claves, borradores y ayudas al reabrir. Continúa por Nova, descarga respaldo, rechaza archivo roto y `explored:null`, cancela importación, importa, recarga y comprueba desde otra pestaña de la misma sesión. Conserva preferencias de ilustración. Con favoritos abiertos se mide el borde inferior de Continuar en 1085 px en iPad, 1041 px en PC y 1222 px en móvil. |
| `pestanas-y-cuota` | 4 | Dos pestañas simultáneas. La obsoleta advierte antes de sobrescribir y permite descargar su estado. Tras recargar recupera el borrador vigente. Una excepción de cuota inyectada en `Storage.setItem` deja la última copia legible y el estado de sesión exportable. |
| `novedad-y-repaso` | 1 y 5 | Practica `0,6` y contesta `3/5` a la misma raíz en desafío reservado. La repetición se indica y el registro autónomo sigue vacío. El error, el refuerzo con pista y el posterior acierto inédito sin pista prueban recuperación y crédito. |
| `cierres-i7c` | 2 | Acceso directo al Desafío, rondas 3 + 2 sin ayudas, estado 5/5, retorno al espacio 6. |
| `pkm` | 7, ficticio | Configuración inicial vacía. Con un valor local de prueba y once IDs distintos, se obtiene un código estable al pedir dos veces la misma recompensa y al recargar. Se comprueba unicidad entre los once valores de prueba y una sola salida DOM. La elegibilidad global es un dato de prueba. |
| `global` | 7 | Fixture generado y validado con los 21 objetivos conseguidos. Se comprueban los seis cierres y la transición I7a → I7b. Desde la recomendación de Nova se inicia un global real. Se comprueba novedad revisando el primer ítem antes de resolverlo, tres preguntas por cada espacio, presencia de I7a/I7b/I7c y una variante de I7c apta para crédito. Se resuelven los 18 ítems mediante controles de navegador, con 15 autónomos, uno asistido y dos errores, distribución `[2,2,2,3,3,3]`, logro conservado tras recargar. |
| `accesibilidad` | 1 y 2 | Salto directo por teclado, foco en el encabezado y en el feedback, operación de radio nativo y, en perfiles táctiles, toque directo equivalente en el SVG. Referencias y marcador de recta leíbles en la etiqueta. MathML con `msqrt` visible y `1/` inválido sin consumir intento. Contraste de 12,70:1 en la pregunta, 9,24:1 en Ajustes y 7,00:1 en Comprobar, calculado a partir del CSS. Medición puntual de capas planas. |
| `sin-red-y-arbol` | 1 y 3 | Árbol actual con aviso, acceso horizontal en el contenedor cuando lo requiere y sin recorte vertical interno. Campo sin placeholder fijo. Una pregunta temática generada alcanza la vista aunque se bloqueen sus imágenes y se muestran sustitutos. Se exporta el HTML offline y se arranca desde esos bytes bajo un origen local de prueba sin peticiones HTTPS. |
| `repaso-espaciado` | 4 y 7 | Tras dominar I7c, el repaso no se ofrece aún. Se envejecen las fechas un día mediante fixture. Se inicia el repaso, se conserva su borrador al recargar y se completa respetando el dominio y los registros. |
| `recurso-equivalencias` | 1 y 4 | En suma de fracciones con borrador y pista, se abre Recursos de fracciones, se opera en el explorador y se comprueba la restauración exacta al regresar. |
| `agotamiento` | 5 | Practicar nueve rutas consecutivas consume las nueve identidades. El desafío y su siguiente ronda señalan la repetición y Caminos sigue sin crédito. El guion calcula el resultado con `math.comb` a partir de las dos dimensiones. Reproduce F1-01. |
| `novedad-entre-objetivos` | 2 | `(2/3)^4` y el cuarto término con primer término y factor `2/3`, resueltos con `16/81`. Ambas tareas conceden crédito, pese a que la segunda repite el cálculo exacto. Reproduce F1-02. |
| `progreso-visible` | 2 | Tres respuestas acreditadas en I5e → objetivo 3/6 destrezas → tarjeta del espacio 3/3 tipos. Reproduce F1-03. |
| `investigacion-pendiente` | 4 | Predicción y borrador en Reconstruyo la unidad sobreviven a Inicio y recarga. Nova recomienda el primer objetivo. El mapa permite recuperar el borrador. Reproduce F1-04. |
| `ilegible-y-lectura` | 6 | Ejecuta el recorrido reutilizado I1. El archivo ilegible se descarga byte por byte, el último valor válido sobrevive a cuota simulada y el bloqueo de lectura muestra aviso. |
| `migracion-1.5` | 6 | Genera el estado con el HTML v1.5 de `9fea961`. Conserva borrador, pista y logro mediante arranque, respaldo original e importación explícita. |
| `migracion-1.6` | 6 | Repite el recorrido con el HTML histórico v1.6. |

La prueba global obtiene las respuestas de la estructura de cada pregunta, salvo las reproducciones concretas con cálculo independiente. Su propósito es verificar el flujo de aplicación y los umbrales. Los oráculos matemáticos del repositorio comprueban los generadores de manera independiente. En la matriz, «I2a», «I2b» e «I7c» con prefijo N corresponden a guiones de navegador que se volvieron a ejecutar. Los paquetes citados con prefijo L corresponden a su guion `i*_logica.js`, con el caso o grupo de casos indicado en la fila. [Trazabilidad](F1_TRAZABILIDAD.csv)

### Límites pendientes

- Repetición completa de las suites de navegador de I3 a I7b. I1 e I2c requieren adaptar los supuestos descritos en F1-05. Las comprobaciones posteriores al primer fallo de cada suite se consideran sin ejecución en esa corrida, salvo las repetidas en F1.
- Safari/WebKit, iPad físico, teclado y gestos nativos de iOS, móvil físico, tecnologías de asistencia reales y revisión exhaustiva de contraste, zoom y tamaños de interacción.
- Apertura directa `file://`. El navegador gestionado respondió `ERR_BLOCKED_BY_ADMINISTRATOR`. Se verificó el HTML autocontenido sin peticiones externas mediante la copia offline y el origen local interceptado.
- Revisión humana completa de los 67 tipos en los doce mundos, ES/EN, permisos/atribuciones y exactitud de los datos de referencia. Los resultados aportan generación estructural y muestra de UI.
- Cuotas reales, carreras de escritura verdaderamente simultáneas y perfiles escolares reales. La interacción entre pestañas se probó con escrituras secuenciadas. La simulación de fallos no requiere datos reales.
- Ritmo y comprensión con alumnado, incluidas las cuatro perspectivas del criterio docente de contención. La cobertura funcional de perfiles usa recorridos sintéticos.

### Identidad del generador PKM

Comparación sobre bytes desde `function pkmCrc8` hasta `const mascot`, límite que incluye las tres funciones originales `pkmCrc8`, `pkmCrc32` y `generateRewardCode`. Coinciden **1.082 bytes**, SHA-256 `b51714ed6188171cbf09517cb49b5e5a7fcd76c07dca6fe55198b58300ef7495`. El código comprobado procedió de un perfil ficticio de prueba. [Guion F1](f1_navegador.py) · [Prueba lógica I1](../scripts/i1_logica.js)
