"""B5 · Obj.1: texto real de las pistas (diff del cuerpo), botones tras cada paso, y comprobación de 0 como resultado."""
from b5_common import *
s=home(); obj4(s,0)
for i in (0,1):
    reiniciar(s); obj4(s,0); tipo(s,i,"Practicar"); t,(a,b),op,=opers(s)[0],opers(s)[1],opers(s)[2]
    print(f"\n== tipo {i}: {t}")
    prev=txt(s)
    for h in range(4):
        if not s.pg.get_by_role("button",name="Necesito una pista").count(): print("  (sin botón de pista)"); break
        s.click("Necesito una pista"); cur=txt(s); 
        print(f"  tras pista {h+1}: nuevo texto ->",cur.replace(prev[:60],'')[-330:]); prev=cur
        print("   botones:",[b for b in s.btns() if b not in ('🇬🇧 English','⌂ Inicio','⚙️ Ajustes','−','/','.',',')])
    s.shot(f"o1_pistas_{i}",full=True)
# resultado cero: probar repetidamente cargas hasta que a=-b o ver qué acepta "0" en una carga normal
reiniciar(s); obj4(s,0); tipo(s,0,"Practicar"); print("\n'0' en una carga normal ->",probar(s,"0")[:200])
s.close()
