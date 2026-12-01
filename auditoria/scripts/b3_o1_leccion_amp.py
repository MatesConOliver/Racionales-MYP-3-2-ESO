"""B3 · Obj.1 · lección 'Amplificar fracciones': pregunta final, errores típicos (aditivo), pistas, solución, 'ver ejemplo diferente'."""
from b3_common import *
import re
def preg(s):
    t=body(s); i=t.rfind("Completa"); seg=t[i:t.find("Número que falta")] if i>=0 else t[-300:]
    return " ".join(seg.split())
def estado(s):
    t=body(s); i=t.find("Número que falta"); return " ".join(t[i:].split())[:420]
s=home(); obj2(s,0); tipo(s,0,"Aprender")
for rep in range(3):
    reiniciar(s); obj2(s,0); tipo(s,0,"Aprender")
    q=preg(s); print("\n== carga",rep,":",q)
    m=re.findall(r"□|\d+",q); print(" tokens:",m)
    a,b,c,d=m[0],m[1],m[2],m[3] if len(m)>3 else (None,)*4
    # error aditivo y fracción completa
    if rep==0:
        for val in ["7","1/2","4/8","abc"]:
            answer(s,val); print(" err",val,"->",estado(s)[:200])
    elif rep==1:
        # aditivo: sumar la misma diferencia
        if m[1]!="□": 
            val=str(int(m[0])+(int(m[3])-int(m[1]))) 
        else: val="999"
        answer(s,val); print(" aditivo",val,"->",estado(s)[:200])
    h=hints(s,4,"Necesito una pista","Número que falta") if s.pg.get_by_role("button",name="Necesito una pista").count() else []
    print(" pistas:",[x[:150] for x in h]); print(" botones:",s.btns()[-6:])
s.shot("o1_leccion_amp_pregunta")
s.close()
