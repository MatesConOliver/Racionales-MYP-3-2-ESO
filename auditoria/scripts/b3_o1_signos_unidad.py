"""B3 · Obj.1 · Simplificar: negativos (convención -a/b, a/-b), n/n -> 1, impropias, equivalencias decimales/mixtas."""
import re, math
from b3_common import *
def ver(s):
    return " ".join(tail(s,"Tu respuesta").split())[-160:]
def hasta(s, pred, maxn=40):
    for k in range(maxn):
        reiniciar(s); obj2(s,0); tipo(s,1,"Practicar")
        t=body(s); m=re.search(r"completamente\s+(−?\d+)\s+(−?\d+)",t)
        if m and pred(int(m.group(1).replace("−","-")),int(m.group(2).replace("−","-"))): return int(m.group(1).replace("−","-")),int(m.group(2).replace("−","-")),k
    return None
s=home()
def probar_vals(n,d,vals):
    print(f"\n== {n}/{d}")
    for v in vals:
        answer(s,v); print(f"  {v!r:10} ->",ver(s))
        if s.pg.get_by_role("button",name="Continuar").count(): print("   (aceptada, fin)"); break
def caso(pred, valsf):
    r=hasta(s,pred)
    if not r: print("no encontrado"); return
    n,d,_=r; probar_vals(n,d,valsf(n,d))
# entero como resultado: ¿se acepta "1" / "-3" o solo "1/1" / "-3/1"?
caso(lambda n,d: n==d and n>0, lambda n,d:["1","1/1"])
caso(lambda n,d: d!=0 and n%d==0 and abs(n)!=abs(d) and n*d<0, lambda n,d:[str(n//d),f"{n//d}/1"])
print("ERR",s.errors); s.close()
