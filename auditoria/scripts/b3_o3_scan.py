"""B3 · Obj.3 «Reconstruyo la unidad»: pantalla del objetivo y Aprender de cada tipo."""
from b3_common import *
s=home(); obj2(s,2)
t=body(s); print(" | ".join(l for l in t.split("\n") if l.strip())); s.shot("o3_objetivo")
n=s.pg.get_by_role("button",name="Aprender",exact=True).count(); print("tipos con Aprender:",n)
for i in range(n):
    tipo(s,i,"Aprender"); print(f"\n=== APRENDER tipo {i}\n"," ".join(body(s).split())[:1500]); s.shot(f"o3_aprender_{i}", full=True)
    s.click("Volver al objetivo", exact=False)
s.close()
