"""B4 · Obj.1: ejemplo resuelto de Aprender (8 cargas por tipo): ¿es trivial/independiente?"""
from b4_common import *
s=home()
for i in (0,1):
    for k in range(8):
        if k or i: reiniciar(s)
        obj3(s,0); tipo(s,i,"Aprender"); q=txt(s); q=q[q.find("Ver un ejemplo"):][:140]
        d=s.pg.locator("details").first; d.locator("summary").click(); print(i,k,"EJ:"," ".join(d.inner_text().split())[30:200])
s.close()
