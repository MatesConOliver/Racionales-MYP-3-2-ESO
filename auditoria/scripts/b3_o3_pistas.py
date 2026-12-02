"""B3 · Obj.3 · pistas reales de los tipos 1, 3 y 4 (método diff de texto; sin respuesta previa)."""
from b3_o3_common import *
s=home(); obj2(s,2)
for i in (1,3,4):
    tipo(s,i,"Practicar"); prev=set(txt(s).split(". ")); out=[]
    for h in range(3):
        b=s.pg.get_by_role("button",name="Necesito una pista")
        if not b.count(): break
        b.first.click(); s.pg.wait_for_timeout(200); cur=txt(s).split(". "); out.append([c for c in cur if c not in prev][:3]); prev=set(cur)
    print(f"\n== tipo {i}:"); [print("  pista",k+1,"→"," | ".join(o)[:330]) for k,o in enumerate(out)]
    print("   ver solución:",s.pg.get_by_role("button",name="Ver solución").count())
    s.click("Volver al objetivo",exact=False)
s.close()
