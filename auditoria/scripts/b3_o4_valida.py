"""B3 · Obj.4 · validación: respuestas equivalentes/formatos/errores típicos por tipo (0 decimal, 1 conversión, 2 %, 3 exacto)."""
import re,sys
from fractions import Fraction as Fr
from b3_o3_common import *
def campo(s): return s.pg.locator("#answer")
def prueba(s,r):
    campo(s).fill(r); s.click("Comprobar"); s.pg.wait_for_timeout(150); m=st(s); return m
def cargar(s,i,pat=None):
    for _ in range(12):
        reiniciar(s); obj2(s,3); tipo(s,i,"Practicar"); t=txt(s)
        if pat is None or re.search(pat,t): return t
def ops(s,t,lista):
    for r in lista:
        if campo(s).is_disabled(): print("   (ejercicio cerrado)"); return
        m=prueba(s,r); print(f"   «{r}» → {m[:170]}")
s=home()
t=cargar(s,0,r"Expresa -?[\d,]+ como fracción"); print("T0:",t[t.find("Expresa"):][:60])
v=Fr(re.search(r"Expresa (-?[\d,]+) como",t).group(1).replace(",",".")); print("  valor",v)
n,d=v.numerator,v.denominator
ops(s,t,[f"{d}/{n}" if n else "0",f"{n+d}/{d}",f"{n*2}/{d*2}",str(float(v)).replace(".",","),f"{n}/{d}"])
t=cargar(s,0,r"como decimal exacto"); print("\nT0b:",t[t.find("Expresa"):][:60]); 
m=re.search(r"Expresa (-?\d+)(?: (\d+))? como",t); print("  texto parseado",m.groups() if m else None)
t=cargar(s,1); print("\nT1:",t[t.find("Un registro"):][:90]); 
sec=int(re.search(r"dura (\d+) s",t).group(1)); f=Fr(sec,60)
ops(s,t,[f"{sec*60}",f"{f.denominator}/{f.numerator}",str(round(float(f),2)).replace(".",","),f"{sec}/60",f"{f.numerator}/{f.denominator}"])
t=cargar(s,2); print("\nT2:",t[t.find("Expresa"):][:60]); p=int(re.search(r"(\d+) %",t).group(1)); f=Fr(p,100)
ops(s,t,[f"1/{p}",f"{p}%",str(float(f)).replace(".",","),f"{p}/100",f"{f.numerator}/{f.denominator}"])
t=cargar(s,3); print("\nT3:",t[t.find("Al dividir"):][:70]); 
for k in range(2):
    r=s.pg.locator("input[type=radio]").nth(k)
    if r.is_disabled(): break
    r.check(force=True); s.click("Comprobar"); print(f"   radio {k} →",st(s)[:170])
s.close()
