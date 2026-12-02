"""B3 · Obj.2 · pistas literales de cada tipo (argv[1]=tipo 0-2) y feedback de errores plausibles (argv[2]=lista a;b;c)."""
import sys
from b3_common import *
which=int(sys.argv[1]); errs=sys.argv[2].split(";") if len(sys.argv)>2 and sys.argv[2] else []
s=home(); obj2(s,1); tipo(s,which,"Practicar")
b0=" ".join(body(s).split()); print("ENUNCIADO:",b0[60:330])
def st(): return " || ".join(x for x in s.pg.locator("[role=status]").all_inner_texts() if x.strip())[:500]
for e in errs:
    answer(s,e); print("ERR",repr(e),"→",st())
prev=" ".join(body(s).split())
for i in range(3):
    if s.pg.get_by_role("button",name="Necesito una pista").count()==0: break
    s.click("Necesito una pista"); cur=" ".join(body(s).split()); 
    print(f"PISTA{i+1}:",cur.replace(prev[:40],"")[-260:] if cur!=prev else "(sin cambio)"); prev=cur
if s.pg.get_by_role("button",name="Ver solución").count(): s.click("Ver solución"); print("SOLUCIÓN:"," ".join(body(s).split())[-330:])
s.shot(f"o2_t{which}_solucion",full=True)
s.close()
