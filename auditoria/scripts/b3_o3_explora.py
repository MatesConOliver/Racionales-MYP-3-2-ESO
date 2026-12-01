"""B3 · Obj.3 · exploración «Reconstruye una unidad» (3 preguntas conectadas): recorrido completo y cierre."""
import re
from b3_o3_common import *
s=home(); obj2(s,2); s.click("Explorar")
def resp(t):
    m=re.search(r"tiene (\d+) segmentos y mide (\d+) (\d+) de la unidad",t)
    if m and "forman" in t and "¿Cuántos segmentos forman 1" in t: N,a,b=map(int,m.groups()); return N//a
    return None
t=txt(s); print("P1:",t[t.find("Situación"):t.find("Figura dada")]); m=re.search(r"tiene (\d+) segmentos y mide (\d+) (\d+)",t); N,a,b=map(int,m.groups()); per=N//a; U=per*b
print(f"[auditor] N={N} a/b={a}/{b} → 1/{b}={per}, unidad={U}")
piezas(s,per); print("R1→",comprobar(s).replace("\n"," / ")[:250])
ans={2:U}
for k in (2,3,4):
    if s.pg.get_by_role("button",name="Continuar").count()==0: break
    s.click("Continuar"); t=txt(s); print(f"\nP{k}:",t[t.find("Situación") if "Situación" in t else 40:][:520]); s.shot(f"o3_explora_{k}",full=True)
    if k==2: piezas(s,U); print(f"R{k}→",comprobar(s).replace("\n"," / ")[:300])
    elif k==3:
        m=re.search(r"construye (\d+) (\d+) de la unidad",t) or re.search(r"(\d+) (\d+) de la unidad",t); c,e=map(int,m.groups()); print("[auditor] objetivo",c,e); piezas(s,U*c//e); print(f"R{k}→",comprobar(s).replace("\n"," / ")[:300])
s.click("Continuar") if s.pg.get_by_role("button",name="Continuar").count() else None
print("\nFINAL:",txt(s)[40:900]); s.shot("o3_explora_final",full=True)
s.close()
