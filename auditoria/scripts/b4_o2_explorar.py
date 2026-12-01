"""B4 · Obj.2: exploración «¿Siempre hay otro número?» con respuesta ≠ media en P1."""
from b4_common import *
import re
from fractions import Fraction as F
s=home(); obj3(s,1); s.pg.get_by_role("button",name="Explorar").first.click(); s.pg.wait_for_timeout(300)
t=txt(s); print("P1:",t[:300]); s.shot("o2_explorar_p1",full=True)
m=re.search(r"entre (−?\d+(?: \d+)?) y (−?\d+(?: \d+)?)\.",t)
def f(z):
    k=z.replace("−","-").split(); return F(int(k[0]),int(k[1])) if len(k)==2 else F(int(k[0]))
lo,hi=f(m.group(1)),f(m.group(2)); ans=lo+(hi-lo)/10; print("lo,hi",lo,hi,"respuesta ≠ media:",ans)
def resp(a):
    s.pg.locator("input:visible").first.fill(a); s.click("Comprobar"); print("  feedback:",(st(s) or txt(s)[-250:])[:250])
resp(f"{ans.numerator}/{ans.denominator}")
for n in ("Continuar","Siguiente"):
    if s.pg.get_by_role("button",name=n).count(): s.click(n); break
s.pg.wait_for_timeout(300); t=txt(s); print("P2:",t[:300]); s.shot("o2_explorar_p2")
m=re.search(r"otro entre (−?\d+(?: \d+)?) y (−?\d+(?: \d+)?)\.",t); print(" extremos P2:",m.groups() if m else None,"| mid esperado",(lo+hi)/2)
mid=(lo+hi)/2; a2=lo+(mid-lo)/3; resp(f"{a2.numerator}/{a2.denominator}")
for n in ("Continuar","Siguiente"):
    if s.pg.get_by_role("button",name=n).count(): s.click(n); break
s.pg.wait_for_timeout(300); print("P3:",txt(s)[:400]); s.shot("o2_explorar_p3")
s.pg.locator("main label, main [role=radio]").first.click(); s.click("Comprobar"); print("  feedback:",(st(s) or txt(s)[-250:])[:300])
for n in ("Continuar","Siguiente","Terminar","Finalizar"):
    if s.pg.get_by_role("button",name=n).count(): s.click(n); break
s.pg.wait_for_timeout(400); print("FINAL:",txt(s)[:600]); s.shot("o2_explorar_final",full=True)
s.close()
