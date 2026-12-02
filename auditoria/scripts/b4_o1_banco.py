"""B4 · Obj.1: banco de Practicar (12 cargas por tipo). Leer: valor de P deducido de la posición (fracción n/sub). Colocar: fracción pedida y subdivisión."""
from b4_common import *
import re,sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 12
JS="""()=>{const v=[...document.querySelectorAll('svg.diagram')][0];if(!v)return null;
const c=v.querySelector('circle');const lab=[...v.querySelectorAll('text')].map(t=>t.textContent).join(',');
return {aria:v.getAttribute('aria-label'),cx:c?+c.getAttribute('cx'):null,lab}}"""
s=home()
TIPOS=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [0,1]
for i in TIPOS:
    print(f"=== tipo {i}")
    for k in range(N):
        if k or i!=TIPOS[0]: reiniciar(s)
        obj3(s,0); tipo(s,i,"Practicar"); d=s.pg.evaluate(JS); t=txt(s)
        q=t[t.find("1/1")+3:t.find("Tu respuesta") if "Tu respuesta" in t else t.find("−")][:120]
        sub=int(re.search(r"subdivisiones de (\d+)",d["aria"]).group(1)); rng=re.search(r"de (−?\d+) a (−?\d+)",d["aria"]).groups()
        if d["cx"] is not None:
            num=round((d["cx"]-180)/75*sub); print(f"  {k}: rango {rng} sub {sub} P={num}/{sub} | ejes {d['lab']}")
        else: print(f"  {k}: rango {rng} sub {sub} | {q.strip()}")
s.close()
