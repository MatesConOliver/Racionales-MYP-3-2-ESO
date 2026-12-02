"""B3 · Obj.4 «Conversiones»: comprueba si el ejemplo resuelto es coherente con su propio enunciado (comprobación de B3-25, '36 s … 12/60')."""
from b3_o3_common import *
s=home(); obj2(s,3)
for k in range(8):
    tipo(s,1,"Aprender"); t=" ".join(body(s).split())
    q=t[t.find("Situación"):][:200] if "Situación" in t else t[:200]
    d=s.pg.locator("details").first; d.locator("summary").click()
    print(k,"PREGUNTA:",q,"\n   EJEMPLO:"," ".join(d.inner_text().split())[:300])
    s.click("Volver al objetivo",exact=False); reiniciar(s); obj2(s,3)
s.close()
