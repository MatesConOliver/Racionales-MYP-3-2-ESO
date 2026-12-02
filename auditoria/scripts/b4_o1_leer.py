"""B4 · Obj.1 «Leer la recta»: formatos y errores plausibles, pistas y solución sobre una carga de Practicar."""
from b4_common import *
import re,sys
from fractions import Fraction as F
JS="""()=>{const v=document.querySelector('svg.diagram');const c=v.querySelector('circle');return {aria:v.getAttribute('aria-label'),cx:+c.getAttribute('cx')}}"""
def carga():
    while True:
        d=s.pg.evaluate(JS); sub=int(re.search(r"subdivisiones de (\d+)",d["aria"]).group(1)); n=round((d["cx"]-180)/75*sub)
        if sub>=3 and abs(F(n,sub))>F(1,1) : return n,sub
        reiniciar(s); obj3(s,0); tipo(s,0,"Practicar")
s=home(); obj3(s,0); tipo(s,0,"Practicar"); n,sub=carga(); v=F(n,sub); print("P =",n,"/",sub,"=",float(v)); s.shot("o1_leer_base")
def fr(x): return f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
ent=int(v) if v>0 else -int(-v)
def fresh(first=False):
    if not first: reiniciar(s); obj3(s,0); tipo(s,0,"Practicar")
    return carga()
def pr(k,a):
    s.pg.locator("input:visible").first.fill(a); s.click("Comprobar"); print(f"- {k} [{a!r}] →",st(s) or " ".join(body(s).split())[-250:])
ent=int(v) if v>0 else -int(-v)
print("## errores en la misma carga")
for k,a in {"signo opuesto":fr(-v),"desde el entero (sin signo)":fr(abs(v)-abs(ent)) if v!=ent else "9","solo numerador":str(n),"sub+1":f"{n}/{sub+1}","invertida":f"{sub}/{n}","decimal mal":str(round(float(v)+0.1,1)),"vacío":""}.items(): pr(k,a)
print("## pistas"); 
for h in range(2):
    s.click("Necesito una pista",exact=False); print(f" pista {h+1}:"," ".join(body(s).split())[-330:])
s.click("Ver solución",exact=False); print(" solución:"," ".join(body(s).split())[-500:]); s.shot("o1_leer_solucion")
print("## formatos (una carga cada uno)")
fm=lambda n,sub,v:{"decimal punto":str(round(float(v),3)),"decimal coma":str(round(float(v),3)).replace(".",","),"equivalente x2":f"{n*2}/{sub*2}","signo +":"+"+fr(v),"fracción con espacios":" "+fr(v).replace("/"," / ")}
for key in ["decimal punto","decimal coma","equivalente x2","signo +","fracción con espacios"]:
    n,sub=fresh(); v=F(n,sub); print(" P =",fr(v)); pr(key,fm(n,sub,v)[key])
s.close()
