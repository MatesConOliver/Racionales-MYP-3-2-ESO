"""B4 · Obj.1: DOM del svg y de los controles en Practicar (ambos tipos)."""
from b4_common import *
s=home(); obj3(s,0)
for i in (0,1):
    tipo(s,i,"Practicar"); print(f"=== PRACTICAR {i}:"," ".join(body(s).split())[:500]); s.shot(f"o1_practicar_{i}",full=True)
    print(s.pg.evaluate("""()=>{const v=[...document.querySelectorAll('svg')].filter(v=>v.getBoundingClientRect().width>300)[0];
    return v?v.outerHTML.slice(0,2500):'sin svg'}"""))
    print("inputs:",s.pg.evaluate("()=>[...document.querySelectorAll('input,button,[role=slider]')].filter(e=>e.offsetWidth).map(e=>e.tagName+':'+(e.getAttribute('aria-label')||e.type||'')+':'+(e.inputMode||'')+':'+(e.innerText||'').slice(0,20))"))
    s.click("Volver al objetivo",exact=False)
s.close()
