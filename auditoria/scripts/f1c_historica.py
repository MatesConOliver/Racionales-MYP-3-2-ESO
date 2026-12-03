"""Casos F1 vigentes sobre el HTML integrado y sobre el arnés de continuidad F1b."""
import sys
from f1a_navegador import audit, at, BASE

if __name__ == '__main__':
    cases = ['continuidad','pestanas-y-cuota','novedad-y-repaso','cierres-i7c','pkm',
             'global','accesibilidad','sin-red-y-arbol','repaso-espaciado','recurso-equivalencias',
             'ilegible-y-lectura','migracion-1.5','migracion-1.6']
    if '--referencia' in sys.argv:
        sys.argv.remove('--referencia')
        audit.HTML = at(BASE, 'racionalesMYP3.html')
        cases = ['agotamiento','novedad-entre-objetivos','progreso-visible','investigacion-pendiente']
    for case in cases:
        sys.argv.extend(['--caso',case])
    audit.main()
