"""B3 · Obj.1 · Simplificar: respuesta equivalente sin reducir / decimal / valor distinto -> mensaje exacto en pantalla."""
import re, math
from b3_common import *
s=home(); obj2(s,0); tipo(s,1,"Practicar")
for _ in range(30):
    t=body(s); n,d=map(int,re.findall(r"completamente\s+(\d+)\s+(\d+)",t)[0]); g=math.gcd(n,d)
    if g>1 and g//2*2==g or g in (4,6,8,9) or (g>1 and n//g>1 and d//g>1): break
    reiniciar(s); obj2(s,0); tipo(s,1,"Practicar")
print("pregunta",n,d,"-> ",n//g,d//g)
sel=lambda: " ".join(s.pg.locator("[role=status]").all_inner_texts()).replace("\\n"," ")
for nm,v in [("equivalente sin reducir (a la mitad)",f"{n//2}/{d//2}" if n%2==0 and d%2==0 else f"{n}/{d}"),("sin cambiar",f"{n}/{d}"),("decimal",str(round(n/d,4))),("valor distinto",f"{n//g+1}/{d//g}")]:
    answer(s,v); print(f"{nm:38} {v:8} ->",sel()[:200])
s.shot("o1_formato_simplificar"); s.close()
