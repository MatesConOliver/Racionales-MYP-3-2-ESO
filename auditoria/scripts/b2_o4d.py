"""Bloque 2 · Objetivo 4: exploración 'saludos' (3 preguntas conectadas)."""
from b2_common import *
s = home(); objetivo(s, 3); s.click("Explorar")
n = nums(enunciado(s))[0]; answer(s, n * (n - 1) // 2); s.click("Continuar")
print("P2:", body(s).split("\n")[1:6]); n2 = nums(enunciado(s))[0]
answer(s, n2); print(" ->", limpio(tail(s), 4)); s.click("Continuar")
print("P3:", body(s).split("\n")[1:7]); s.shot("o4_explorar_p3")
n3 = nums(enunciado(s)); print(n3)
answer(s, n3[-1] * (n3[-1] - 1) // 2); print(" ->", limpio(tail(s), 5)); s.click("Continuar")
print("FIN:", body(s)[:500]); s.close()
