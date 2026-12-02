"""Bloque 2 · Objetivo 4 'Cuento caminos y descubro patrones': prácticas con errores plausibles."""
from b2_common import *
import json, math, collections
s = home(); objetivo(s, 3)
tipo(s, 0, "Practicar"); st = enunciado(s); r, u = nums(st)[:2]; print(st)
ok = math.comb(r + u, u); print("correcta", ok)
print(json.dumps(probar(s, [r + u, r * u, (r + 1) * (u + 1)], ok), ensure_ascii=False)); s.shot("o4t1_practica", full=True)
s.click("Volver al objetivo")
tipo(s, 1, "Practicar"); st = enunciado(s); n = nums(st)[-1]; print(st)
ok = n * (n - 1) // 2; print("correcta", ok)
print(json.dumps(probar(s, [n * (n - 1), n * n, ok - 1], ok), ensure_ascii=False)); s.shot("o4t2_practica", full=True)
q = collections.Counter()
for _ in range(6):
    reiniciar(s); objetivo(s, 3); tipo(s, 1, "Practicar"); q[enunciado(s)[-110:]] += 1
print(q); s.close()
