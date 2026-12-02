"""B3 · Obj.1 · Amplificar: error aditivo, copiar el otro término y fracción entera -> mensaje exacto en pantalla."""
import re
from b3_common import *
s=home(); obj2(s,0); tipo(s,0,"Practicar")
t=body(s); q=t[t.find("Completa"):t.find("Número")]; x=re.findall(r"□|\d+",q); den="denominador" in q
if den: a,b,c=map(int,x[:3]); ok=b*(c//a); vals=[("aditivo",b+(c-a)),("copia el término dado",c),("fracción entera",f"{c}/{ok}")]
else: a,b,d=int(x[0]),int(x[1]),int(x[3]); ok=a*(d//b); vals=[("aditivo",a+(d-b)),("copia el término dado",d),("fracción entera",f"{ok}/{d}")]
print(" ".join(q.split()),"-> correcta",ok)
sel=lambda: " ".join(s.pg.locator("[role=status]").all_inner_texts()).replace("\n"," ")
for nm,v in vals: answer(s,v); print(f"{nm:24} {v!s:8} ->",sel()[:200])
s.close()
