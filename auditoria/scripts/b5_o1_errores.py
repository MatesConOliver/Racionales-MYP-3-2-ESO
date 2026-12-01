"""B5 · Obj.1: errores plausibles en Sumar/Restar un negativo: feedback, pistas, solución, formatos (equivalente, decimal, vacío)."""
from b5_common import *
s=home(); obj4(s,0)
def cargar(i):
    reiniciar(s); obj4(s,0); tipo(s,i,"Practicar"); t,(a,b),op=opers(s); return t,a,b,op,(a+b if op=='+' else a-b)
def serie(i,nom):
    print(f"\n######## {nom}")
    for rep in range(2):
        t,a,b,op,ok=cargar(i)
        print(f"\n[{rep}] {t!r} a={a} b={b} op={op} -> correcto {ok}")
        casos={"num+num / den+den":f"{a.numerator+b.numerator}/{a.denominator+b.denominator}",
          "signo del 2º ignorado (a+|b| / a−|b|)":fs(a+abs(b)) if op=='+' else fs(a-abs(b)),
          "resultado con signo cambiado":fs(-ok),
          "operación contraria":fs(a-b if op=='+' else a+b),
          "solo mismo den. sin transformar":f"{a.numerator+(b.numerator if op=='+' else -b.numerator)}/{a.denominator*b.denominator}"}
        for k,v in casos.items():
            if Fr(v)==ok: print(f"  ({k}: coincide con la correcta, omitido)"); continue
            print(f"  {k}: {v!r} ->",probar(s,v))
        for h in range(3):
            if s.pg.get_by_role("button",name="Necesito una pista").count():
                s.click("Necesito una pista"); print(f"  PISTA {h+1}:",fb(s) or txt(s)[-250:])
        for n in ("Ver solución","Mostrar solución"):
            if s.pg.get_by_role("button",name=n).count(): s.click(n); print("  SOLUCIÓN:"," ".join(txt(s).split())[:500]); break
        print("  botones:",s.btns())
        if rep==0: s.shot(f"o1_errores_{i}",full=True)
    for nombre,f in (("equivalente x2",lambda o:f"{o.numerator*2}/{o.denominator*2}"),("decimal",lambda o:str(float(o))),("vacío",lambda o:""),("palabra",lambda o:"cero")):
        t,a,b,op,ok=cargar(i); print(f"  {nombre} para {ok}: {f(ok)!r} ->",probar(s,f(ok))[:300])
serie(0,"Sumar un negativo"); serie(1,"Restar un negativo")
s.close()
