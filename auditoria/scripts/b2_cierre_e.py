"""Cierre B2 (E): Nueva ronda en 'Árbol de elecciones' (6 rondas): variedad (hojas, mundo) y aviso de repetición."""
from b2_common import *
s = home(); objetivo(s, 0); tipo(s, 0, "Practicar")
for r in range(7):
    st = enunciado(s); h = leaves(s)["hojas"]; answer(s, h)
    print(r + 1, "hojas:", h, "| mundo:", st.split(".")[0], "|", limpio(tail(s), 2)[:2])
    s.click("Continuar"); s.click("Nueva ronda")
s.close()
