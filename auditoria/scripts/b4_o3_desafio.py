"""B4 · Obj.3: Desafío con un fallo deliberado (error: mantener signo) y aciertos calculados desde el enunciado."""
from b4_common import *
import re
from fractions import Fraction as F
N=r"(-?−?\d+(?: \d+)?)"
def num(z):
    k=z.replace("−","-").split(); return F(int(k[0]),int(k[1])) if len(k)==2 else F(int(k[0]))
fr=lambda x:f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
s=home(); obj3(s,2); s.click("🎯 Desafío")
for q in range(4):
    t=txt(s); print(f"-- pantalla {q}:",t[:230]); s.shot(f"o3_desafio_{q}")
    if "Comprobar" not in t: break
    if "Escribe el opuesto" in t: a=-num(re.search(r"opuesto de "+N,t).group(1)); r=a
    elif "Calcula |" in t: a=abs(num(re.search(r"\|\s*"+N,t).group(1))); r=a
    else: m=re.search(r"son "+N+" y "+N,t); r=num(m.group(2))-num(m.group(1))
    if q==0: r=-r if r else F(1,2)
    s.pg.locator("input:visible").first.fill(fr(r)); s.click("Comprobar"); print("   ",fr(r),"→",(st(s) or txt(s)[-160:]).replace("\n"," ")[:160])
    c=s.pg.get_by_role("button",name="Continuar",exact=False)
    if c.count(): c.first.click(); s.pg.wait_for_timeout(250)
print("== FIN:",txt(s)[:500]); s.shot("o3_desafio_fin")
s.close()
