"""Cierre B2 (F): errores plausibles específicos (menú #4 '6×6=36', doble recuento, repetición) y su feedback."""
from b2_common import *
s = home()
def caso(obj, ti, nombre, err):
    s.click("Inicio"); objetivo(s, obj); tipo(s, ti, "Practicar"); st = enunciado(s); n = nums(st); e = err(n)
    answer(s, e); print(f"{nombre} | {st[:70]} | error enviado={e} |", limpio(tail(s), 2)[:2])
caso(1, 2, "Ida y vuelta n×n", lambda n: n[0] * n[0])
caso(1, 1, "Parejas n(n-1) (doble recuento)", lambda n: n[0] * (n[0] - 1))
caso(1, 0, "Sin repetir con repetición a^b", lambda n: n[1] ** n[0] if n[0] < n[1] else n[0] ** n[1])
caso(3, 0, "Caminos a×b", lambda n: n[0] * n[1])
caso(2, 1, "Rectángulos a×b", lambda n: n[0] * n[1])
s.close()
