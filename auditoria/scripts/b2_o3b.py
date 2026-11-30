"""Bloque 2 · Objetivo 3, tipo 'Rectángulos en cuadrícula': enunciados, errores plausibles, pistas, representación."""
from b2_common import *
import json, collections
s = home(); objetivo(s, 2); tipo(s, 1, "Practicar")
st = enunciado(s); c, r = nums(st)[:2]; print(st, "| ¿dibujo?:", s.pg.locator("svg:visible, table:visible, canvas:visible").count())
ok = (c*(c+1)//2) * (r*(r+1)//2)
print("correcta", ok)
print(json.dumps(probar(s, [c*r, c*r + c + r, (c+1)*(r+1)], ok), ensure_ascii=False))
s.shot("o3t2_practica", full=True)
q = collections.Counter()
for _ in range(6):
    reiniciar(s); objetivo(s, 2); tipo(s, 1, "Practicar"); q[enunciado(s)[:95]] += 1
print(q)
s.close()
