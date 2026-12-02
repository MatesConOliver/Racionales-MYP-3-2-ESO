"""B5 · utilidades: Home -> Espacio 4 «Todo cambia» -> objetivo n (0..3). Reutiliza b4_common."""
from b4_common import *
lib.SHOTS = os.path.join(lib.ROOT, "auditoria", "capturas", "b5")
os.makedirs(lib.SHOTS, exist_ok=True)
def obj4(s, n):
    s.pg.get_by_role("button", name="Entrar").nth(3).click(); s.pg.wait_for_timeout(250)
    s.pg.get_by_role("button", name="Abrir").nth(n).click(); s.pg.wait_for_timeout(250)
from fractions import Fraction as Fr
def enun(s):
    """Lee la pregunta visible (aria-label de cada <math>) -> (a, op, b) con Fraction."""
    t=s.pg.evaluate("""()=>{const q=document.querySelector('.question');if(!q)return null;const c=q.cloneNode(true);
      c.querySelectorAll('math').forEach(m=>m.replaceWith('['+(m.getAttribute('aria-label')||m.textContent)+']'));return c.textContent}""")
    return t
def val(x):
    x=x.replace('−','-'); return Fr(x)
def opers(s):
    t=enun(s); u=t.replace('−','-')
    toks=re.findall(r"\[[^\]]+\]|(?<![\d/])-?\d+(?![\d/])",u)
    nums=[Fr(x.strip('[]')) for x in toks]
    op='-' if re.search(r"(\]|\d)\s*-\s*\(",u) else '+'
    return t,nums,op
def fs(f): return f"{f.numerator}/{f.denominator}" if f.denominator!=1 else str(f.numerator)
def fb(s):
    return " || ".join(x for x in s.pg.locator("[role=status]").all_inner_texts() if x.strip())[:700]
def probar(s,resp):
    inp=s.pg.locator("input:visible").first; inp.fill(str(resp)); s.click("Comprobar"); return fb(s)
