"""B3 · Obj.4 · Desafío: recorrido representativo respondiendo bien (calculado por el auditor) + cierre; añade 1 error de formato."""
import re
from fractions import Fraction as Fr
from b3_o3_common import *
s=home(); obj2(s,3); s.click("🎯 Desafío")
def fr(x): return f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
for i in range(6):
    t=txt(s); print(f"\n[{i}]",t[t.find("Desafío"):][:230]); 
    if m:=re.search(r"Expresa (-?[\d,]+) como fracción",t): a=fr(Fr(m.group(1).replace(",",".")))
    elif m:=re.search(r"Expresa (−|-)?(\d+) (\d+) como decimal",t): a=str((-1 if m.group(1) else 1)*int(m.group(2))/int(m.group(3))).replace(".",",")
    elif m:=re.search(r"Expresa (-?\d+) como decimal",t): a=m.group(1)
    elif m:=re.search(r"dura (\d+) s",t): a=fr(Fr(int(m.group(1)),60))
    elif m:=re.search(r"Expresa ([\d,]+) % como",t): a=fr(Fr(m.group(1).replace(",","."))/100)
    elif m:=re.search(r"Al dividir 1 entre (\d+), ¿es ([\d,]+)",t):
        d=int(m.group(1)); ex=d in (2,4,5,8,10,20,25)
        for lab in s.pg.locator("label").all():
            if ("Sí" in lab.inner_text())==ex and ("No" in lab.inner_text())!=ex: lab.click(); break
        a=None
    else: print("  sin patrón"); break
    if a is not None: s.pg.locator("#answer").fill(a); print("  respuesta:",a)
    s.click("Comprobar"); print("  ->",st(s)[:140])
    if s.pg.get_by_role("button",name="Continuar").count(): s.click("Continuar")
    else: break
print("\nFINAL:",txt(s)[:600]); s.shot("o4_desafio_fin"); s.close()
