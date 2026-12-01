"""B3 · Obj.3 · tipos de longitud (0 y 2): errores plausibles, pistas y construcción correcta. Uso: b3_o3_longitud.py <tipo 0|2>"""
import sys
from b3_o3_common import *
ti=int(sys.argv[1]); s=home(); abrir(s,ti); d=datos(s); a,b=d["frac"]; n=d["n"]
print("ENUNCIADO:",d["texto"][50:330]); per=n//a; U=per*b
if ti==0: target=U; errs=[("la figura dada",n),("una pieza de menos",U-1),("una pieza de más",U+1),("solo 1/b",per),("n + (b−a) (aditivo)",n+b-a),("denominador",b)]
else:
    c,e=d["obj"]; target=U*c//e if (U*c)%e==0 else None
    errs=[("la figura dada",n),("la unidad (sin aplicar c/e)",U),("n·c/e (aplica c/e a la figura dada)",n*c//e),("una pieza de menos",target-1),("una pieza de más",target+1),("c piezas (numerador)",c)]
print(f"[auditor] {a}/{b}, {n} segmentos → 1/{b}={per}; unidad={U}; resultado esperado={target}" + (f" (c/e={d['obj']})" if ti==2 else ""))
for lbl,k in errs:
    if 1<=k<=30 and k!=target: piezas(s,k); print(f"  {lbl:38} ({k}) →",comprobar(s).replace("\n"," / ")[:230])
for i in range(3):
    if s.pg.get_by_role("button",name="Necesito una pista").count()==0: break
    a=txt(s); s.click("Necesito una pista"); z=txt(s); k=0
    while k<min(len(a),len(z)) and a[k]==z[k]: k+=1
    print(f"PISTA{i+1}:",z[k:k+260].replace(" Comprobar","").strip())
if s.pg.get_by_role("button",name="Ver solución").count(): s.click("Ver solución"); print("SOLUCIÓN:",st(s)[:400]); 
s.shot(f"o3_t{ti}_solucion",full=True); s.close()
