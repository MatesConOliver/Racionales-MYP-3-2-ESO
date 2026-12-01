"""B3 · Obj.3 · atajos: ¿se acierta sin usar la figura dada? Respuesta = f(solo denominador / numerador objetivo). Uso: b3_o3_atajo.py <tipo>"""
import sys
from b3_o3_common import *
ti=int(sys.argv[1]); s=home(); abrir(s,ti); d=datos(s); a,b=d["frac"]
print("ENUNCIADO:",d["texto"][50:300])
atajo={0:("b (denominador)",b),1:("2·b",2*b),3:("2·b",2*b),2:("b·numerador objetivo",b*(d["obj"][0] if d["obj"] else 0)),4:("numerador objetivo",d["obj"][0] if d["obj"] else 0)}[ti]
print("atajo:",atajo)
piezas(s,atajo[1]); print("→",comprobar(s).replace("\n"," / ")[:200]); s.close()
