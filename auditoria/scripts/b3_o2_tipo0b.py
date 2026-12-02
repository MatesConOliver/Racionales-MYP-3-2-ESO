"""B3 · Obj.2 · tipo 0: variante dada (argv[1]); pistas y solución antes de acertar."""
import sys
from b3_common import *
s=home(); want=sys.argv[1]
for k in range(16):
    reiniciar(s); obj2(s,1); tipo(s,0,"Practicar")
    if want in body(s): break
print(" ".join(body(s).split())[60:330])
def st(): return " || ".join(x for x in s.pg.locator("[role=status]").all_inner_texts() if x.strip())[:500]
for i in range(3):
    if s.pg.get_by_role("button",name="Necesito una pista").count(): s.click("Necesito una pista"); print(f"PISTA{i+1}:",st())
if s.pg.get_by_role("button",name="Ver solución").count(): s.click("Ver solución"); print("SOLUCIÓN:",st()); print(" ".join(body(s).split())[:700])
s.shot("o2_t0_solucion",full=True)
s.close()
