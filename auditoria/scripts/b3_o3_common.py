"""B3 · Obj.3 · utilidades: cargar una pregunta de Practicar, leer los datos del enunciado como alumno, pintar casillas, fijar nº de piezas, leer feedback."""
import re
from b3_common import *
def abrir(s,i,reset=True):
    if reset: reiniciar(s)
    obj2(s,2); tipo(s,i,"Practicar")
def txt(s): return " ".join(body(s).split())
def st(s): return " || ".join(x for x in s.pg.locator("[role=status]").all_inner_texts() if x.strip())[:600]
def datos(s):
    t=txt(s); m=re.search(r"mide (\d+) (\d+) de",t); o=re.search(r"ocupa (\d+) (?:casillas|segmentos)",t); g=re.search(r"Construye (\d+) (\d+) de la unidad",t); h=re.search(r"que mida (\d+) (\d+) de esa",t)
    return dict(frac=tuple(map(int,m.groups())) if m else None,n=int(o.group(1)) if o else None,obj=tuple(map(int,g.groups())) if g else (tuple(map(int,h.groups())) if h else None),texto=t)
def pintar(s,idx):
    for i in idx: s.pg.get_by_label(f"Casilla {i}",exact=True).click()
def limpiar(s):
    for i in range(1,31):
        b=s.pg.get_by_label(f"Casilla {i}",exact=True)
        if b.get_attribute("aria-pressed")=="true" or "on" in (b.get_attribute("class") or "").split(): b.click()
def piezas(s,n):
    s.pg.get_by_label("Número de piezas",exact=True).fill(str(n))
def comprobar(s):
    s.click("Comprobar"); return st(s)
