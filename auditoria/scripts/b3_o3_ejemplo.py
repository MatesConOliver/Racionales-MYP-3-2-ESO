"""B3 · Obj.3 · «Ver un ejemplo resuelto diferente» de cada tipo: contenido textual y figura (¿independiente de la pregunta? ¿pasos?)."""
from b3_o3_common import *
s=home(); obj2(s,2)
for i in range(5):
    tipo(s,i,"Aprender"); d=s.pg.locator("details").first; d.locator("summary").click()
    print(f"\n== tipo {i}:"," ".join(d.inner_text().split())[:520]); print("   svg:",d.locator("svg").count(),"| aria:",[x.get_attribute("aria-label") for x in d.locator("svg").all()])
    if i==1: d.screenshot(path="auditoria/capturas/b3/o3_ejemplo_superficie.png")
    s.click("Volver al objetivo",exact=False)
s.close()
