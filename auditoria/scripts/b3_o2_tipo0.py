"""B3 · Obj.2 · tipo 0 'Significados': variante 'Reduces…' y 'Tomas…', opciones, errores, pistas, solución."""
import sys
from b3_common import *
s=home(); want=sys.argv[1] if len(sys.argv)>1 else "Reduces"
for k in range(14):
    reiniciar(s); obj2(s,1); tipo(s,0,"Practicar")
    if want in body(s): break
print(" ".join(body(s).split())[:900]); s.shot(f"o2_t0_{want}",full=True)
def st(): return " || ".join(x for x in s.pg.locator("[role=status]").all_inner_texts() if x.strip())[:400]
opts=[o.strip() for o in s.pg.locator("label, [role=radio]").all_inner_texts() if o.strip()]; print("opciones:",opts)
for o in opts:
    s.pg.get_by_text(o,exact=True).first.click(); s.click("Comprobar"); print("»",o,"→",st()); 
    if "Correct" in st() or "Muy bien" in st() or "¡" in st(): break
s.close()
