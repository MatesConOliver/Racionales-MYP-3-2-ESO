"""B3 · Obj.3 · tipos de superficie (1,3,4): errores plausibles y construcciones correctas distintas. Uso: b3_o3_superficie.py <tipo> <modo: err|ok_col|ok_hueco|ok_prefijo>"""
import sys
from b3_o3_common import *
tipo_i=int(sys.argv[1]); modo=sys.argv[2]
s=home(); abrir(s,tipo_i); d=datos(s); a,b=d["frac"]; n=d["n"]
print("ENUNCIADO:",d["texto"][50:330])
if tipo_i==4: c,e=d["obj"]; U=n//a*b; target=n//a*c//1 if (n//a*c)%1==0 else None; target=(n//a)*c  # una parte 1/b -> n/a casillas por (1/b); objetivo c/e de la unidad
else: U=n//a*b if tipo_i!=3 else n//a*b
if tipo_i==4:
    per=n//a            # casillas por 1/b
    unidad=per*b; target=unidad*c//e if (unidad*c)%e==0 else None
else:
    per=n//a; target=per*b
print(f"[auditor] fracción {a}/{b}, {n} casillas → 1/{b}={per} casillas; resultado esperado={target}")
col=[i for k in range(10) for i in (k+1,k+11,k+21)]            # columna a columna
hueco=[1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30]  # tablero ajedrezado (casillas aisladas)
def ens(lbl,cells):
    limpiar(s); pintar(s,cells); r=comprobar(s); print(f"  {lbl:34} ({len(cells)} casillas) →",r.replace("\n"," / ")[:260])
if modo=="err":
    for lbl,k in [("la figura dada",n),("una casilla de menos",target-1),("una casilla de más",target+1),("solo 1/b (parte unitaria)",per),("n + (b−a) (aditivo)",n+(b-a)*1),("b casillas (denominador)",b)]:
        if 1<=k<=30 and k!=target: ens(lbl,list(range(1,k+1)))
elif modo=="ok_col": ens("correcta, columna a columna",col[:target]); print(st(s)[:200]); print(txt(s)[-420:])
elif modo=="ok_hueco": ens("correcta, casillas aisladas (ajedrez)",hueco[:target])
else: ens("correcta, prefijo en filas",list(range(1,target+1))); print(txt(s)[-420:])
s.shot(f"o3_t{tipo_i}_{modo}",full=True); s.close()
