"""Bloque 2 · Objetivo 4: Desafío completo y exploración 'Descubre el patrón de los saludos'."""
from b2_common import *
import math
s = home(); objetivo(s, 3); s.click("🎯 Desafío")
for q in range(4):
    b = body(s).split("\n")
    if "terminada" in b[0]: break
    t = b[1]; st = enunciado(s); print("Q", q + 1, t, b[2], "|", st)
    n = nums(st)
    answer(s, math.comb(n[0] + n[1], n[1]) if "Caminos" in t else n[-1] * (n[-1] - 1) // 2)
    print("   ->", limpio(tail(s), 3)); s.click("Continuar")
print(body(s)); s.click("Volver al objetivo"); print(body(s)[120:420])
s.click("Explorar"); print("##### EXPLORAR\n", body(s)); print(s.btns()[3:]); s.shot("o4_explorar", full=True); s.close()
