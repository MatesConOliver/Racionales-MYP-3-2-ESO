"""B5 · Obj.1: distribución del banco (réplica del generador opQ con sign=true leído en el código): relación entre denominadores, signo y tipo de resultado.
Generador (racionalesMYP3.html l.42,109): ratio()=F(ri(1,9), pick([2,3,4,5,6,8,10,12])) reducida; a=±ratio(); b=-ratio()."""
import random, collections
from fractions import Fraction as Fr
D=[2,3,4,5,6,8,10,12]
def ratio(): return Fr(random.randint(1,9),random.choice(D))
def a_(): return ratio()*random.choice([-1,1])
N=200000
for op in ('+','-'):
    c=collections.Counter(); rs=collections.Counter(); ai=collections.Counter(); par=collections.Counter()
    for _ in range(N):
        a=a_(); b=-ratio(); r=a+b if op=='+' else a-b
        da,db=a.denominator,b.denominator
        rel="iguales" if da==db else "uno múltiplo del otro" if (da%db==0 or db%da==0) else "coprimos" if __import__('math').gcd(da,db)==1 else "otro (mcd>1, sin múltiplo)"
        c[rel]+=1; rs["cero" if r==0 else "negativo" if r<0 else "positivo"]+=1; ai["a entero" if da==1 else "a fracción"]+=1
        par["b entero" if db==1 else "b fracción"]+=1; rs["res. entero" if r.denominator==1 else "res. fracción"]+=1
        rs["propia |r|<1" if abs(r)<1 else "impropia |r|>=1"]+=1
    print("\nOperación",op)
    for k,v in sorted(c.items()): print(f"  {k}: {100*v/N:.1f}%")
    for k,v in sorted(rs.items()): print(f"  {k}: {100*v/N:.1f}%")
    for k,v in list(ai.items())+list(par.items()): print(f"  {k}: {100*v/N:.1f}%")
