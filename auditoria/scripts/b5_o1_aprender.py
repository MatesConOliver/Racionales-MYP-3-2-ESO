"""B5 · Obj.1 «Comprendo los signos»: Aprender ×2 (+ejemplo) y 8 cargas de Practicar por tipo."""
from b5_common import *
s=home(); obj4(s,0)
for i in range(2):
    tipo(s,i,"Aprender"); print(f"\n=== APRENDER {i}\n"," ".join(body(s).split())[:1100]); s.shot(f"o1_aprender_{i}",full=True)
    d=s.pg.locator("details").first
    if d.count(): d.locator("summary").click(); print("  EJEMPLO:"," ".join(d.inner_text().split())[:500],"| svg",d.locator("svg").count())
    print("  svg pantalla:",s.pg.locator("main svg").count(),"| controles:",s.pg.evaluate("()=>[...document.querySelectorAll('main input,main button,main select')].filter(e=>e.offsetWidth).map(e=>(e.getAttribute('aria-label')||e.inputMode||e.innerText||'').slice(0,18)).join(' | ')"))
    s.click("Volver al objetivo",exact=False)
for i in range(2):
    print(f"\n=== PRACTICAR {i}")
    for k in range(8):
        if k or i: reiniciar(s); obj4(s,0)
        tipo(s,i,"Practicar"); print("  ",txt(s)[:420])
        if k==0: s.shot(f"o1_practicar_{i}",full=True)
s.close()
