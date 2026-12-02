"""B3 · Obj.1 · Practicar: feedback ante errores típicos, pistas y solución (amplificar y simplificar)."""
import re, math
from b3_common import *
def fb(s):
    t=body(s); i=t.find("Número que falta") if "Número que falta" in t else t.find("Tu respuesta")
    return " ".join(l for l in t[i:].split("\n") if l.strip() not in RUIDO and l.strip() and not l.startswith("Volver"))[:230]
def enter(s,which,n=0):
    reiniciar(s); obj2(s,0); tipo(s,which,"Practicar")
    t=body(s); i=t.find("1/1"); return [int(x) for x in re.findall(r"\d+",t[i+3:t.find("Tu respuesta") if which else t.find("Número que falta")])]
s=home()
# AMPLIFICAR
nums_=enter(s,0); t=body(s); den = "denominador" in t; a,b,c=nums_[-3:] if len(nums_)>=3 else (0,0,0)
print("AMPLIFICAR",t[t.find("Completa"):t.find("Número")].replace("\n"," "),nums_)
# a/b = c/□ (den) -> k=c/a, resp b*k ; a/b=□/d (num) -> k=d/b, resp a*k
if den: a,b,c=nums_; k=c//a; ok=b*k; adit=b+(c-a); mal=[("aditivo",adit),("solo copia numerador c",c),("fracción completa",f"{c}/{ok}")]
else:  a,b,d=nums_; k=d//b; ok=a*k; adit=a+(d-b); mal=[("aditivo",adit),("copia denominador",d),("fracción completa",f"{ok}/{d}")]
print(" correcta esperada",ok)
for n,v in mal: answer(s,v); print(f" err {n} ({v}) ->",fb(s))
print(" pistas:",[x[:200] for x in hints(s,4,"Necesito una pista","Número que falta")])
if s.pg.get_by_role("button",name="Ver solución").count(): s.click("Ver solución"); print(" solución:",fb(s)); 

# SIMPLIFICAR
nums_=enter(s,1); n,d=nums_[-2:]; g=math.gcd(n,d); r=(n//g,d//g); print("\nSIMPLIFICAR",n,d,"->",r)
g2=[x for x in range(2,g) if g%x==0]
mal=[("sin simplificar",f"{n}/{d}"),("decimal",str(round(n/d,3))),("valor distinto",f"{r[0]+1}/{r[1]}")]
if g2: mal.insert(0,("incompleta",f"{n//g2[0]}/{d//g2[0]}"))
for nm,v in mal: answer(s,v); print(f" err {nm} ({v}) ->",fb(s))
print(" pistas:",[x[:200] for x in hints(s,4,"Necesito una pista","Tu respuesta")])
answer(s,f"{r[0]}/{r[1]}"); print(" correcta ->",fb(s))
print("ERR",s.errors); s.close()
