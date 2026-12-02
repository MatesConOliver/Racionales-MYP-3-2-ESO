"""B4 · Espacio 3: pantalla del espacio, objetivos y tipos; objetivo 1: pantalla + Aprender ×N + ejemplo."""
from b4_common import *
s=home()
s.pg.get_by_role("button", name="Entrar").nth(2).click(); s.pg.wait_for_timeout(250)
print("ESPACIO:"," | ".join(l for l in body(s).split("\n") if l.strip())); s.shot("espacio")
s.pg.get_by_role("button", name="Abrir").nth(0).click(); s.pg.wait_for_timeout(250)
print("\nOBJ1:"," | ".join(l for l in body(s).split("\n") if l.strip())); s.shot("o1_objetivo")
n=s.pg.get_by_role("button",name="Aprender",exact=True).count(); print("tipos:",n, "| Explorar:",s.pg.get_by_role("button",name="Explorar").count())
for i in range(n):
    tipo(s,i,"Aprender"); print(f"\n=== APRENDER {i}\n"," ".join(body(s).split())[:1200]); s.shot(f"o1_aprender_{i}",full=True)
    d=s.pg.locator("details").first
    if d.count(): d.locator("summary").click(); print("  EJEMPLO:"," ".join(d.inner_text().split())[:500],"| svg",d.locator("svg").count())
    s.click("Volver al objetivo",exact=False)
s.close()
