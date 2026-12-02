"""B4 · Obj.2 «Comparar» y «Ordenar racionales»: errores, pistas, solución y atajos."""
from b4_common import *
import re
s=home()
def ops(): return [x.strip() for x in s.pg.locator("main button, [role=radio], label").all_inner_texts() if x.strip()]
for i,nom in((0,"COMPARAR"),(2,"ORDENAR")):
    print("###",nom)
    for k in range(3):
        reiniciar(s); obj3(s,1); tipo(s,i,"Practicar"); print(" enunciado:",txt(s)[:260])
        opts=s.pg.locator("input[type=radio], [role=radio]").count(); print("  opciones radio:",opts)
        if k==0:
            for h in range(2): s.click("Necesito una pista",exact=False); print(f"  pista {h+1}:",txt(s)[-200:])
            s.click("Ver solución",exact=False); print("  solución:",txt(s)[-330:]); continue
        labs=s.pg.locator("main label").all_inner_texts() or s.pg.locator("main [role=radio]").all_inner_texts()
        print("  etiquetas:",[l.replace("\n"," ") for l in labs])
        if labs:
            s.pg.locator("main label, main [role=radio]").nth(k-1).click(); s.click("Comprobar"); print("  tras elegir",k-1,":",(st(s) or txt(s)[-200:])[:200])
s.close()
