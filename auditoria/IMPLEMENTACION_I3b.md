# Implementación I3b · Cuento sin repetir

Fecha: 1 de diciembre de 2026.
Base: fusión I3a, `ad9830316faf2b8f5fe2f2f27d52a2d59779b8af`.
Revisión probada: `b72c1eadcbb78323a694c84fbc5716d1c6449a32`.
HTML blob comprobado: `11c37e7b70333450f1b10f8bf4b33fb093ee4a5c`.

## Alcance
Se conservan las 67 familias y los 21 objetivos globales. Tres familias del objetivo Cuento sin repetir:
- code: 42 estructuras (4–10 cifras disponibles, 2–4 posiciones, con/sin repetición), variantes de recuento y peor caso; se permite cero inicial expresamente. Peor caso y cambio temático no crean novedad matemática.
- pairs y double: 28 variantes de tarea por familia (3–16 participantes, recuento o diagnóstico). Se distinguen parejas no ordenadas, encuentros en ambos sentidos y diagonal excluida.
- Total: 98 variantes de estructura/tarea, no 98 evidencias matemáticas independientes. El diagnóstico y recuento con igual número de participantes en una misma familia son equivalentes a efectos de novedad. No se eliminan créditos históricos.
- Contextos ES/EN separados de la lógica, 12 mundos y modo directo. Ejemplo independiente, representación de posiciones o tabla, ayudas graduadas y feedback específico prudente. Reflexión abierta opcional con autorrevisión, sin afirmar evaluación automática.
- Desafío sin visual resuelto antes de comprobar; organizador textual opcional guardado. Refuerzo con pregunta diferente tras error. No se cambian umbrales de dominio ni generador PKM.

## Evidencias
Ejecutadas por el profesor en Codespaces sobre la revisión indicada:
- `node --test auditoria/scripts/i*_logica.js`: 46/46, cero fallos, incluidas 8 pruebas nuevas I3b.
- Regresión completa de todos los scripts `i*_navegador.py`: 27/27 recorridos Chromium 159.0.8154.6 (12 I1; 3 cada uno I2a, I2b, I2c, I3a, I3b). Se recupera la regresión pendiente después de los ajustes finales de I3a.
- Los oráculos enumeran los códigos y las parejas independientemente de las fórmulas del generador. Se comprueban 1092 instancias de códigos (incluidos peor caso y recuento) y 728 de parejas/encuentros (incluido diagnóstico), distribuidas entre los 13 modos temáticos. La prueba no equivale a una revisión manual de todos los enunciados.
- Revisión visual de las cinco capturas iPad: códigos, peor caso, parejas, diagnóstico, solución de ida y vuelta. Satisfactoria; no se requieren cambios adicionales para cerrar I3b.

## Trazabilidad
Avance sobre B2-02/03/06/08/09/10/16/17/18 en las tres familias. B2-10 permanece transversal (justificación abierta y análisis no se consideran completamente automatizados); B2-16 continúa en familias restantes. No se declaran cerrados los hallazgos de divisores, rectángulos, rutas o exploración de saludos que corresponden a I3c/I3d.

## Límites
Las tablas se muestran hasta ocho participantes; no son manipulativas. Las casillas de posiciones son una representación estática, no campos de respuesta. El organizador es textual. Registrar estas oportunidades de UX para la revisión final, sin ampliar el alcance actual. Pendientes Safari/WebKit, iPad físico y lectores de pantalla reales. No desplegar. Fusionar únicamente en implementacion-level-up.

## Siguiente
I3c: divisores sistemáticos y recuento de rectángulos en cuadrícula. Revisar menú docente y auditoría B2 antes de implementar. Mantener el enfoque de parejas de factores, explicación de factorización prima y recuento por tamaños sin adelantar combinatoria formal.
