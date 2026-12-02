"""B4 · Obj.3 «Distingo opuesto, valor absoluto y distancia»: pantalla, Aprender ×3 (+ejemplo), 4 cargas de Practicar por tipo."""
from b4_common import *
s=home(); obj3(s,2)
print(" | ".join(l for l in body(s).split("\n") if l.strip())); s.shot("o3_objetivo")
n=s.pg.get_by_role("button",name="Aprender",exact=True).count(); print("tipos:",n,"| Explorar:",s.pg.get_by_role("button",name="Explorar").count())
for i in range(n):
    tipo(s,i,"Aprender"); print(f"\n=== APRENDER {i}\n"," ".join(body(s).split())[:900]); s.shot(f"o3_aprender_{i}",full=True)
    d=s.pg.locator("details").first
    if d.count(): d.locator("summary").click(); print("  EJEMPLO:"," ".join(d.inner_text().split())[:400],"| svg",d.locator("svg").count())
    print("  controles:",s.pg.evaluate("()=>[...document.querySelectorAll('main input,main button,main select')].filter(e=>e.offsetWidth).map(e=>(e.getAttribute('aria-label')||e.inputMode||e.innerText||'').slice(0,18)).join(' | ')"))
    s.click("Volver al objetivo",exact=False)
for i in range(n):
    print(f"\n=== PRACTICAR {i}")
    for k in range(4):
        if k or i: reiniciar(s); obj3(s,2)
        tipo(s,i,"Practicar"); print("  ",txt(s)[:330])
        if k==0: s.shot(f"o3_practicar_{i}",full=True)
s.close()
