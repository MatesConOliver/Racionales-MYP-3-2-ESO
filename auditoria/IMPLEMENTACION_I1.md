# Implementación I1 · Integridad y corrección

1 de diciembre de 2026. El trabajo partió de `implementacion-level-up` con el árbol limpio, después de actualizar la referencia remota. Ambas apuntaban a `9fea961d7888d5847e0cbf4569ccaf73e4516e56`. En ese commit y en disco, `racionalesMYP3.html` tenía el blob `0c2de043005057641a3d65f61f681807342dcd0f` y el SHA-256 `6f5103dcb2e8d87d55d2bcc244a559db21ff3dd691aeaa5ae9c40d60885df9e2`. El HTML entregado tiene el SHA-256 `8977e22a0ef9f780cf856da78b1a909cc2bae3e46d2df4bbf36655c1aec7fdae`.

## Hallazgos resueltos y decisiones aplicadas

| IDs | Comportamiento verificado |
|---|---|
| B8-01, B8-05, B9-05 | El esquema 2 valida registros, preguntas, sesiones, navegación, explorador, ajustes y configuración local. La importación se prepara en memoria y pide confirmación. Un error de lectura o validación bloquea el guardado automático. Un fallo de escritura conserva la última partida guardada y ofrece exportar la sesión. El respaldo JSON incluye letra grande y preferencias visuales. |
| B8-02, B9-02 | Las 67 familias y las seis exploraciones generan claves desde los datos matemáticos. Se conservan el orden o la representación cuando forman parte de la tarea. Se evitan preguntas reservadas cuando hay alternativa y se consulta el historial al conceder evidencia. La ruta de 3 × 2 da 10 caminos tanto en Fortnite como en Panem y sólo aporta una evidencia. La de 3 × 3 da 20 y tiene otra clave. |
| B8-03, B8-04 | El global mantiene 18 preguntas, tres por espacio, al menos 15 aciertos al primer intento sin ayuda y al menos dos por espacio. El resumen cuenta las preguntas nuevas verificadas. Un acierto repetido puede contribuir al resultado global. La evidencia de dominio requiere novedad. Una recuperación nueva, al primer intento y sin ayuda, también cuenta fuera de Repasar. Sigue disponible la vía de repaso sin fallos anteriores. |
| B9-01 | Se portó de la referencia v1.6 la adaptación temática de preguntas pendientes. Una pregunta iniciada conserva borrador y ayudas con aviso bilingüe. Una exploración iniciada conserva los datos de sus pasos enlazados. Cambiar de idioma conserva la pregunta. |
| B9-03, B7-01 | El parser conserva los límites entre dígitos, admite espacios junto a la barra y el signo, coma, punto y denominador negativo. Las preguntas nuevas de completar exponentes excluyen la base 1. Se conserva la base 1 en cálculos conceptuales. Las preguntas de base con operandos positivos especifican «base positiva» en ambos idiomas. |
| B3-03, B3-24 · parte de I1 | Una entrada ilegible deja intactos los intentos. El valor correcto en una representación distinta de la pedida consume uno y recibe feedback específico. En conversiones de unidad se admiten fracciones equivalentes. La base auditada sólo generaba porcentaje → fracción. Para aplicar el caso aprobado de `25 %`, la misma familia también puede pedir la conversión inversa. Sólo entonces se admite el sufijo porcentual. |

## Conservación de partidas

Se mantienen la clave principal de almacenamiento y los créditos, fechas, logros, sesiones, ayudas, borradores y configuraciones válidas. Las pruebas migran perfiles sintéticos creados por los dos HTML históricos. Un respaldo antiguo sin preferencias visuales hereda las del navegador receptor. Si falta la primera fecha autónoma, se usa la última fecha conocida o, en su ausencia, la fecha de migración.

La aplicación guarda el texto original antes de escribir la migración. Ajustes permite descargarlo y recuperar la partida previa a una sustitución confirmada. Si el original es ilegible, el aviso permite descargar sus bytes de texto. Al sustituirlo, se conserva aparte para proteger una copia anterior legible. La copia HTML offline y el respaldo JSON de progreso siguen siendo descargas distintas.

El historial conserva sus firmas antiguas. Cuando sus datos estructurados permiten reconstruir la clave, la migración la añade al índice de preguntas conocidas. Dos créditos históricos de la misma ruta siguen contando como dos créditos ya obtenidos y bloquean un tercero. Las firmas opacas no permiten deduplicación retroactiva completa. Un borrador sin correspondencia fiable conserva su respuesta y ayudas, y lleva un aviso antes de terminarlo.

## Resultados reproducibles

Los scripts históricos `b8_estado.js` y `b9_contextos.js` reprodujeron en la base el reemplazo del JSON truncado, la admisión de `explored:null` y `rewardConfig:{}`, la evidencia obsoleta en desafío, la doble evidencia de rutas, el tema pendiente y la concatenación de dígitos. Para repetir esa reproducción desde la raíz en Bash se puede usar esta copia temporal.

```bash
base=$(mktemp)
git show 9fea961:racionalesMYP3.html > "$base"
node auditoria/scripts/b8_estado.js "$base"
node auditoria/scripts/b9_contextos.js "$base"
rm "$base"
```

La regresión final se ejecuta desde la raíz. Requiere Node.js y, para el navegador, Python con Playwright y Chromium. La variable opcional `CHROMIUM` selecciona el ejecutable. El registro íntegro con versiones y salidas está en `auditoria/resultados_i1.txt`.

```bash
node --test auditoria/scripts/i1_logica.js
python auditoria/scripts/i1_navegador.py
```

- **Lógica — 16 pruebas superadas.** Incluyen 2.613 generaciones con semilla fija, las seis exploraciones, los dos formatos históricos, límites del global y del repaso a las 24 horas, recuperación, asistencia y conservación del dominio. Se comparó el generador Pokemáticos byte por byte con el original y se verificó un código con identificadores ficticios.
- **Chromium — 12 recorridos superados.** Seis en iPad emulado de 820 × 1180 y los mismos seis en escritorio de 1280 × 800. Se usaron controles de la página, selector de importación, diálogos, descargas y recarga. Los estados de partida, el paso del tiempo y los fallos de almacenamiento se prepararon con fixtures. Las solicitudes externas estuvieron bloqueadas.

## Pendiente de verificación

La muestra de generadores comprueba estructura e identidad. Los oráculos matemáticos independientes se concentran en los casos de aceptación de I1. Quedan fuera de esta evidencia iPad físico, Safari/WebKit, lector de pantalla, cuotas reales de distintos navegadores y perfiles reales de alumnado. Los componentes pedagógicos de feedback y pistas de B3-03/B3-24 siguen pendientes de I4. `auditoria/MATRIZ_I1.csv` conserva los 107 IDs y actualiza los 12 afectados. El siguiente paso es la revisión docente de este paquete.
