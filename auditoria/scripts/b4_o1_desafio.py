"""B4 · Obj.1: atajo de Colocar (escribir la fracción dada sin tocar la recta) y Desafío completo con un fallo deliberado."""
from b4_common import *
import re
from fractions import Fraction as F
JS="()=>{const v=document.querySelector('svg.diagram');const c=v&&v.querySelector('circle');return v?{aria:v.getAttribute('aria-label'),cx:c?+c.getAttribute('cx'):null}:null}"
fr=lambda x:f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
def responder(wrong=False):
    t=txt(s); m=re.search(r"Coloca P en (−?\d+) (\d+) \.",t) or re.search(r"Coloca P en (−?\d+)\.",t)
    if m:
        g=m.groups(); a=F(int(g[0].replace("−","-")),int(g[1]) if len(g)>1 else 1); box=s.pg.get_by_label("Posición",exact=True); kind="Colocar"
    else:
        d=s.pg.evaluate(JS); sub=int(re.search(r"subdivisiones de (\d+)",d["aria"]).group(1)); a=F(round((d["cx"]-180)/75*sub),sub); box=s.pg.locator("input:visible").first; kind="Leer"
    print(f" {kind}: respuesta correcta {fr(a)}; segunda comprobación ->",end=" ")
    if wrong: box.fill(fr(-a if a else F(1,2))); s.click("Comprobar"); print("fallo (un solo intento en Desafío):",st(s) or txt(s)[-150:]); return
    box.fill(fr(a)); s.click("Comprobar"); print("acierto:",(st(s) or txt(s)[-150:]).replace("\n"," ")[:160])
s=home(); obj3(s,0); s.click("🎯 Desafío"); print("\n## Desafío")
for q in range(4):
    print(f"-- pantalla {q}:",txt(s)[:260]); s.shot(f"o1_desafio_{q}")
    if "Comprobar" not in txt(s): break
    responder(wrong=(q==0))
    cont=s.pg.get_by_role("button",name="Continuar",exact=False)
    if cont.count(): cont.first.click(); s.pg.wait_for_timeout(250)
print("== FIN:",txt(s)[:600]); s.shot("o1_desafio_fin")
s.close()
