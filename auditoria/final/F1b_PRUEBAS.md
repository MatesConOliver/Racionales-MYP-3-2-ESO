# F1b · Pruebas

HTML probado en Chromium 156.0.8078.79. SHA-256 `3d74db42e9f9a0d1edf5198f3820492c5a929a125bfbbd3f5016e395d5d47580`.

## Reproducción en la base

Se ejecutaron los casos originales `visible_progress` y `pending_lab` de F1 sobre el HTML fusionado en `2d83bd5`, en iPad emulado. Tres respuestas autónomas de familias distintas mostraron 3/3 tipos en el espacio y 3/6 destrezas dentro del objetivo. En Reconstruir la unidad, la predicción comprobada y el borrador «2» sobrevivieron a la recarga, pero Inicio recomendó otro objetivo. [Hallazgos originales F1-03 y F1-04](https://github.com/MatesConOliver/Racionales-MYP-3-2-ESO/blob/e4ef42eeb651a1d77445ff1730d9b06396de7d95/auditoria/final/F1_AUDITORIA_TRANSVERSAL.md)

## Resultados

| Conjunto | Comprobación |
| --- | --- |
| 323 pruebas lógicas anteriores | Regresión de I1 a F1a, incluidas acreditación, migración, recompensas e identidad byte a byte de los 1082 bytes del generador Pokemáticos. |
| 5 pruebas lógicas de F1b | Estados inicial, parcial y completo de los 21 objetivos en tres vistas, diez vías de reconocimiento histórico, mínimo alcanzado con requisitos pendientes, nueve investigaciones, coexistencia y prioridad, y comparación de las funciones de dominio, migración, evidencia y logros con F1a. |
| 30 recorridos F1a | Diez por perfil, incluidos continuidad, importaciones históricas, desafío global, repaso espaciado y novedad. En continuidad se actualizó la expectativa de prioridad aprobada para F1b. Inicio ofrece el desafío iniciado y la investigación se retoma desde su objetivo. Se conservan las comprobaciones originales de datos y respaldo. |
| 9 recorridos F1b | Tres por perfil. Se comprueba el 3/6 con respuestas desde la interfaz, el borrador al recargar y restaurar el respaldo tras cambiar idioma y temática, y la continuación desde Nova de cada una de las nueve investigaciones. Este último recorrido compara íntegramente los datos anteriores y posteriores y valida cada partida. |

La primera ejecución concurrente con ambos guiones de Chromium alcanzó el límite de 15 segundos en la enumeración de 67 familias de I1. La suite lógica de entrega se ejecutó por separado con ese mismo límite.

## Reproducción

Desde la raíz del clon, con Node, Python, Playwright, Chromium y el historial de F1 disponible, ejecutar:

```bash
node --test --test-concurrency=1 auditoria/scripts/i*_logica.js auditoria/scripts/f1a_logica.js auditoria/scripts/f1b_logica.js
python auditoria/scripts/f1b_navegador.py --regresion-f1a
python auditoria/scripts/f1b_navegador.py
sha256sum racionalesMYP3.html
```

El guion reutiliza el arnés de F1a y las funciones de navegador del commit histórico de F1. En un clon de una sola rama, obtener también `auditoria/f1-transversal`. Las dos capturas se regeneran en el perfil iPad. [Pruebas lógicas](../scripts/f1b_logica.js) · [Recorridos de navegador](../scripts/f1b_navegador.py)

Las vistas corresponden a Chromium con iPad emulado (820 × 1180), PC (1280 × 800) y móvil emulado (390 × 844). Las pruebas focalizadas usan estados sintéticos para cubrir la simultaneidad, el progreso histórico y las primeras fases de las nueve rutas. La exportación e importación focalizada se comprueba de extremo a extremo en Reconstruir la unidad. Las pruebas no miden comprensión con alumnado, comportamiento en dispositivos físicos ni compatibilidad de Safari/WebKit.
