"""Bloque 2 · Objetivo 1 'Organizo las posibilidades'. Uso: .venv/bin/python auditoria/scripts/b2_o1.py"""
from b2_common import *
import json
s = home(); objetivo(s, 0)
# Tipo 2 (árbol con restricciones): errores plausibles -> B2-02
tipo(s, 1, "Practicar"); r = leaves(s); f = r["hojas"]; pc = r["porColumna"]
ignora = f + r["tachadas"] * (f // (pc[2] - r["tachadas"]))
print("T2", r, json.dumps(probar(s, [ignora, f + 1], f), ensure_ascii=False))
s.click("Volver al objetivo")
# Tipo 3 (tabla o árbol): 8 cargas para ver plantillas -> B2-04
import collections; q = collections.Counter()
for _ in range(8):
    reiniciar(s); objetivo(s, 0); tipo(s, 2, "Practicar"); q[enunciado(s)[:60]] += 1
print(q)
# Desafío: fallo en Q1 -> B2-03
reiniciar(s); objetivo(s, 0); s.click("🎯 Desafío"); answer(s, leaves(s)["hojas"] + 1)
print(limpio(tail(s), 6), "campo deshabilitado:", s.pg.locator("#answer").is_disabled())
s.close()
