"""B3 · Obj.1 · Desafío (amplificar/simplificar): enunciados y resumen final, respondiendo bien (calculado por el auditor)."""
import re, math
from b3_common import *
s=home(); obj2(s,0); s.click("🎯 Desafío")
for i in range(6):
    t=body(s); print(f"\n[{i}]"," ".join(t.split())[:330])
    m=re.search(r"Completa el (numerador|denominador):\s+(.*?)Número",t,re.S)
    if m:
        x=re.findall(r"□|\d+",m.group(2)); 
        if m.group(1)=="denominador": a,b,c=map(int,x[:3]); ans=b*(c//a)
        else: a,b,d=int(x[0]),int(x[1]),int(x[3]); ans=a*(d//b)
    else:
        m=re.search(r"completamente\s+(\d+)\s+(\d+)",t)
        if not m: break
        n,d=map(int,m.groups()); g=math.gcd(n,d); ans=f"{n//g}/{d//g}"
    answer(s,ans); print("  ->"," ".join(tail(s,"Tu respuesta" if "Tu respuesta" in t else "Número que falta").split())[:150])
    if s.pg.get_by_role("button",name="Continuar").count(): s.click("Continuar")
    else: break
print("\nFINAL:"," ".join(body(s).split())[:600]); s.shot("o1_desafio_fin"); print("ERR",s.errors); s.close()
