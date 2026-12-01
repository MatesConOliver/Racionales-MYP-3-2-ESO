"""B3 · Obj.1 · microlección Amplificar: explorador (referencia fija, límites, mensajes) y variedad de 'Otro ejemplo'."""
from b3_common import *
s=home(); obj2(s,0); tipo(s,0,"Aprender")
def est():
    t=body(s); i=t.find("Fracción de referencia"); j=t.find("Reiniciar ejemplo")
    seg=[l for l in t[i:j].split("\n") if l.strip()]
    return " ".join(seg)
def clk(n):
    b=s.pg.get_by_role("button",name=n,exact=True).first
    if not b.is_enabled(): print("  (botón desactivado:",n,")"); return
    b.click(); s.pg.wait_for_timeout(150)
print("INICIO:",est())
for a in ["× 2","× 3","× 6","× 4","÷ 2"]:
    clk(a); print(a,"->",est()[:400])
rects=s.pg.evaluate("()=>[...document.querySelectorAll('svg')].map(v=>v.querySelectorAll('rect').length)")
print("rects por svg:",rects, "scrollW", s.pg.evaluate("document.documentElement.scrollWidth"))
s.shot("o1_explorador_grande")
dis=s.pg.evaluate("()=>[...document.querySelectorAll('button')].filter(b=>/[×÷]/.test(b.textContent)).map(b=>b.textContent.trim()+':'+(b.disabled?'off':'on'))")
print(dis)
# variedad de 'Otro ejemplo'
ex=set(); ref=[]
for i in range(14):
    s.click("Otro ejemplo"); t=body(s); k=t.find("Fracción de referencia (fija)")
    ref.append(" ".join(t[k:k+60].split("\n")[1:4])); 
    q=t[t.find("Completa") if "Completa" in t else 0:][:80].replace("\n"," "); ex.add(q)
print("referencias:",ref); print("preguntas distintas:",len(ex)); 
for q in sorted(ex): print("  ",q)
print("ERR",s.errors); s.close()
