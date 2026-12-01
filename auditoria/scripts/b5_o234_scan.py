"""B5 · Obj.2-4: Aprender (1 por tipo, con ejemplo) y 3 cargas de Practicar por tipo; botones extra (p.ej. Repasar equivalentes)."""
from b5_common import *
s=home(); import sys; OBJS=[int(x) for x in sys.argv[1:]] or [1,2,3]
for o in OBJS:
    reiniciar(s)
    obj4(s,o); n=s.pg.get_by_role("button",name="Aprender",exact=True).count(); print(f"\n######## OBJ {o} ({n} tipos)")
    for i in range(n):
        tipo(s,i,"Aprender"); print(f"\n== APRENDER {i}:"," ".join(body(s).split())[:500])
        d=s.pg.locator("details").first
        if d.count(): d.locator("summary").click(); print("  EJEMPLO:"," ".join(d.inner_text().split())[:300])
        s.click("Volver al objetivo",exact=False)
        for k in range(3):
            if k: reiniciar(s); obj4(s,o)
            tipo(s,i,"Practicar"); print(f"  P{k}:"," ".join(body(s).split())[:420])
            if k==0: s.shot(f"o{o+1}_t{i}",full=True); print("   botones:",[b for b in s.btns() if b not in ('🇬🇧 English','⌂ Inicio','⚙️ Ajustes','−','/','.',',')])
            if k<2: s.click("Volver al objetivo",exact=False)
        s.click("Volver al objetivo",exact=False)
s.close()
