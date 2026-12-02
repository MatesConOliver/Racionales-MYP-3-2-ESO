"""B3 · Obj.1 · Explorador: mensajes de estado (irreducible, tope), barra con muchas partes, 'Volver' y retorno."""
from b3_common import *
s=home(); obj2(s,0); s.click("Abrir explorador")
def clk(n):
    b=s.pg.get_by_role("button",name=n,exact=True).first
    if b.is_enabled(): b.click(); s.pg.wait_for_timeout(150); return True
    return False
def msg():
    t=body(s); i=t.find("÷ 6"); j=t.find("Reiniciar"); return " | ".join(l for l in t[i+3:j].split("\\n") if l.strip())
clk("÷ 2"); print("÷2:",msg()); 
clk("÷ 2") ; print("÷2 otra:",msg())
for a in ["× 3","× 3","× 2"]:
    ok=clk(a); print(a,"aplicado" if ok else "DESACTIVADO","->",msg())
t=body(s); i=t.find("Tu fracción"); print(" ".join(t[i:i+40].split("\\n")))
s.shot("o1_explora_muchas_partes")
dis=[b.text_content().strip() for b in s.pg.locator("button[disabled]").all()]
print("desactivados:",dis)
print("title/aria de un botón desactivado:", s.pg.evaluate("()=>{const b=document.querySelector('button[disabled]');return b?[b.title,b.getAttribute('aria-disabled'),b.getAttribute('aria-label')]:null}"))
s.click("Volver"); print("tras Volver:"," ".join(body(s).split())[:200])
s.close()
