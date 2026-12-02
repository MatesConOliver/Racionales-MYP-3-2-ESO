"""B3 · Obj.1 · lección Simplificar + 'Ver un ejemplo resuelto diferente' (ambas lecciones) + qué pasa tras acertar."""
import re
from b3_common import *
s=home(); obj2(s,0); tipo(s,1,"Aprender")
t=body(s); i=t.find("Reiniciar ejemplo"); print("SIMPLIFICAR lección (cabecera):"," ".join(t[:t.find('Fracción de referencia')].split()))
print(" explorador inicial:"," ".join(t[t.find('Fracción de referencia'):t.find('Amplificar')].split())[:150])
print(" cola:"," ".join(t[i:].split())[:300])
s.pg.get_by_text("Ver un ejemplo resuelto diferente").first.click(); s.pg.wait_for_timeout(300)
t=body(s); print("\nEJEMPLO RESUELTO:"," ".join(t[t.find('Ver un ejemplo'):].split())[:700]); s.shot("o1_ejemplo_resuelto")
print("ERR",s.errors); s.close()
