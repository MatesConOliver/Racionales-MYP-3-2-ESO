"""B5 · regresión «Repasar fracciones equivalentes» desde add (Practicar): respuesta parcial, pistas, intentos."""
from b5_common import *
s=home(); reiniciar(s); obj4(s,1)
tipo(s,0,"Practicar")
q0=enun(s); print("ANTES:",q0)
s.pg.locator("input:visible").first.fill("1/")
print("boton repasar visible sin pista/intento:", s.pg.get_by_role("button",name="Repasar fracciones equivalentes").count())
s.pg.locator("input:visible").first.fill("99"); s.click("Comprobar")  # intento fallido
s.click("Necesito una pista")
s.pg.locator("input:visible").first.fill("7/")
st0=s.pg.evaluate("()=>{const w=JSON.parse(localStorage.getItem(Object.keys(localStorage)[0]));return JSON.stringify(Object.values(w.work||{}).map(x=>x.items&&x.items.map(i=>({a:i.attempts,h:i.hints,d:i.draft,c:i.checked,f:i.finished,as:i.assisted}))))}")
print("estado antes:",st0)
print("botones:",s.pg.locator("button:visible").all_inner_texts())
s.click("Repasar fracciones equivalentes"); s.pg.wait_for_timeout(300)
print("EXPLORADOR:",body(s)[:300].replace("\n"," | "))
for b in s.pg.locator("button:visible").all_inner_texts(): print("  btn",b)
try: s.pg.get_by_role("button",name="×2").first.click()
except Exception as e: print("manip",str(e)[:80])
s.pg.wait_for_timeout(200)
print("tras manipular:",body(s)[:160].replace("\n"," | "))
s.pg.screenshot(path="../capturas/b5/regresion_explorador.png")
for b in s.pg.locator("button:visible").all_inner_texts():
    if "olver" in b: s.click(b); break
s.pg.wait_for_timeout(300)
print("DESPUES:",enun(s)); print("input:",s.pg.locator("input:visible").first.input_value())
print("pistas visibles:", "hint" in s.pg.content(), body(s)[:400].replace("\n"," | "))
print("estado despues:",s.pg.evaluate("()=>{const w=JSON.parse(localStorage.getItem(Object.keys(localStorage)[0]));return JSON.stringify(Object.values(w.work||{}).map(x=>x.items&&x.items.map(i=>({a:i.attempts,h:i.hints,d:i.draft,c:i.checked,f:i.finished,as:i.assisted}))))}"))
s.pg.screenshot(path="../capturas/b5/regresion_vuelta.png")
