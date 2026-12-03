# Validación final de F1c y F2a

La aplicación integrada conserva el HTML aprobado. La comprobación de la entrega se ejecutó sobre `da56f62fc58c79ff46e1a4a332c1b6ee91edf715`, desde un árbol de pruebas separado para conservar las capturas de las dos fases. [Matriz de cobertura](VALIDACION_FINAL_COBERTURA.csv) · [Salidas de ejecución](VALIDACION_FINAL_EVIDENCIA.txt)

| Batería, en orden de ejecución | Resultado |
| --- | --- |
| Node, I1–I7c, F1a, F1b y F2a | 335/335 comprobaciones superadas, sin omisiones |
| Chromium, suites históricas de F1c | 26/26 suites y 120 recorridos superados. Incluyen 30 de F1a y 9 de F1b. |
| Chromium, F2a | 12/12 recorridos superados |
| Chromium, F1 transversal sobre el HTML definitivo | 39/39 recorridos adicionales superados |
| Chromium, cuatro hallazgos sobre la referencia histórica | 12/12 reproducciones superadas |
| Chromium, HTTP con bloqueo externo | Superada, incluido respaldo y recuperación |
| Chromium, apertura directa mediante `file://` | Limitación del entorno. `ERR_BLOCKED_BY_ADMINISTRATOR` antes de ejecutar el HTML. El recorrido local en este navegador queda pendiente. |
| WebKit 26.5, HTTP y archivo local con bloqueo externo | Superadas las dos aperturas, con ejercicio, crédito autónomo, borrador, recarga, exportación e importación |
| WebKit 26.5, selección de interfaz de F1c | 5/5 recorridos superados en el perfil iPad |
| WebKit 26.5, F2a | 12/12 recorridos superados. Incluyen partidas históricas, Equivalencias y las tres vistas. |

**Dictamen.** El desarrollo queda terminado para el alcance aprobado. Las pruebas ejecutables han pasado. El único bloqueo fue la apertura local en el Chromium administrado. No se reprodujeron defectos de aplicación ni fue necesario adaptar expectativas históricas durante la integración. La validación en iPad físico y la autorización para fusionar en `main` quedan pendientes.

## Base y alcance

Se incorporó `main` a `chatgpt/f2a-ajustes-finales`. El commit de integración es `548c895cf187ccc6d832a8ca704fed9952557776`. Sus padres son F2a aprobada (`6615f138bf32dfc467cca304f75926c03e5f92d8`) y el `main` con F1c (`473163abf83c3632211bc47ffc4494231cbe3869`, que contiene `3d9b100bc967a6a0d1225b2a0ce20c0b576c1417`). El único conflicto afectó al registro de decisiones. Se cotejaron los apartados de ambas fases con sus originales y los informes, matrices, capturas y guiones con los de cada padre. Se conservó la rama histórica F2.

Los bytes de `racionalesMYP3.html` son exactamente los de F2a aprobada. Su SHA-256 es `61d0c0eb46f4367bec63665a22e144a4c68de9dbdfddb82c1cc1261ec86f25b8`. La comparación directa del bloque de CRC y generación PKM contra el original y la auditoría F2 dio 1082 bytes idénticos y SHA-256 `b51714ed6188171cbf09517cb49b5e5a7fcd76c07dca6fe55198b58300ef7495`. [Decisiones](../DECISIONES_APROBADAS.md) · [Implementación F1c](F1c_IMPLEMENTACION.md) · [Implementación F2a](F2a_IMPLEMENTACION.md)

## Qué representan los resultados

- **Catálogo y dominio.** La lógica cuenta 21 objetivos, seis espacios, 67 familias y nueve investigaciones. La ronda global completa tiene 18 preguntas. Los casos de evidencia autónoma, novedad compartida, repaso espaciado, partidas históricas y recompensas mantienen las condiciones de F1a y F1b.
- **División histórica.** El guion abre el HTML original de F2, genera partidas mediante su interfaz y las recupera en el HTML definitivo. En práctica se contrastan cinco estados, incluido el reintento y el ejercicio terminado. Se comprueba también una pregunta pendiente dentro de un desafío y otra dentro de un global completo. La matriz lógica de 36 combinaciones utiliza datos sintéticos e incluye el cierre por fallo.
- **Equivalencias.** Una investigación terminada y exportada desde F2 se recupera en la nueva versión. Un perfil limpio que solo termina Equivalencias conserva un objetivo trabajado y cero conseguidos tras repetir, cambiar de idioma, recargar, exportar, restablecer e importar. El dominio se alcanza al resolver un desafío. El perfil límite que ya trabajó en otros cinco espacios se prepara con datos sintéticos para contrastar la elegibilidad de recompensas.
- **Idioma, tema y accesibilidad.** Los recorridos comparan el nombre accesible y el encabezado de los seis espacios en ambos idiomas. También comprueban persistencia de preferencias, controles numéricos, navegación por teclado, ayudas, tarjetas y presentación. Algunas pruebas seleccionan operandos o preparan un progreso concreto por código antes de operar la interfaz.
- **Referencia histórica.** Los doce casos separados utilizan el HTML de `6d7f459958c2aee7f9f968bd27e1e44efa5ad07c`. Su resultado esperado es reproducir en los tres perfiles los cuatro síntomas antiguos de F1. La comprobación de las correcciones se hace sobre el HTML actualizado.

## Transporte y motores

La red del entorno permitió descargar WebKit 26.5 (Playwright, compilación 2336) para Debian 13. Faltaban seis bibliotecas del sistema. Se descargaron los paquetes Debian, verificados mediante el índice firmado del repositorio oficial, se extrajeron en el espacio de trabajo y se comprobó que las seis bibliotecas cargaban. El lanzador de WebKit usa un directorio propio para sus bibliotecas. Se enlazaron allí las copias locales. Se omitió la comprobación de instalación global de Playwright tras verificar las bibliotecas y se confirmó el arranque y renderizado real antes de ejecutar las pruebas. Node 24.22.3, Python 3.12.14, Playwright 1.62.0 y Chromium 156.0.8078.79 completan el entorno de ejecución.

La prueba HTTP sirvió el único HTML desde un servidor local y bloqueó todas las solicitudes externas. En ambos motores se observó la alternativa de una ilustración solicitada por HTTPS, se resolvió un ejercicio, se registró un acierto autónomo y se recuperó la partida. En WebKit pasó además el mismo recorrido abriendo directamente el archivo en disco, incluida la recarga bajo el mismo origen y la comparación de la copia exportada tras importarla. En Chromium la política del navegador detuvo la navegación al archivo antes de que se cargara la aplicación. La fase Chromium devuelve código 1 por esa invocación. Su salida conserva el error.

Las dimensiones fueron 820 × 1180 para el perfil prioritario de iPad, 1280 × 800 para ordenador y 390 × 844 para móvil en los recorridos F2a. Las suites históricas mantuvieron sus perfiles originales. WebKit se ejecutó en Linux con Playwright. Safari en iPadOS, VoiceOver y la apertura desde Archivos requieren la comprobación física descrita al final.

## Reproducción desde Codespaces

Usar un clon de pruebas con Node 24, Python 3.12 y acceso a los binarios de Playwright. Las suites regeneran capturas en ese clon. Los comandos obtienen también los commits de auditoría que leen los guiones históricos.

```bash
if [ "$(git rev-parse --is-shallow-repository)" = true ]; then git fetch --unshallow origin; fi
git fetch origin refs/heads/auditoria/f1-transversal refs/heads/auditoria/f2-simplicidad refs/heads/chatgpt/f2a-ajustes-finales:refs/remotes/origin/chatgpt/f2a-ajustes-finales
git switch --detach origin/chatgpt/f2a-ajustes-finales
sha256sum racionalesMYP3.html
python -m venv .venv
source .venv/bin/activate
python -m pip install playwright==1.62.0
python -m playwright install --with-deps chromium webkit
export F1C_LOGS="$(mktemp -d)"
bash auditoria/scripts/f1c_regresion.sh todo
```

El ejecutor guarda una salida por batería, sigue tras un error y devuelve un código distinto de cero si falla una invocación. Admite también `logica`, `chromium` y `webkit`, en ese orden. `CHROMIUM` permite especificar un ejecutable. Para repetir un transporte o un recorrido concreto, ejecutar desde el mismo clon los comandos siguientes. [Ejecutor conjunto](../scripts/f1c_regresion.sh)

```bash
python auditoria/scripts/f1c_compatibilidad.py chromium --origen file
python auditoria/scripts/f1c_compatibilidad.py webkit --origen http
python auditoria/scripts/f1c_compatibilidad.py webkit --origen file
python auditoria/scripts/f2a_navegador.py --motor webkit --vista ipad --caso historical_practice
```

## Comprobación manual en iPad físico

1. Anotar iPadOS, Safari y vía de apertura. Abrir la versión HTTP en Safari y una copia local desde Archivos. Registrar si Archivos ofrece vista previa o permite ejecutar la aplicación y si recupera el borrador después de cerrar y volver a abrir.
2. En un perfil de prueba, dejar un ejercicio a medias. Cambiar idioma y tema, volver con Nova y exportar a Archivos. Restablecer ese perfil e importar la copia. Comprobar el borrador y un desafío ya acreditado.
3. Con VoiceOver y el teclado en pantalla, recorrer dos espacios, leer una fracción y operar una recta. En densidad, probar el botón antes y después de marcar la autorrevisión, tanto en vertical como en horizontal.
4. Terminar Equivalencias, iniciar otra y revisar el contador. Comprobar que sigue trabajado y que el desafío permite conseguirlo. En un ejercicio temático sin conexión, comprobar que el texto y la respuesta siguen disponibles.
