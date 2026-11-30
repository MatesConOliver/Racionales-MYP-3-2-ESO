"""Bloque 2 · Objetivo 3 'Busco divisores y figuras': entradas de lista de divisores (una carga por caso)."""
from b2_common import *
import json
s = home(); objetivo(s, 2)
def entrar():
    reiniciar(s); objetivo(s, 2); tipo(s, 0, "Practicar"); n = nums(enunciado(s))[0]
    return n, [d for d in range(1, n + 1) if n % d == 0]
casos = {
 "sin n": lambda n, D: D[:-1], "sin 1 ni n": lambda n, D: D[1:-1], "solo mitad": lambda n, D: D[:len(D)//2],
 "un extra no divisor": lambda n, D: sorted(D + [x for x in range(2, n) if n % x][:1]),
 "repetido": lambda n, D: D + [D[1]], "orden inverso": lambda n, D: D[::-1], "texto": lambda n, D: "no sé", "vacío": lambda n, D: [],
}
for k, f in casos.items():
    n, D = entrar(); v = f(n, D); v = v if isinstance(v, str) else " ".join(map(str, v))
    s.pg.locator("#answer").fill(v); s.click("Comprobar")
    print(f"--- {k} (n={n}) -> {v!r}\n    ", limpio(tail(s, "Lista de divisores"), 4))
s.close()
