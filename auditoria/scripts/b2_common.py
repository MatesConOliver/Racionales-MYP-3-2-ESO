import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
def home(view="ipad", mundos=("Videojuegos", "Deportes")):
    s = S(view)
    for m in mundos: s.click(m)
    s.click("Continuar")
    return s
def espacio1(s):
    s.pg.get_by_role("button", name="Entrar").nth(0).click(); s.pg.wait_for_timeout(250)
def objetivo(s, n):
    """Home -> Espacio 1 -> objetivo n (0..3)."""
    espacio1(s)
    s.pg.get_by_role("button", name="Abrir").nth(n).click(); s.pg.wait_for_timeout(250)
def tipo(s, i, accion):
    """En pantalla de objetivo: botón Aprender/Practicar del tipo i."""
    s.pg.get_by_role("button", name=accion, exact=True).nth(i).click(); s.pg.wait_for_timeout(300)
FOOT = "Aprende a tu ritmo"
def body(s):
    """Texto visible sin cabecera ni pie."""
    t = s.text()
    i = t.find("⚙️ Ajustes"); t = t[i + 10:] if i >= 0 else t
    return t.split(FOOT)[0].strip()
def answer(s, val, boton="Comprobar", sel="input:visible"):
    inp = s.pg.locator(sel).first
    inp.fill(str(val)); s.click(boton); 
COUNT_LEAVES_JS = """()=>{
 const svgs=[...document.querySelectorAll('.tree-scroll svg')].filter(v=>v.getBoundingClientRect().width>0);
 if(!svgs.length) return null; const v=svgs[svgs.length-1];
 const g=[...v.querySelectorAll('g text')].map(t=>t.getBoundingClientRect()).filter(r=>r.width>0);
 const xs=g.map(r=>Math.round(r.left+r.width/2)); const cols=[...new Set(xs.map(x=>Math.round(x/20)))];
 const mx=Math.max(...xs); const n=xs.filter(x=>Math.abs(x-mx)<20).length;
 const byx={}; g.forEach((r,i)=>{const k=Math.round(xs[i]/20); byx[k]=(byx[k]||0)+1});
 const crossed=[...v.querySelectorAll('g text')].filter(t=>t.textContent.includes('✕')).length;
 return {columnas:cols.length, hojas:n, porColumna:Object.keys(byx).sort((a,b)=>a-b).map(k=>byx[k]), tachadas:crossed}}"""
def leaves(s): return s.pg.evaluate(COUNT_LEAVES_JS)
def tail(s, marker="Tu respuesta"):
    t = body(s)
    for m in (marker, "Elige una respuesta"):
        i = t.rfind(m)
        if i >= 0: return t[i:]
    return t
def hints(s, maxn=6, label="Necesito una pista", marker="Tu respuesta"):
    """Pulsa pistas hasta que el botón desaparezca; devuelve lista de textos nuevos."""
    out = []; prev = tail(s, marker)
    for _ in range(maxn):
        b = s.pg.get_by_role("button", name=label)
        if not b.count(): break
        b.first.click(); s.pg.wait_for_timeout(250)
        cur = tail(s, marker); out.append(cur.replace(prev, "").strip() or cur); prev = cur
    return out
def opcion(s, texto):
    s.pg.get_by_text(texto, exact=True).first.click(); s.pg.wait_for_timeout(200)
def desafio_hasta_q3(s):
    s.click("🎯 Desafío")
    answer(s, leaves(s)["hojas"]); s.click("Continuar")
    answer(s, leaves(s)["hojas"]); s.click("Continuar")
def reiniciar(s, mundos=("Videojuegos", "Deportes")):
    """Recarga con almacenamiento limpio y vuelve a la Home."""
    s.pg.evaluate("localStorage.clear()"); s.pg.reload(); s.pg.wait_for_timeout(200)
    for m in mundos: s.click(m)
    s.click("Continuar")
def resumen_obj(s, n):
    """Imprime nombre y tipos del objetivo n."""
    objetivo(s, n); t = body(s); print(t[:900].replace("\n", " | "))
def ver(s, modo, i, extra=0):
    """Entra en modo ('Aprender'/'Practicar') del tipo i y devuelve el texto de la pantalla."""
    tipo(s, i, modo); return body(s)
import re
def nums(txt): return [int(x) for x in re.findall(r"\b\d+\b", txt)]
def enunciado(s):
    """Línea del enunciado (la que sigue a la etiqueta de contexto 'Situación ...')."""
    b = body(s).split("\n")
    for i, l in enumerate(b):
        if "· Situación" in l or "· Datos" in l or "· Contexto" in l: return b[i + 1]
    return b[3]
RUIDO = {"−", "/", ".", ",", "Tu respuesta", "Comprobar", "Necesito una pista", "Ver solución", "Elige una respuesta"}
def limpio(txt, n=3): return [l for l in txt.split("\n") if l.strip() and l.strip() not in RUIDO][:n]
def probar(s, errores, correcta, verbose=True):
    """Envía errores y luego pistas y la correcta; devuelve dict con feedback por intento."""
    res = {}
    for e in errores:
        answer(s, e); res[f"err {e}"] = limpio(tail(s))
    res["pistas"] = [limpio(h) for h in hints(s)]
    answer(s, correcta); res["correcta"] = limpio(tail(s))
    return res
