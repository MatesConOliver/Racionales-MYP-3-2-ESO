# I7a — Calculo potencias racionales

## Alcance aprobado
Propuestas a–g aprobadas sin cambios. Atiende B7-02, manteniendo las correcciones de B7-01 realizadas en I1. I7b se reserva para las propiedades; I7c para patrones y raíces.

- Tres familias existentes (power, powerneg, zero), seis modalidades: producto, cálculo, signo interior/exterior, comparación, exponente 0/1 y bases especiales 0/1/−1. Sin exponentes negativos ni notación científica.
- Bases enteras, racionales y decimales. Exponentes hasta 6 y potencias de diez ordinarias. Si una representación decimal exacta requiere más de siete cifras decimales, se usa la representación fraccionaria; no se redondea. 0^0 se clasifica como no definido en este tema.
- Contrastes de paridad y posición del signo con expansión de factores, patrón descendente para justificar exponente cero, pistas y soluciones graduadas. No se muestran soluciones antes del Desafío.
- Seis mundos con contexto significativo en cálculo: diseño, música, vídeo/redes, Minecraft, manga, ciencia/tecnología. Los demás usan cálculo directo; signos, exponentes y elección de producto son directos. Sin datos externos.
- Cinco destrezas y Desafío en rondas de tres y dos (o solo pendientes). El menú del espacio y el objetivo muestran el mismo contador.
- Identidad independiente de idioma, tema, decimal/fracción y elección de producto/cálculo; comparación de signo comparte novedad con cálculo del signo para la misma base y exponente. Se conservan las sesiones históricas, borradores y objetivos ya conseguidos; se reconocen destrezas parciales históricas inequívocas. El generador PKM no se modifica.
- Se ajusta la prueba I1 de base 1 para verificarla en la nueva familia de casos especiales, sin retirar las comprobaciones de ambigüedad de las propiedades.

## Validación
- 9/9 pruebas específicas de I7a en motor JS y DOM simulados, no proceso Node real.
- Regresión inmediata I6a (11/11), I6b (12/12) e I6c (13/13) en el mismo entorno. Total 45/45.
- Durante la implementación se detectaron y corrigieron un distractor ambiguo (2^2 como 2 × 2) y un desbordamiento de la precisión decimal permitida.
- Script de navegador I7a preparado para 3 tamaños, 14 capturas iPad, cálculo, error, pistas, ejemplos, idioma, contexto, guardado/importación y dominio. Pendiente ejecutar Node y navegador real en Codespaces; no hay resultados de navegador aún.
- Ejecutar desde raíz: node --test auditoria/scripts/i*_logica.js y .venv/bin/python auditoria/scripts/i7a_navegador.py. Revisar capturas antes de fusionar. No se ha modificado main.
