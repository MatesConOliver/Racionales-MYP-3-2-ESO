# I5d — Signos y significado de las operaciones

## Cambios
- a–b: representación en la recta común, pasos de signos, microexploración opcional con predicción, cero y síntesis de las cuatro combinaciones después de comprobar.
- c: cálculo, dirección, equivalencia, interpretación, diagnóstico y deshacer, dos familias existentes; sin alterar la identidad matemática por contexto o formato.
- d: investigación de cinco preguntas con rectas y feedback. Predicción y comprobación se realizan en la primera pantalla; contraste positivo y cero antes de transferencia. El logro usa el identificador 13 y las sesiones antiguas siguen recuperables desde el objetivo 11.
- e: doce mundos y modo directo, unidades opcionales correctas, error de unidad como formato.
- f: feedback específico sin atribuir con certeza un razonamiento, pistas graduadas, equivalencias con denominador común, acceso al explorador independiente conservando el borrador.
- g: seis destrezas con dos rondas iniciales de tres, prioridad de pendientes, conservación del objetivo histórico sin acreditar destrezas nuevas. Las identidades de la microexploración quedan reservadas.

## Validación realizada
- 183/183 casos ejecutados en V8 con DOM simulado: 166 regresiones I2a–I5c y 17 I5d. No equivale a ejecutar Node o Playwright real.
- Banco: signadd: 8144 filas / 1837 parejas exactas; signsub: 9981 filas / 1837 parejas exactas. Oráculo racional independiente y validación de modalidades.
- PKM: bloque generador idéntico byte por byte al de la rama base.

## Pendiente antes de fusionar
Ejecutar `node --test auditoria/scripts/i*_logica.js` (incluye I1, que necesita Git y Node reales), `.venv/bin/python auditoria/scripts/i5d_navegador.py`, y regresiones de navegador I5c/I5b. Revisar capturas del iPad, navegación y exportación/importación en navegador. Móvil no bloqueante por acuerdo previo. El explorador de equivalencias es un recurso independiente; la pista específica utiliza el denominador del ejercicio. No se toca I5e/I5f.
