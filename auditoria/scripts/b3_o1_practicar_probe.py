"""B3 · Obj.1 · Practicar: banco de enunciados (N cargas) y sondeo de errores/pistas/solución. Uso: b3_o1_practicar_probe.py <tipo 0|1> <cargas>"""
import sys, re
from b3_common import *
which=int(sys.argv[1]); N=int(sys.argv[2])
def preg(s):
    t=body(s); i=t.find("1/1"); j=t.find("Número que falta"); 
    return " ".join(t[i+3:j].split()) if i>=0 and j>0 else t[:200].replace("\n"," ")
s=home()
vistos=[]
for k in range(N):
    reiniciar(s); obj2(s,0); tipo(s,which,"Practicar"); q=preg(s); vistos.append(q); print(k,q)
print("distintos:",len(set(vistos)),"de",N)
# sondeo detallado en la última carga
q=vistos[-1]; print("\nSONDEO:",q)
nums_=[int(x) for x in re.findall(r"\d+",q)]
print(nums_)
s.close()
