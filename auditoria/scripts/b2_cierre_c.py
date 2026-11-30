"""Cierre B2 (C): muestra de familias en móvil 390 y escritorio 1280: desbordamiento horizontal y tamaño de dianas táctiles."""
from b2_common import *
import sys
MEDIR = """()=>{const W=innerWidth, o=[];
 document.querySelectorAll('svg,table,.tree-scroll,.grid,input,button,img').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width&&r.right>W+1) o.push(e.tagName+'.'+(e.className.baseVal??e.className)+' right='+Math.round(r.right)) });
 const sc=[...document.querySelectorAll('.tree-scroll')].map(e=>e.scrollWidth+'/'+e.clientWidth);
 const small=[...document.querySelectorAll('button:not([hidden])')].filter(b=>{const r=b.getBoundingClientRect();return r.width&&(r.height<44||r.width<44)}).map(b=>b.textContent.trim().slice(0,12)+':'+Math.round(b.getBoundingClientRect().width)+'x'+Math.round(b.getBoundingClientRect().height));
 return {docScroll:document.documentElement.scrollWidth+'/'+W, fuera:o.slice(0,6), treeScroll:sc, dianasPequeñas:[...new Set(small)].slice(0,8)}}"""
view = sys.argv[1]
s = home(view)
CASOS = [(0, 0, "árbol"), (0, 1, "árbol con restricción"), (0, 2, "tabla o árbol"), (2, 0, "divisores"), (2, 1, "rectángulos"), (3, 0, "caminos")]
for obj, ti, nombre in CASOS:
    s.pg.evaluate("window.scrollTo(0,0)")
    if obj == 0 and ti == 0: objetivo(s, obj)
    else:
        s.click("Inicio"); objetivo(s, obj)
    tipo(s, ti, "Practicar")
    print(view, nombre, s.pg.evaluate(MEDIR))
    if view == "movil": s.shot(f"cierre_{view}_{nombre.replace(' ', '_').replace('ó','o').replace('á','a').replace('é','e')}", full=True)
print("errores consola:", s.errors); s.close()
