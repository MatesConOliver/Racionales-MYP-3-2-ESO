"""B3 · Obj.2 · Practicar: banco de enunciados (N cargas por tipo). Uso: b3_o2_banco.py <tipo 0-2> <cargas>"""
import sys
from b3_common import *
which=int(sys.argv[1]); N=int(sys.argv[2])
def preg(s):
    L=[l for l in body(s).split("\n") if l.strip()]
    for i,l in enumerate(L):
        if "· Situación" in l or "· Dato" in l or "· Contexto" in l or "· Fuente" in l: return " ".join(L[i:i+4])
    return " ".join(L[:8])
s=home(); v=[]
for k in range(N):
    reiniciar(s); obj2(s,1); tipo(s,which,"Practicar"); q=preg(s); v.append(q); print(k,q[:260])
print("distintos:",len(set(v)),"de",N)
s.close()
