# F2a · Pruebas y reproducción

Sobre el HTML de `4137afd240bad87809e5d7edd369f759001ff51e` pasaron **335 comprobaciones lógicas** y **51 ejecuciones de navegador**. La aplicación tiene SHA-256 `61d0c0eb46f4367bec63665a22e144a4c68de9dbdfddb82c1cc1261ec86f25b8`. [Implementación](F2a_IMPLEMENTACION.md) · [Cobertura por hallazgo](F2a_COBERTURA.csv)

| Ejecución | Resultado | Qué comprueba |
| --- | ---: | --- |
| Node, lógica I1–I7c y F1a/F1b más F2a | 335/335, cero fallos u omisiones | Las 328 comprobaciones de regresión y siete nuevas. Incluye la matriz sintética de división y las condiciones de progreso y recompensa. |
| Chromium, aceptación F2a | 12/12 | Seis escenarios en iPad. Densidad, presentación y variantes también en ordenador y móvil. |
| Chromium, regresión F1a | 30/30 | Diez escenarios por dispositivo, incluidos caminos, continuidad, global de 18, errores, espaciado y dos partidas históricas. |
| Chromium, regresión F1b | 9/9 | Progreso, continuación con Nova y acceso a las nueve investigaciones en los tres dispositivos. |

La lógica se ejecutó por separado y antes del navegador. Se utilizó Node 24.22.3, Python 3.12.14, Playwright 1.62.0 y Chromium 156.0.8078.79. La vista prioritaria fue iPad táctil de 820 × 1180. Los contrastes fueron ordenador de 1280 × 800 y móvil táctil de 390 × 844. La comprobación de accesibilidad utilizó el nombre y la instantánea del árbol que expone Chromium. El alcance es emulación en Chromium y comprobación de la interfaz en español e inglés. WebKit, dispositivos físicos y sesiones con alumnado quedan fuera de estos resultados.

## División histórica

El guion lee de Git el HTML original de F2 y exige su SHA-256 antes de servirlo. El navegador genera las preguntas y guarda las partidas mediante la interfaz de la versión auditada. Después abre F2a en el mismo origen. [Guion de navegador](../scripts/f2a_navegador.py)

| Origen | Recorrido y resultado observado |
| --- | --- |
| Práctica genuina F2 | Se guardaron cinco momentos del mismo ejercicio. Vacío, selección ambigua, selección explícita de ambas fracciones, fallo comprobado con reintento y acierto terminado. Se importaron y recargaron en F2a. Las dos fracciones siguieron seleccionadas en ES/EN. La selección ambigua quedó vacía con aviso y se pudo retomar desde Nova. El reintento llegó al acierto con dos intentos. El elemento terminado coincidió íntegramente con el original. |
| Desafío genuino F2 | Apareció una inversión en la pregunta 2 de 2 de una ronda de repetición. Se mantuvieron el índice de sesión, la firma y los demás ejercicios. La ronda actualizada coincidió tras exportar, restablecer, importar y recargar. |
| Global genuino F2 | Apareció una inversión en la posición 14 de 18. Se conservaron la ronda completa, la posición guardada y los registros. Se verificó el mismo ciclo de exportación e importación. Las posiciones citadas corresponden a esta ejecución. |
| Matriz sintética | Dos variantes por tres tipos de sesión y seis estados dan 36 combinaciones. Se comprobó también el cierre por fallo, la migración repetida, la conservación de intentos, firmas, registros, resultados y la detección de una clave manipulada. |

La prueba matemática comprueba cada opción en los dos idiomas y contrasta la respuesta con las fracciones mostradas, incluido el caso 4/3 ÷ 17/3. El ejercicio mantiene la explicación de multiplicar por el inverso del divisor. Se comprobaron también los otros tres modos de diagnóstico. [Pruebas lógicas](../scripts/f2a_logica.js) · [Captura de reselección](../capturas/F2a/division.png)

## Equivalencias y recompensas

En el HTML de F2 se completó y exportó una investigación real. Al abrir e importar esa partida, F2a reconoció su finalización. En un segundo perfil limpio se completó solo Equivalencias, se inició otra investigación, se cambió de idioma y se recargó. Después de exportar, restablecer e importar, Mi progreso mostraba **1/21 trabajado y 0/21 conseguidos**. Se conservaron los créditos autónomos, la lista de repaso y la elegibilidad de logros y códigos. Un desafío posterior de tres preguntas permitió conseguir el objetivo. [Captura de Mi progreso](../capturas/F2a/objetivos-trabajados.png)

También se preparó un perfil con trabajo en los otros cinco espacios. Completar la investigación permitió ver trabajo en los seis y mantuvo la elegibilidad anterior de «Paso a paso». La prueba distingue la finalización que aún consta en un guardado antiguo de la que ese guardado ya no permite reconstruir.

## Presentación y regresión

Los escenarios `density`, `presentation` y `variants` comprobaron la proximidad de la casilla de densidad al botón y su persistencia, las doce combinaciones de espacio e idioma en el árbol accesible, las tarjetas, los títulos de potencias, las pistas con suma y resta de positivos, negativos y cero, el mensaje Pokemáticos y la plantilla del sensor. Las variantes concretas de signos y sensor se seleccionaron con datos controlados. La interacción posterior se realizó con la interfaz. [Densidad](../capturas/F2a/densidad.png) · [Tarjetas](../capturas/F2a/objetivos.png)

Se actualizaron dos expectativas en el guion lógico de F1b. La primera sigue los 21 objetivos en las mismas tres vistas y compara la tarjeta con la cifra breve aprobada y las otras vistas con el resumen detallado. La segunda compara el texto histórico de las funciones de dominio, migración, evidencia y recompensa, exceptuando únicamente la validación del nuevo booleano y la llamada posterior a la compatibilidad F2a. Las pruebas nuevas ejercitan ambas incorporaciones. Los guiones históricos de navegador se ejecutaron sin cambios. [Adaptación en F1b](../scripts/f1b_logica.js)

Los 1082 bytes comprendidos entre el inicio de `function pkmCrc8` y el inicio de `const mascot` coinciden con F2. El SHA-256 de ese bloque es `b51714ed6188171cbf09517cb49b5e5a7fcd76c07dca6fe55198b58300ef7495`. El tamaño del catálogo comprobado es de 21 objetivos, seis espacios, 67 familias y nueve investigaciones.

## Reproducción desde Codespaces

Desde la raíz del clon, obtener el historial y las dos ramas de auditoría que leen los guiones históricos. El segundo comando recupera el historial completo cuando el clon es superficial.

```bash
git fetch origin
if [ "$(git rev-parse --is-shallow-repository)" = true ]; then git fetch --unshallow origin; fi
git fetch origin refs/heads/auditoria/f1-transversal refs/heads/auditoria/f2-simplicidad refs/heads/chatgpt/f2a-ajustes-finales:refs/remotes/origin/chatgpt/f2a-ajustes-finales
git switch --detach origin/chatgpt/f2a-ajustes-finales
sha256sum racionalesMYP3.html
```

Para preparar el entorno de pruebas en un Codespace nuevo con Node 24 y Python 3.12 disponibles, ejecutar lo siguiente. El HTML se abre por sí solo. Estas herramientas corresponden a los guiones de prueba.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install playwright==1.62.0
python -m playwright install --with-deps chromium
```

Ejecutar cada línea por separado. El guion F2a guarda las capturas en `auditoria/capturas/F2a/`. Los guiones F1 pueden regenerar sus propias capturas en el clon.

```bash
node --test --test-concurrency=1 auditoria/scripts/i*_logica.js auditoria/scripts/f1a_logica.js auditoria/scripts/f1b_logica.js auditoria/scripts/f2a_logica.js
python auditoria/scripts/f2a_navegador.py
python auditoria/scripts/f1b_navegador.py --regresion-f1a
python auditoria/scripts/f1b_navegador.py
```

Para reproducir solo la práctica histórica en iPad, ejecutar `python auditoria/scripts/f2a_navegador.py --vista ipad --caso historical_practice`. Para comparar los bytes del generador de forma independiente, ejecutar desde la raíz del clon lo siguiente.

```bash
python - <<'PY'
from hashlib import sha256
from pathlib import Path
from subprocess import check_output

def bloque(html):
    inicio = html.index(b'function pkmCrc8')
    return html[inicio:html.index(b'const mascot', inicio)]

anterior = check_output(['git', 'show', '95671d1d8ea8cdaae2619712e6553e219cb896c9:racionalesMYP3.html'])
actual = Path('racionalesMYP3.html').read_bytes()
assert bloque(actual) == bloque(anterior)
print(len(bloque(actual)), sha256(bloque(actual)).hexdigest())
PY
```

F1c todavía no formaba parte de la base de F2a. La regresión de su combinación debe ejecutarse sobre el HTML que resulte de integrar ambas ramas.
