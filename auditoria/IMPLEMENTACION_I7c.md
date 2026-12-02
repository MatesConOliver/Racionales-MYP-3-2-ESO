# I7c — Descubro patrones y raíces

## Alcance
Último objetivo curricular (índice interno 20). Tres familias originales, cinco destrezas. Propuestas a–g aprobadas sin revisión.

- Patrones: predicción, cálculo y término pendiente; bases positivas menores y mayores que uno; casos 0, 1 y −1 en aprendizaje.
- Investigación existente explore:20: ocho preguntas conectadas en cinco fases (reducción, crecimiento, casos especiales, regla, transferencia). Mantiene el identificador y acepta sesiones antiguas de tres preguntas.
- Raíces exactas: enteras, racionales, decimales, fracciones no reducidas, radicando inverso, cero y uno. Modelo geométrico manipulable por botones en la microlección, con ejemplos distintos de la pregunta y borrador conservado.
- Raíz principal y contraste con dos números cuyo cuadrado coincide, signo exterior y cuadrado de negativo.
- Estimación de raíces no exactas entre cuadrados consecutivos: sesión opcional separada, sin destreza obligatoria, crédito autónomo ni errores pendientes.
- Temas simulados significativos, traducción ES/EN, formatos equivalentes y unidades aceptadas.
- Desafío: 3 + 2 destrezas si se acierta sin ayuda; nuevas rondas seleccionan pendientes. Los casos triviales, cálculo inverso y raíz directa sin contraste son formativos, no suficientes para acreditar las destrezas correspondientes. Ejemplos y términos revelados en tablas se reservan como vistos. Se mantiene el dominio histórico y solo se deducen destrezas parciales verificables.
- Sin cambios en el generador PKM (comparación literal con main de sus funciones, 1082 caracteres idénticos). No se añaden recompensas.

## Comprobaciones
Entorno JS/DOM simulado: 13/13 casos I7c (incluye 300 preguntas generadas, oráculo BigInt, traducciones, modelo, sesiones, crédito, identidad, historial, estimación y entradas alteradas). Regresión I6a–I7b: 59/59. Total simulado: 72/72. I1 requiere herramientas Node/Git no disponibles en ese entorno; no se contabiliza. No se ha ejecutado Playwright real.

## Validación externa pendiente
```bash
git fetch origin
git switch --track origin/chatgpt/i7c-patrones-raices
node --test auditoria/scripts/i*_logica.js
.venv/bin/python auditoria/scripts/i7c_navegador.py
```
Esperado: 301 pruebas lógicas (288 anteriores + 13 nuevas), PASS iPad, PC y móvil. El script captura 21 estados de iPad, comprueba los otros formatos, respaldo/importación, borrador e idioma. No fusionar hasta comprobar resultados y capturas. Revisión transversal posterior fuera de este bloque.

## Revisión visual R1–R9 (aprobadas las nueve)
- Radicales MathML, incluidos radicandos fraccionarios, signo exterior, cuadrado negativo y cociente de raíces. No se modifican las cadenas de las preguntas almacenadas ni sus firmas.
- Procedimiento exacto de simplificación y raíz de numerador/denominador; decimales como fracciones de denominador potencia de diez, comprobación al cuadrado.
- Cuadrado unidad para lados menores que 1, rejilla de referencia y área sombreada. Modelo con escala común de lado 10 y detalle ampliado separado cuando el lado es fraccionario menor que 1. La ayuda previa mantiene el lado oculto.
- Pistas progresivas: intervalo estricto de cuadrados para enteros mayores que 1, estrategia de fracción/decimal. Radicando inverso con título y resultado adecuados. Unidades métricas y conteo de bloques en una capa.
- Indicador de cinco fases en la investigación de ocho preguntas, recordatorios sin anticipar la respuesta, conclusión con bases realmente estudiadas y casos especiales. Sesiones antiguas de tres preguntas conservadas; conclusión textual sin tablas nuevas. Acción principal al desafío, repetición secundaria. No cambia el cálculo de dominio ni se agregan preguntas o recompensas.
- Simulación JS/DOM: 19/19 I7c (13 anteriores + 6 regresiones), 59/59 I6a–I7b, total 78/78. Generador PKM idéntico a main. Pendiente ejecución de Node y navegador real; esperado 307 pruebas lógicas y 3 PASS. Script captura 22 estados de iPad (21 anteriores y 02b_modelo_fraccion). No fusionar hasta revisión.
