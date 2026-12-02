"""Bloque 2 · Objetivo 3: Desafío completo con respuestas calculadas por el auditor."""
from b2_common import *
s = home(); objetivo(s, 2); s.click("🎯 Desafío")
for q in range(4):
    b = body(s).split("\n")
    if "Desafío terminado" in b[0] or "terminada" in b[0]: break
    t = b[1]; st = enunciado(s); print("Q", q + 1, t, b[2], "|", st)
    if "Divisores" in t:
        n = nums(st)[0]; s.pg.locator("#answer").fill(" ".join(str(d) for d in range(1, n + 1) if n % d == 0)); s.click("Comprobar")
    else:
        c, r = nums(st)[:2]; answer(s, (c*(c+1)//2) * (r*(r+1)//2))
    print("   ->", limpio(tail(s, "Lista de divisores" if "Divisores" in t else "Tu respuesta"), 3)); s.click("Continuar")
print(body(s)); s.click("Volver al objetivo"); print(body(s)[110:520]); s.close()
