# Level Up — Entrega de cierre de auditoría (B1–B10)

No contiene una aplicación modificada. No se ha hecho commit/push desde ChatGPT. Base auditada: `racionalesMYP3.html` v1.5 (SHA-256 `6f5103dcb2e8d87d55d2bcc244a559db21ff3dd691aeaa5ae9c40d60885df9e2`).

## Incorporar al repositorio
1. Descomprime el ZIP. Copia los documentos dentro de `auditoria/` en `auditoria-pedagogica`, reemplazando **solo** `HALLAZGOS.md` y `COBERTURA.md` por estas versiones acumulativas (si el remoto ha avanzado, concilia antes). Conserva scripts y capturas anteriores. Copia los nuevos scripts de `scripts/` junto a los existentes y JSON de resultados al directorio de auditoría. No hace falta volver a subir los siete PDF ya existentes en `referencias/`.
2. Para recuperar la corrección de mundos, añade la v1.6 de referencia como `referencias/level-up-racionales-2eso-v1.6.html` (archivo aparte, no reemplaza el original). Está disponible como descarga separada en la conversación. El ZIP no incluye los HTML ni los PDF para evitar duplicar archivos.
3. Haz commit de documentos/scripts. Tras aprobación docente, crea rama de implementación desde ese commit, por ejemplo `implementacion-level-up`. Mantén la rama de auditoría inmutable como referencia. Ejecuta el prompt `PROMPT_CODEX_I1.md` solo para I1.

## Archivos
- `HALLAZGOS.md`, `COBERTURA.md`: versiones acumulativas con B8/B9/B10. Los 101 IDs B1–B8 se conservan; 6 IDs B9 (dos formalizan notas previas). No hay cambios en el HTML.
- `PLAN_IMPLEMENTACION.md`: plan por dependencias, decisiones pendientes, alcance curricular y criterios de aceptación. `MATRIZ_PLAN.csv`: los 107 IDs, asignados a paquete; no es matriz de resolución.
- `AUDITORIA_Level_Up_2ESO.md`: marco original; su cabecera esperaba v1.6, pero se comprobó que la base real es v1.5 (ver plan).
- `PROMPT_CODEX_I1.md`: encargo acotado para iniciar I1 después de aprobar, no para ejecutar todo el plan.
- `scripts/b8_estado.js`, `scripts/b9_contextos.js`, `resultados_*.json`: reproducciones sobre el código original con DOM/almacenamiento simulados. Ejecuta desde raíz `node auditoria/scripts/b9_contextos.js racionalesMYP3.html` y análogo B8. Los scripts son diagnósticos, no tests de éxito tras corregir. Conservar resultados históricos y añadir tests de regresión con asserts en la rama de implementación. No se verificó navegación real, lector de pantalla, imágenes externas ni iPad físico en B8/B9.
