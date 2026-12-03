# F1c · Resultados y reproducción en Codespaces

**Resultado en la base integrada.** Pasaron 328 pruebas lógicas y las 26 suites de navegador de I1 a F1b en sus perfiles originales de Chromium. I1 pasó 12 casos en iPad emulado y escritorio. I2c e I3d pasaron en iPad, móvil y PC. Las suites F1a y F1b aportan respectivamente 30 y 9 recorridos dentro de esas 26 suites. La suite F1 histórica ejecutó adicionalmente 39 casos vigentes sobre el HTML integrado y 12 reproducciones de los cuatro hallazgos sobre el HTML de referencia. Los 12 resultados históricos confirman los síntomas antiguos. [Matriz con resultados por suite y perfil](F1c_COBERTURA.csv) · [Salida de las comprobaciones](F1c_EVIDENCIA.txt)

**Entorno medido.** Node 24.22.3, Python 3.12.14, Playwright 1.62.0 y Chromium 156.0.8078.79 en Linux. La ejecución lógica se completó antes de las suites de navegador. SHA-256 de `racionalesMYP3.html`: `3d74db42e9f9a0d1edf5198f3820492c5a929a125bfbbd3f5016e395d5d47580`.

| Clasificación | Resultado observado |
|---|---|
| Prueba superada | En Chromium táctil 820 × 1180, el HTML servido por HTTP local funcionó con todas las solicitudes externas bloqueadas. Se observó el texto alternativo de una ilustración solicitada por HTTPS, se resolvió el ejercicio, se comprobó una raíz MathML, se registró un acierto autónomo y se recuperó un borrador de investigación tras cambiar preferencias, recargar, exportar, restablecer e importar. |
| Supuesto obsoleto | I1, I2c e I3d requirieron los ajustes detallados en el informe de implementación. Las expectativas vigentes y las comprobaciones históricas pasaron. |
| Limitación del entorno · archivo local | Chromium devolvió `ERR_BLOCKED_BY_ADMINISTRATOR` al navegar a la URL file del documento. La aplicación no llegó a arrancar. Quedan pendientes el recorrido completo y la persistencia bajo ese origen. El almacenamiento de archivos locales puede variar por navegador, perfil y ruta. |
| Limitación del entorno · WebKit | La instalación de WebKit 26.5, compilación 2336 para Debian 13, recibió HTTP 403 «Domain forbidden» en el CDN y sus réplicas. El intento de lanzamiento confirmó la ausencia del binario. Todos los casos WebKit quedan pendientes. |
| Cobertura insuficiente | La emulación táctil de Chromium no verifica Safari, VoiceOver, el teclado de pantalla ni la gestión de archivos del iPad. |
| Fallo real de la aplicación | Ninguno reproducido en los recorridos ejecutados. |

## Ejecución independiente

Usar un Codespace Linux con Node 24 y Python 3.12, un clon con historial y acceso a los binarios de Playwright. Las suites históricas pueden escribir capturas en el árbol de trabajo. Usar un clon de pruebas. Los siguientes comandos se ejecutan desde la raíz de la rama.

```bash
git fetch origin auditoria/f1-transversal
git cat-file -e e4ef42eeb651a1d77445ff1730d9b06396de7d95^{commit}
git cat-file -e 9fea961d7888d5847e0cbf4569ccaf73e4516e56^{commit}
python -m venv .venv
source .venv/bin/activate
python -m pip install playwright==1.62.0
python -m playwright install --with-deps chromium webkit
sha256sum racionalesMYP3.html
bash auditoria/scripts/f1c_regresion.sh todo
```

En un clon superficial, obtener primero el historial con `git fetch --unshallow origin`. El ejecutor admite las fases `logica`, `chromium` y `webkit`. Cada fase continúa tras un error, guarda un log por invocación y termina con código distinto de cero si falla una batería. La fase completa las ejecuta en serie. La ruta de logs aparece al comenzar; se puede fijar con `F1C_LOGS`. La variable `CHROMIUM` permite elegir el ejecutable. Si se bloquea la instalación de WebKit, instalar Chromium por separado y ejecutar las dos primeras fases. [Ejecutor](../scripts/f1c_regresion.sh)

El arnés F1 recupera por commit el guion histórico y el HTML de referencia. Los casos con expectativas antiguas de F1-01 a F1-04 se reproducen por separado. Sus correcciones integradas se comprueban en F1a y F1b. [Selección histórica](../scripts/f1c_historica.py)

Para repetir exclusivamente la apertura directa, usar `python auditoria/scripts/f1c_compatibilidad.py chromium --origen file`. Sustituir `file` por `http` para el servidor local con bloqueo externo. La fase WebKit prueba esos dos orígenes y, por separado, navegación, Nova y las nueve investigaciones, errores, controles alternativos, foco, MathML, caminos, rectas y desafío global. Un WebKit de Playwright ejecutable aportaría evidencia del motor bajo emulación. [Guion de compatibilidad](../scripts/f1c_compatibilidad.py)

## Comprobaciones del profesor en iPad físico

1. Anotar versión de iPadOS, Safari y vía de apertura. Abrir la copia desde Archivos y la versión HTTP en Safari. Identificar si Archivos ofrece solo una vista previa. Comprobar qué origen conserva el borrador después de cerrar y volver a abrir.
2. En vertical y horizontal, ampliar el texto. Leer una fracción y recorrer un árbol, una cuadrícula y una recta con VoiceOver. Comprobar que los controles se alcanzan por tacto y teclado y que el foco vuelve al lugar esperado.
3. Resolver con el teclado de pantalla, pedir ayuda, corregir un error y obtener crédito por un desafío nuevo. Repetir con las imágenes remotas desactivadas o sin conexión sobre la copia local.
4. Dejar una predicción y un borrador, cambiar de idioma y tema, volver desde Nova y comprobar los datos. Exportar una partida de prueba a Archivos e importarla en un perfil de prueba. Registrar resultado, origen y cualquier diferencia entre ambas aperturas.
