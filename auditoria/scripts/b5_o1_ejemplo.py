"""B5 · Obj.1: ejemplo resuelto de Aprender (captura), sin errores ni representación."""
from b5_common import *
s=home(); obj4(s,0)
for i in (0,1):
    tipo(s,i,"Aprender"); s.pg.locator("details summary").first.click(); s.pg.wait_for_timeout(200)
    print(i, s.pg.evaluate("()=>document.querySelector('details').innerHTML.replace(/<[^>]+>/g,' ').replace(/\\s+/g,' ')"))
    s.pg.locator("details").first.screenshot(path=os.path.join(lib.SHOTS,f"o1_ejemplo_{i}.png"))
    s.click("Volver al objetivo",exact=False)
# Aprender: feedback con error, y Comprobar vacío
tipo(s,0,"Aprender"); t,(a,b),op=opers(s); print("Aprender 0:",t,"->", probar(s,fs(a-b))[:200]); s.close()
