"""B4 · Obj.1 «Colocar un racional»: stepper, marcador, formatos, errores, pistas y solución."""
from b4_common import *
import re
from fractions import Fraction as F
JS="()=>{const v=document.querySelector('svg.diagram');const c=v.querySelector('circle');return {aria:v.getAttribute('aria-label'),cx:c?+c.getAttribute('cx'):null}}"
def estado(): d=s.pg.evaluate(JS); i=s.pg.get_by_label("Posición",exact=True); return d["cx"], i.input_value()
def carga(pred):
    while True:
        t=txt(s); m=re.search(r"Coloca P en (−?\d+) (\d+) \.",t); n,sub=(int(m.group(1).replace("−","-")),int(m.group(2))) if m else (None,None)
        if m and pred(n,sub): return n,sub
        reiniciar(s); obj3(s,0); tipo(s,1,"Practicar")
s=home(); obj3(s,0); tipo(s,1,"Practicar")
n,sub=carga(lambda n,sub: n<0 and abs(n)>sub); print("Pide",n,"/",sub); s.shot("o1_colocar_base")
print("inicial (cx, valor):",estado())
b=lambda x: s.pg.get_by_role("button",name=x,exact=True).first
b("+").click(); print("tras '+':",estado()); b("+").click(); print("tras '+' ×2:",estado()); b("−").click(); b("−").click(); b("−").click(); print("tras −×3:",estado())
for _ in range(25): b("−").click()
print("tras 25 más '−' (tope):",estado())
for _ in range(60): b("+").click()
print("tras 60 '+' (tope):",estado())
def pr(k,a):
    i=s.pg.get_by_label("Posición",exact=True); i.fill(a); s.click("Comprobar"); print(f"- {k} [{a}] →",st(s) or " ".join(body(s).split())[-200:])
fr=lambda x:f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
v=F(n,sub)
for k,a in {"signo opuesto":fr(-v),"desde el entero sin signo":fr(F(abs(n)%sub,sub)),"una marca de más":fr(v+F(1,sub)),"una marca de menos":fr(v-F(1,sub)),"numerador solo":str(n)}.items(): pr(k,a)
print("## pistas")
for h in range(2): s.click("Necesito una pista",exact=False); print(f" pista {h+1}:"," ".join(body(s).split())[-300:])
s.click("Ver solución",exact=False); print(" solución:"," ".join(body(s).split())[-400:]); s.shot("o1_colocar_solucion")
print("## formatos")
for key in ("decimal","equiv","mixto"):
    reiniciar(s); obj3(s,0); tipo(s,1,"Practicar"); n,sub=carga(lambda n,sub: sub in(2,4,5) and n%sub!=0 and abs(n)>sub); v=F(n,sub); print(" pide",fr(v))
    a={"decimal":str(float(v)).replace(".",","),"equiv":f"{n*2}/{sub*2}","mixto":f"{int(v)} {abs(n)%sub}/{sub}"}[key]; pr(key,a)
s.close()
