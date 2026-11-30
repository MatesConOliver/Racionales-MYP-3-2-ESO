"""Bloque 2 · Objetivo 2 'Cuento sin repetir'."""
from b2_common import *
import json, math
s = home(); objetivo(s, 1)
tipo(s, 0, "Practicar"); st = enunciado(s); L, n = nums(st)[:2]
print(st, json.dumps(probar(s, [n**L, math.comb(n, L), n*L], math.perm(n, L)), ensure_ascii=False)); s.click("Volver al objetivo")
tipo(s, 1, "Practicar"); n = nums(enunciado(s))[0]
print(json.dumps(probar(s, [n*(n-1), n*n, n], n*(n-1)//2), ensure_ascii=False)); s.click("Volver al objetivo")
tipo(s, 2, "Practicar"); n = nums(enunciado(s))[0]
print(json.dumps(probar(s, [n*(n-1)//2, n*n, 2*n], n*(n-1)), ensure_ascii=False)); s.close()
