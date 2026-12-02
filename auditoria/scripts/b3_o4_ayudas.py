"""B3 · Obj.4 · exploración asociada (¿existe?), formatos del decimal (coma/punto/fracción) y pistas+solución de cada tipo."""
import re
from b3_o3_common import *
s=home(); obj2(s,3); t=" | ".join(l for l in body(s).split("\n") if l.strip()); print("PANTALLA (final):",t[t.find("Exacto"):][:420]); print("Explorar:",s.pg.get_by_role("button",name="Explorar").count())
for _ in range(12):
    reiniciar(s); obj2(s,3); tipo(s,0,"Practicar"); t=txt(s)
    if "como decimal exacto" in t: break
print("\nT0b:",t[t.find("Expresa"):][:55]); m=re.search(r"Expresa (−|-)?(\d+) (\d+)",t); sg=-1 if m.group(1) else 1; v=sg*int(m.group(2))/int(m.group(3))
c=str(v).replace(".",","); p=str(v)
for r in [f"{m.group(2)}/{m.group(3)}",p.replace("-","−"),c.replace("-","")," "+c,c.replace(",",".")+"0",c if False else p.replace(".",","),p]:
    if s.pg.locator("#answer").is_disabled(): print("  (cerrado)"); break
    s.pg.locator("#answer").fill(r); s.click("Comprobar"); print(f"   «{r}» →",st(s)[:140])
for i in range(4):
    reiniciar(s); obj2(s,3); tipo(s,i,"Practicar"); prev=set(txt(s).split(". ")); out=[]
    for h in range(3):
        b=s.pg.get_by_role("button",name="Necesito una pista")
        if not b.count(): break
        b.first.click(); s.pg.wait_for_timeout(200); cur=txt(s).split(". "); out.append(" | ".join(c for c in cur if c not in prev)[:230]); prev=set(cur)
    print(f"\n== tipo {i} PISTAS:",*out,sep="\n   ")
    b=s.pg.get_by_role("button",name="Ver solución")
    if b.count(): b.click(); s.pg.wait_for_timeout(200); print("   SOLUCIÓN:",st(s)[:260] or txt(s)[-300:]); 
    if i==1: s.shot("o4_t1_solucion",full=True)
s.close()
