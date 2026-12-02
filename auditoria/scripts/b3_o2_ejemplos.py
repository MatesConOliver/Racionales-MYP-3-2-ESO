"""B3 · Obj.2 · Aprender: texto del 'ejemplo resuelto diferente' de cada tipo y contenido tras acertar la microlección."""
from b3_common import *
s=home(); obj2(s,1)
for i in range(3):
    tipo(s,i,"Aprender")
    s.pg.get_by_text("Ver un ejemplo resuelto diferente").first.click()
    print(f"\n== tipo {i} EJEMPLO:"," ".join(s.pg.locator("details").first.inner_text().split())[:700])
    print("   svg/img en pantalla:",s.pg.locator("svg:visible, canvas:visible").count())
    s.click("Volver al objetivo",exact=False)
s.close()
