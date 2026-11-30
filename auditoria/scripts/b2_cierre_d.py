"""Cierre B2 (D): versión inglesa de las 9 familias de Conteo (Practicar): enunciado, error, pistas, solución; detecta restos en español."""
from b2_common import *
import re
import b2_common as C
def body_en(s):
    t = s.text(); i = t.find("⚙️ Settings"); t = t[i + 11:] if i >= 0 else t
    return t.split("Learn at your pace")[0].strip()
def enun_en(s):
    b = body_en(s).split("\n")
    for i, l in enumerate(b):
        if re.search(r"· (Simulated|Realistic|Data|Context|Situation)", l, re.I): return b[i + 1]
    return " | ".join(b[1:5])
C.tail.__defaults__ = ("Your answer",); C.hints.__defaults__ = (6, "I need a hint", "Your answer"); C.body = body_en; body = body_en; enunciado = enun_en; C.enunciado = enun_en
def answer(s, val):
    if s.pg.locator("input[type=radio]").count(): s.pg.locator("label:has(input[type=radio])").first.click()
    else: s.pg.locator("input:visible").first.fill(str(val))
    s.click("Check")
ES = re.compile(r"\b(el|la|los|las|de|del|que|con|para|una|por|cada|cuántos|cuántas|hay|si|y|en|tienes|elige|todavía|solución|pista|respuesta)\b", re.I)
s = home(); s.click("English")
print("home EN:", s.text()[:0]); s.pg.get_by_role("button", name=re.compile("Enter")).nth(0).click(); s.pg.wait_for_timeout(250)
print("espacio EN:", body(s)[:400].replace("\n", " | ")); print(s.btns())
fugas = []
def revisa(et, txt):
    lin = [l for l in txt.split("\n") if len(ES.findall(l)) >= 2]
    if lin: fugas.append((et, lin[:3]))
for obj, ntipos in [(0, 3), (1, 3), (2, 2), (3, 2)]:
    for ti in range(ntipos):
        s.pg.get_by_role("button", name=re.compile("Open")).nth(obj).click(); s.pg.wait_for_timeout(200)
        s.pg.get_by_role("button", name="Practise", exact=True).nth(ti).click(); s.pg.wait_for_timeout(300)
        b = body(s); et = f"O{obj+1}T{ti+1}"; print("\n==", et, "|", b.split("\n")[1], "|", enunciado(s)); revisa(et, b)
        answer(s, "1 2" if "separated" in b else 7)
        e = tail(s); print(" err:", limpio(e, 3)); revisa(et + " err", e)
        h = hints(s); print(" pistas:", [limpio(x, 2) for x in h]); [revisa(et + " pista", x) for x in h]
        if s.pg.get_by_role("button", name=re.compile("solution", re.I)).count():
            s.pg.get_by_role("button", name=re.compile("solution", re.I)).first.click(); s.pg.wait_for_timeout(250)
            sol = tail(s); print(" sol:", limpio(sol, 4)); revisa(et + " sol", sol)
        s.click("Home") if False else None
        s.pg.get_by_role("button", name=re.compile("Home")).first.click(); s.pg.wait_for_timeout(200)
        s.pg.get_by_role("button", name="Enter").nth(0).click(); s.pg.wait_for_timeout(200)
print("\nPOSIBLES RESTOS EN ESPAÑOL:", fugas); print("errores:", s.errors); s.close()
