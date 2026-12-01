"""B3 · Obj.1 · 'Explora: la misma cantidad' (Abrir explorador): preguntas, visuales, pistas, errores, resumen final."""
from b3_common import *
s=home(); obj2(s,0); s.click("Abrir explorador")
for i in range(6):
    t=body(s); print(f"\\n[{i}]"," ".join(t.split())[:700]); s.shot(f"o1_explora_{i}")
    print("  btns:",[b for b in s.btns() if b not in ("🇬🇧 English","⌂ Inicio","⚙️ Ajustes","−","/",".",",")])
    if s.pg.get_by_role("button",name="Continuar").count(): s.click("Continuar"); continue
    break
s.close()
