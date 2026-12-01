"""B5 · Obj.1: qué errores de suma/resta de fracciones detecta el feedback específico (mensajes reales)."""
from b5_common import *
s=home(); obj4(s,0)
for i,nom in ((0,"Sumar"),(1,"Restar")):
    for rep in range(2):
        reiniciar(s); obj4(s,0); tipo(s,i,"Practicar"); t,(a,b),op=opers(s); ok=a+b if op=='+' else a-b
        n=(a.numerator*1,a.denominator); 
        sgn=1 if op=='+' else -1
        casos={"suma num. y suma den. (con signos)":f"{a.numerator+sgn*b.numerator}/{a.denominator+b.denominator}",
               "num. con signos / den. común=mcm solo en den. (amplifica solo den.)":f"{a.numerator+sgn*b.numerator}/{a.denominator*b.denominator}",
               "da el resultado como a+|b| (sin signos)":fs(abs(a)+abs(b)),
               "resta num. y resta den.":f"{a.numerator-b.numerator}/{abs(a.denominator-b.denominator) or 1}"}
        print(f"\n{nom} {t} (correcto {ok})")
        for k,v in casos.items():
            if Fr(v)==ok: print("  (omitido, coincide con correcta):",k); continue
            print(f"  {k}: {v} ->",probar(s,v)[:120])
s.close()
