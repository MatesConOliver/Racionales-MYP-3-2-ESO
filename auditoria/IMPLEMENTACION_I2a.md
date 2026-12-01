# Implementación I2a · Navegación y experiencia común

Fecha: 1 de diciembre de 2026. Base de trabajo: fusión I1 `54763d673ecc31d2d17b07f9dd88058ed43e1cc6`. HTML revisado: blob `591e97ed8df741ef126cbf665e400dd72ca35df8`. Última revisión funcional: `881c4d1`.

## Alcance y decisiones
- Mantener seis espacios, 21 objetivos, 67 familias, reglas de dominio, guardado I1 y generador Pokemáticos.
- Personalización explícita en tres modos. La selección provisional de favoritos se conserva al cambiar temporalmente de modo; Continuar confirma, salir cancela. No se guarda el borrador de preferencias entre recargas.
- Inicio prioriza actividades iniciadas, microlecciones a medias, errores y sesiones pendientes. Se indica espacio, objetivo y destreza.
- Progreso: mínimo de aciertos y cobertura por tipo. El avance visual usa el mínimo de nuevos aciertos que faltan para satisfacer ambas condiciones, sin cambiar los umbrales.
- Agrupar elección de tipos de ejercicio, separar ajustes y explicar Pokemáticos como opcional.
- Historial de navegación mediante History API, conservación de borradores y foco de navegación; la salida deliberada del historial del sitio no se impide.
- Tras revisar cinco capturas iPad, se retiró el botón fijo que tapaba las tarjetas finales, se compactaron las tarjetas, se alinearon botones Entrar, se corrigió la concordancia singular y se evitó mostrar 100 % de progreso con tipos pendientes.

## Trazabilidad (sin sobrescribir la matriz histórica)
| Hallazgos | Estado |
|---|---|
| B1-01, B1-04 | Modos explícitos y selección sin ambigüedad; comprobados funcionalmente. |
| B1-05 | Continuar en flujo normal, sin solapamiento; comprobados clics en las dos últimas tarjetas. La accesibilidad sin desplazamiento no está garantizada en todas las alturas. |
| B1-06 | Atrás/Adelante y conservación de borrador probados en Chromium en tres tamaños. |
| B1-07 | Textos de niveles y cálculo de tipos pendientes revisados; verificada barra incompleta con 3 aciertos de un solo tipo. |
| B1-08 | Presentación de Nova y personalización revisadas parcialmente; introducción pedagógica completa pendiente. |
| B1-10, B1-11 | Inicio y jerarquía de acciones revisados; selección por tipo agrupada. |
| B1-12, B1-13 | Avance parcial: historial, foco básico, etiquetas y separación de ajustes/Pokemáticos. Pendiente revisión accesible integral I2c. |
| B1-02, B1-03 | Pendientes en I2c/I3: árbol, desplazamiento y campo de respuesta. |
| B1-09, B2-02/03/05/06/07/16/19, B9-04/06 | No se declaran resueltos aquí: componentes pedagógicos, accesibilidad, bancos y traducciones específicas en paquetes posteriores. |

## Evidencias
Ejecutadas por el profesor en Codespaces sobre la versión anterior a los ajustes visuales finales:
- `node --test auditoria/scripts/i1_logica.js`: 16/16.
- `node --test auditoria/scripts/i2a_logica.js`: 1 prueba agrupada con 5 comprobaciones.
- `.venv/bin/python auditoria/scripts/i1_navegador.py`: 12/12 en Chromium 159.0.8154.6 (iPad emulado y escritorio).
- `.venv/bin/python auditoria/scripts/i2a_navegador.py`: 3/3 (iPad, móvil y escritorio).

Tras los ajustes finales, revisión `881c4d1`:
- El profesor volvió a ejecutar `i2a_navegador.py`: PASS ipad, PASS movil, PASS pc. Incluye ahora comprobaciones de clic en las dos últimas tarjetas, ausencia de solapamiento de Continuar y progreso accesible 2/3 cuando falta un tipo.
- Comprobación de sintaxis JS realizada antes de guardar el HTML final.
- No se han repetido las 16 pruebas I1 ni sus 12 recorridos tras esos últimos ajustes de CSS y texto. Pueden volver a ejecutarse en la regresión del siguiente subpaquete.
- Las capturas finales fueron generadas en Codespaces; las dos capturas corregidas no se han inspeccionado visualmente aquí. La primera serie sí fue revisada y motivó las correcciones. No se ha probado Safari/WebKit, iPad físico ni lector de pantalla.

## Siguiente paso
Revisión docente y fusión únicamente en `implementacion-level-up`. I2b debe partir de dicha fusión. Piloto aprobado: Amplificar fracciones (`equiv`). No se ha implementado I2b ni desplegado la app.
