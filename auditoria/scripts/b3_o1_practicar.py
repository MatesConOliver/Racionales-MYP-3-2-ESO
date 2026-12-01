"""B3 · Obj.1 · Practicar 'Amplificar fracciones' y 'Simplificar fracciones': enunciado, visual, errores típicos, pistas, solución."""
import sys
from b3_common import *
import re
which=int(sys.argv[1]) if len(sys.argv)>1 else 0
s=home(); obj2(s,0); tipo(s,which,"Practicar")
print(body(s)); s.shot(f"o1_practicar_{which}")
print("BTNS",s.btns()); s.close()
