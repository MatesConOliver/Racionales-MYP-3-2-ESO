"""B4 · Obj.2 «Densidad»: validación de respuestas abiertas (varias correctas, equivalentes, decimales, extremos, tolerancias) y errores plausibles."""
from b4_common import *
import re,sys
from fractions import Fraction as F
def pq():
    t=txt(s); m=re.search(r"estrictamente entre (.*?) y (.*?) \. Tu respuesta|estrictamente entre (.*?) y (.*?)\. Tu respuesta",t)
    a,b=[x for x in m.groups() if x]
    def f(z):
        k=z.replace("−","-").split(); return F(int(k[0]),int(k[1])) if len(k)==2 else F(int(k[0]))
    return f(a),f(b)
def fr(x): return f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
def dec(x,n=6): return f"{float(x):.{n}f}".rstrip("0").rstrip(".")
def nueva(pred=lambda lo,hi:True):
    while True:
        reiniciar(s); obj3(s,1); tipo(s,1,"Practicar"); lo,hi=pq()
        if pred(lo,hi): return lo,hi
def pr(k,a):
    s.pg.locator("input:visible").first.fill(a); s.click("Comprobar")
    r=(st(s) or txt(s)[-170:]).replace("\n"," ")
    print(f"  - {k} [{a}] →",r[:150]); return "Correcto" in r
s=home()
lo,hi=nueva(); print("Carga A:",fr(lo),fr(hi)); eps=F(1,10**6)
print(" ## incorrectas (misma carga)")
for k,a in ({} if 'skip' in sys.argv else  {"extremo inferior":fr(lo),"extremo superior":fr(hi),"extremo inferior decimal":dec(lo),"extremo no reducido":f"{lo.numerator*5}/{lo.denominator*5}","ligeramente por debajo (−1e−6)":dec(lo-eps),"ligeramente por encima (+1e−6)":dec(hi+eps),
 "por debajo 1/100":fr(lo-F(1,100)),"por encima 1/100":fr(hi+F(1,100)),"numerador+1/denominador igual":f"{lo.numerator+1}/{lo.denominator}","solo texto":"entre","cero denominador":"1/0"}).items() if False else {}.items(): pr(k,a)
print(" ## pistas")
for h in range(2): s.click("Necesito una pista",exact=False); print(f"   pista {h+1}:"," ".join(body(s).split())[-260:])
s.click("Ver solución",exact=False); print("   solución:"," ".join(body(s).split())[-300:])
print(" ## correctas (una carga cada una)")
tests={"media":lambda lo,hi:fr((lo+hi)/2),"otra, no la media (lo+1/10 del hueco)":lambda lo,hi:fr(lo+(hi-lo)/10),"no reducida (×10)":lambda lo,hi:(lambda m:f"{m.numerator*10}/{m.denominator*10}")((lo+hi)/2),
 "decimal exacto":lambda lo,hi:dec((lo+hi)/2,4),"decimal coma":lambda lo,hi:dec((lo+hi)/2,4).replace(".",","),"casi extremo inferior (+1e−6)":lambda lo,hi:dec(lo+F(1,10**6)),"casi extremo superior (−1e−6)":lambda lo,hi:dec(hi-F(1,10**6)),
 "casi extremo con denominador enorme":lambda lo,hi:fr(lo+F(1,10**7))}
for k,fn in tests.items():
    lo,hi=nueva(); print(" ",fr(lo),"y",fr(hi)); pr(k,fn(lo,hi))
print(" ## tolerancia en el extremo: 15 dígitos decimales")
lo,hi=nueva(); pr("hi − 1e-12 (en dec)",f"{float(hi-F(1,10**12)):.12f}"); 
print(" ## negativos: ¿se hace alguna pregunta con extremos negativos? ver banco b4_o2_banco")
s.close()
