"""B3 · Obj.2 'Entiendo qué representa una fracción': pantalla del objetivo y primer vistazo a cada tipo (Aprender / Practicar)."""
from b3_common import *
s=home(); obj2(s,1)
t=body(s); print(" | ".join(l for l in t.split("\n") if l.strip())); s.shot("o2_objetivo")
n=s.pg.get_by_role("button",name="Aprender",exact=True).count(); print("tipos con Aprender:",n)
for i in range(n):
    tipo(s,i,"Aprender"); print(f"\n=== APRENDER tipo {i}\n"," ".join(body(s).split())[:1500]); s.shot(f"o2_aprender_{i}", full=True)
    s.click("Volver al objetivo", exact=False)
s.close()
