"""B4 · Obj.3: errores plausibles, formatos, pistas y solución por tipo."""
from b4_common import *
import re
from fractions import Fraction as F
s=home()
def num(z):
    z=z.replace("−","-").replace("-","-"); k=z.split(); return F(int(k[0]),int(k[1])) if len(k)==2 else F(int(k[0]))
def fr(x): return f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
def pr(k,a):
    s.pg.locator("input:visible").first.fill(a); s.click("Comprobar")
    print(f"  - {k} [{a}] →",(st(s) or txt(s)[-150:]).replace("\n"," ")[:130])
N=r"(-?−?\d+(?: \d+)?)"
import sys
for i,nom in enumerate(("OPUESTO","ABS","DIST")):
    if i not in map(int,sys.argv[1].split(',')): continue
    print("###",nom)
    want=1 if i==0 else (int(sys.argv[2]) if i==1 else 0)
    while True:
        reiniciar(s); obj3(s,2); tipo(s,i,"Practicar"); t=txt(s)
        if i==2: break
        m=re.search(r"(?:opuesto de|\|)\s*"+N,t)
        if (num(m.group(1))>0)==(want>0): break
    if i==2:
        m=re.search(r"son "+N+" y "+N,t); a,b=num(m.group(1)),num(m.group(2)); print(" ",a,b)
        c={"distancia negativa":fr(-(b-a)),"|b|−|a| (resta de absolutos)":fr(abs(abs(b)-abs(a))),"b+a (suma con signo)":fr(a+b),"solo |b|":fr(abs(b)),"con unidad":fr(b-a)+" m",}
    else:
        m=re.search(r"(?:opuesto de|\|)\s*"+N,t); a=num(m.group(1)); print(" ",a)
        c={"opp":{"mantener signo (=|a|)":fr(a),"inverso":fr(1/a),"decimal si procede":str(float(a))},
           "abs":{"cambiar signo siempre":fr(-a),"mantener el signo":fr(a)}}["opp" if i==0 else "abs"]
    for k,v in c.items(): pr(k,v)
    for h in range(2): s.click("Necesito una pista",exact=False); print(f"   pista {h+1}:"," ".join(body(s).split())[-210:])
    s.click("Ver solución",exact=False); print("   solución:"," ".join(body(s).split())[-260:])
s.close()
