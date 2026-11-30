"""Cierre B2 (B): Mi progreso y recomendación de Nova tras error, ayuda, acierto y objetivo conseguido; Nueva ronda (iPad)."""
from b2_common import *
import math
def homeinfo(s, et):
    s.click("Inicio"); b = s.text(); print(f"[{et}] HOME:", b[b.find("LABORATORIO"):][:650].replace("\n", " | "))
def prog(s, et):
    s.click("Inicio"); s.click("Mi progreso"); b = body(s); print(f"[{et}] PROGRESO:", b[:430].replace("\n", " | ")); s.click("Inicio")
s = home(); homeinfo(s, "inicial")
# error + pista + solución en Practicar (Obj 1, tipo 0)
objetivo(s, 0); tipo(s, 0, "Practicar"); st = enunciado(s); print("Q:", st)
answer(s, 999); hints(s); s.click("Ver solución"); s.click("Continuar")
prog(s, "tras error+ayuda"); homeinfo(s, "tras error+ayuda")
# Practicar correcto a la primera (tipo 1)
objetivo(s, 0); tipo(s, 1, "Practicar"); answer(s, leaves(s)["hojas"]); print("acierto:", limpio(tail(s), 3)); s.click("Continuar")
print(body(s)[:300].replace("\n", " | ")); prog(s, "tras acierto en Practicar"); homeinfo(s, "tras acierto en Practicar")
# Objetivo 4 completo por Desafío
objetivo(s, 3); s.click("🎯 Desafío")
for q in range(3):
    t = body(s).split("\n")[1]; st = enunciado(s); n = nums(st)
    answer(s, math.comb(n[0] + n[1], n[1]) if "Caminos" in t else n[-1] * (n[-1] - 1) // 2); s.click("Continuar")
print(body(s)[:250].replace("\n", " | "))
prog(s, "tras objetivo 4 conseguido"); homeinfo(s, "tras objetivo 4 conseguido")
s.click("Entrar"); print("ESPACIO1:", body(s)[:600].replace("\n", " | ")); s.shot("cierre_espacio_tras_obj4")
# Nueva ronda: variedad
s.pg.get_by_role("button", name="Abrir").nth(2).click(); res = []
for i in range(4):
    tipo(s, 0, "Practicar"); res.append(enunciado(s)); 
    answer(s, 1); s.pg.wait_for_timeout(100)
    hints(s); s.click("Ver solución"); s.click("Continuar"); s.click("Nueva ronda") if s.pg.get_by_role("button", name="Nueva ronda").count() else None
    s.pg.wait_for_timeout(200); res.append("→ tras Nueva ronda: " + enunciado(s)); s.click("Volver al objetivo")
print("\n".join(res)); s.close()
