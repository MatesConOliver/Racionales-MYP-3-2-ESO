"""B5 · Espacio 4: lista objetivos/familias; objetivo 1: pantalla, botones y Aprender."""
from b5_common import *
s=home()
s.pg.get_by_role("button", name="Entrar").nth(3).click(); s.pg.wait_for_timeout(250)
print(" | ".join(l for l in body(s).split("\n") if l.strip())[:1500]); s.shot("espacio4")
for n in range(4):
    reiniciar(s); obj4(s,n)
    print(f"\n--- OBJ {n}:"," | ".join(l for l in body(s).split("\n") if l.strip())[:900])
    print("  Aprender:",s.pg.get_by_role("button",name="Aprender",exact=True).count(),"Explorar:",s.pg.get_by_role("button",name="Explorar").count())
s.close()
