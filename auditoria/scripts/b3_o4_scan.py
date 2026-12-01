"""B3 · Obj.4 «Cambio de representación y unidad»: pantalla, Aprender ×N, ejemplo, 6 cargas de Practicar por tipo."""
from b3_o3_common import *
s=home(); obj2(s,3)
print(" | ".join(l for l in body(s).split("\n") if l.strip())); s.shot("o4_objetivo")
n=s.pg.get_by_role("button",name="Aprender",exact=True).count(); print("tipos:",n)
for i in range(n):
    tipo(s,i,"Aprender"); print(f"\n=== APRENDER {i}\n"," ".join(body(s).split())[:1100])
    d=s.pg.locator("details").first
    if d.count(): d.locator("summary").click(); print("  EJEMPLO:"," ".join(d.inner_text().split())[:450],"| svg",d.locator("svg").count())
    if i==0: s.shot("o4_aprender_0",full=True)
    s.click("Volver al objetivo",exact=False)
for i in range(n):
    print(f"\n=== PRACTICAR {i} (6 cargas)")
    for k in range(6):
        tipo(s,i,"Practicar"); t=txt(s); print("  ",t[t.find("Situación") if "Situación" in t else 0:][:330]); 
        if k==0: s.shot(f"o4_practicar_{i}",full=True)
        s.click("Volver al objetivo",exact=False)
        if k<5: reiniciar(s); obj2(s,3)
s.close()
