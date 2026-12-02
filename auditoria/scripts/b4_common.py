"""B4 · utilidades: Home -> Espacio 3 «Más allá del cero» -> objetivo n (0..2)."""
from b3_o3_common import *
import lib
lib.SHOTS = os.path.join(lib.ROOT, "auditoria", "capturas", "b4")
os.makedirs(lib.SHOTS, exist_ok=True)
def obj3(s, n):
    s.pg.get_by_role("button", name="Entrar").nth(2).click(); s.pg.wait_for_timeout(250)
    s.pg.get_by_role("button", name="Abrir").nth(n).click(); s.pg.wait_for_timeout(250)
