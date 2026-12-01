import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from b2_common import *
import lib
lib.SHOTS = os.path.join(lib.ROOT, "auditoria", "capturas", "b3")
def obj2(s, n):
    """Home -> Espacio 2 -> objetivo n (0..3)."""
    s.pg.get_by_role("button", name="Entrar").nth(1).click(); s.pg.wait_for_timeout(250)
    s.pg.get_by_role("button", name="Abrir").nth(n).click(); s.pg.wait_for_timeout(250)
