"""B3 · Obj.2 · tipos 1 y 2: errores plausibles de alumno (generados desde los números del enunciado) y feedback literal."""
import re
from b3_common import *
s=home()
def st(): return " || ".join(x for x in s.pg.locator("[role=status]").all_inner_texts() if x.strip())[:300]
def run(which, mk):
    reiniciar(s); obj2(s,1); tipo(s,which,"Practicar")
    t=" ".join(body(s).split()); print("\n##",t[60:240])
    for e,why in mk(t):
        # un intento por carga para que no se mezclen estados
        answer(s,e); print(f"  {e!r:10} ({why}) →",st())
def t1(t):
    m=re.search(r"colorean (\d+) de (\d+)",t)
    if m: a,b=map(int,m.groups()); return [(f"{b}/{a}","invertida"),(f"{a}/{b-a}","partes/partes sin colorear"),(f"{a}","solo numerador"),(f"{b}","solo denominador"),("0,5","decimal ajeno"),(f"{a} de {b}","texto")]
    return []
def t2(t):
    m=re.search(r"mide (\d+) (?:m|km)\. Ahora la unidad de referencia mide (\d+)",t)
    a,b=map(int,m.groups()); return [(f"{b}/{a}","invertida"),(f"{a-b}","resta"),(f"{a*b}","producto"),(f"{a}","repite el dato"),(f"{a}/{b}","fracción sin simplificar (=correcta)")]
run(1,t1); run(2,t2); s.close()
