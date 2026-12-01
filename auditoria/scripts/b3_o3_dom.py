"""B3 · Obj.3 · DOM de las herramientas de construcción de cada tipo (Practicar)."""
from b3_common import *
s=home(); obj2(s,2)
for i in range(5):
    tipo(s,i,"Practicar")
    print(f"\n== tipo {i}:", " ".join(body(s).split())[40:420])
    print(s.pg.evaluate("""()=>{const q=[...document.querySelectorAll('button,input,[role],svg,[data-act],[data-cell]')].filter(e=>e.offsetParent!==null||e.tagName=='svg');
      const c={};q.forEach(e=>{const k=e.tagName+'|'+(e.getAttribute('role')||'')+'|'+(e.getAttribute('data-act')||'')+'|'+(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)+'|'+(e.getAttribute('aria-label')||'').slice(0,40);c[k]=(c[k]||0)+1});return JSON.stringify(c,null,0)}"""))
    s.click("Volver al objetivo",exact=False)
s.close()
