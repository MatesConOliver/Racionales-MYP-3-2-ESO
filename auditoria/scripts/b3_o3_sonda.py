"""Sonda: estado de las casillas y comportamiento del contador al pintar (tipo 1)."""
from b3_o3_common import *
s=home(); abrir(s,1); d=datos(s); print(d["frac"],d["n"],d["obj"])
b=s.pg.get_by_label("Casilla 1",exact=True); print("antes:",b.evaluate("e=>e.outerHTML")[:300])
pintar(s,[1,2,3]); print("después:",b.evaluate("e=>e.outerHTML")[:300]); print("piezas:",s.pg.get_by_label("Número de piezas",exact=True).input_value(), "|", s.pg.get_by_label("Construir piezas",exact=True).input_value())
print(s.pg.locator("svg[role=img]").first.get_attribute("aria-label"))
s.shot("o3_t1_pintando",full=True)
piezas(s,5); print("tras fijar 5: casillas pintadas?",[s.pg.get_by_label(f"Casilla {i}",exact=True).get_attribute("class") for i in range(1,7)])
s.close()
