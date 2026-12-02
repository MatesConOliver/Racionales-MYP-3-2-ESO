"""Cierre B2 (A): final de exploración 'saludos', Mi progreso, recomendaciones de Nova y Nueva ronda (iPad)."""
from b2_common import *
import math
s = home(); print("HOME inicial:", body(s)[:500].replace("\n"," | "))
print("btns home:", s.btns()[:12])
# 1) exploración completa, con error en la regla general
objetivo(s, 3); s.click("Explorar")
n = nums(enunciado(s))[0]; answer(s, n*(n-1)//2); s.click("Continuar")
n2 = nums(enunciado(s))[0]; answer(s, n2); s.click("Continuar")
opcion(s, "n²"); s.click("Comprobar"); print("P3 n²:", limpio(tail(s), 5)); print(s.btns()[3:])
opcion(s, "n(n−1)"); s.click("Comprobar"); print("P3 n(n-1):", limpio(tail(s), 5)); print(s.btns()[3:])
print("pistas:", [limpio(h, 2) for h in hints(s, marker="Elige una respuesta")])
opcion(s, "n(n−1)/2"); s.click("Comprobar"); print("P3 correcta:", limpio(tail(s), 5)); print(s.btns()[3:])
s.shot("cierre_expl_p3")
try: s.click("Continuar")
except Exception as e: print("sin Continuar", e)
print("FIN EXPLORACIÓN:\n", body(s)); print(s.btns()[3:]); s.shot("cierre_expl_fin", full=True)
# 2) progreso tras explorar
s.click("Inicio"); print("HOME tras explorar:", [l for l in body(s).split("\n") if l][:14])
for b in s.btns():
    if "progreso" in b.lower(): s.click(b); break
print("PROGRESO:\n", body(s)[:900]); s.shot("cierre_progreso_1")
s.close()
