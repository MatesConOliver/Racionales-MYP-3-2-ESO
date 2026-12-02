"""B5 · Obj.1: Desafío completo acertando con respuestas calculadas por el auditor desde el enunciado visible; pantalla final y estado del objetivo."""
from b5_common import *
s=home(); obj4(s,0)
s.click("🎯 Desafío"); 
for k in range(4):
    print(f"\n--- pantalla {k}:"," ".join(body(s).split())[:350])
    if not s.pg.locator("input:visible").count(): break
    t,nums,op=opers(s); a,b=nums[0],nums[1]; ok=a+b if op=='+' else a-b
    print("   enunciado:",t,"-> respondo",fs(ok)); print("   resultado:",probar(s,fs(ok))[:200]); s.shot(f"o1_desafio_{k}")
    if s.pg.get_by_role("button",name="Continuar").count(): s.click("Continuar")
print("\nFINAL:"," ".join(body(s).split())[:700]); s.shot("o1_desafio_final",full=True)
print("botones:",s.btns())
s.click("Volver al objetivo",exact=False) if s.pg.get_by_role("button",name=re.compile("Volver al objetivo")).count() else None
print("\nOBJETIVO TRAS DESAFÍO:"," | ".join(l for l in body(s).split("\n") if l.strip())[:600])
s.close()
