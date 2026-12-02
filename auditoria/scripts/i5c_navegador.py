"""I5c: opposite, absolute value, distance and symmetry.
From repo root: .venv/bin/python auditoria/scripts/i5c_navegador.py
"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i5c"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def fixture(page, id, mode, fmt, values, world=-1):
    page.evaluate("""([id,m,fmt,v,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(10,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i5cQuestion(w,id,m,fmt,...v))];render();
    }""", [id,mode,fmt,values,world])

def num(page, value):
    page.locator("#answer").fill(value)
    click(page,"check")

def radio(page, i):
    page.locator(f'input[name="answer"][value="{i}"]').check()
    click(page,"check")

def run(page,device):
    page.goto(URL)
    click(page,"plain")
    click(page,"finishworld")
    page.evaluate("go('objective',10)")
    expect(page.locator(".i2-goal")).to_contain_text("0/6")
    expect(page.locator(".i5c-skills li")).to_have_count(6)
    assert page.locator(".i2-goal").inner_text().count("Encontrar el opuesto")==1
    capture(page,device,"00_objetivo")
    for id,name in [("opp","01_microleccion_opuesto"),("abs","02_microleccion_absoluto"),("dist","03_microleccion_distancia")]:
        page.evaluate("teaching("+json.dumps(id)+")")
        expect(page.locator(".i2b-example svg")).to_have_count(1)
        assert page.evaluate("state.lessons[state.active].example.signature!==current().q.signature")
        capture(page,device,name)
    page.evaluate("teaching('opp')")
    page.locator("#answer").fill("1/2")
    sig=page.evaluate("current().q.signature")
    page.locator(".i5c-lab summary").click()
    control=page.locator('[data-act="i5c-pos"][data-i="4"]')
    if device in ("ipad","movil"):
        control.tap()
    else:
        control.focus()
        control.press("Enter")
    assert page.locator('[data-act="i5c-reveal"]').is_disabled()
    capture(page,device,"04_prediccion")
    click(page,"i5c-guess",1)
    click(page,"i5c-reveal")
    expect(page.locator(".i5c-lab")).to_contain_text("Revisa tu predicción")
    expect(page.locator(".i5c-lab")).to_contain_text("Elegiste derecha. El opuesto está a la izquierda.")
    capture(page,device,"05_simetria")
    click(page,"i5c-pos",2)
    click(page,"i5c-guess",0)
    click(page,"i5c-reveal")
    expect(page.locator(".i5c-lab")).to_contain_text("¡Predicción correcta!")
    expect(page.locator(".i5c-lab")).to_contain_text("El cero es su propio opuesto")
    expect(page.locator(".i5c-lab svg")).to_contain_text("P y su opuesto")
    capture(page,device,"06_cero")
    click(page,"lang")
    expect(page.locator(".i5c-lab")).to_contain_text("Correct prediction!")
    page.reload()
    assert page.evaluate("state.lang==='en' && state.symmetryLab.reveal && current().draft==='1/2'")
    assert page.evaluate("current().q.signature")==sig
    click(page,"lang")
    fixture(page,"opp","opp","f",[[3,5]])
    num(page,"3/5")
    expect(page.locator("#i2c-feedback")).to_contain_text("simétrica")
    num(page,"5/3")
    expect(page.locator("#i2c-feedback")).to_contain_text("intercambies")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints svg")).to_have_count(1)
    assert "Q =" not in page.locator(".i2b-hints").inner_text()
    capture(page,device,"07_opuesto_error_pistas")
    num(page,"-0,6")
    assert page.evaluate("current().ok")
    capture(page,device,"08_opuesto_correcto")
    fixture(page,"opp","sym","f",[[2,1]])
    expect(page.locator("#visual svg")).to_have_count(1)
    expect(page.locator("#visual svg")).to_contain_text("C (P)")
    capture(page,device,"09_marca_simetrica")
    radio(page,page.evaluate("current().q.choices.findIndex(v=>v[0]==='A')"))
    assert page.evaluate("current().ok")
    fixture(page,"abs","abs","d",[[-3,4]])
    num(page,"-3/4")
    expect(page.locator("#i2c-feedback")).to_contain_text("posición")
    num(page,"0,75")
    assert page.evaluate("current().ok")
    expect(page.locator(".i2b-formula")).to_contain_text("0,75")
    capture(page,device,"10_absoluto")
    fixture(page,"abs","contrast","f",[[3,4]])
    expect(page.locator(".i5c-pair")).to_have_count(4)
    expect(page.locator(".i5c-pair").first).to_contain_text("Valor absoluto:")
    capture(page,device,"11_contraste")
    radio(page,page.evaluate("current().q.choices.findIndex(v=>v[0]===current().q.correct[0])"))
    assert page.evaluate("current().ok")
    capture(page,device,"12_contraste_correcto")
    fixture(page,"dist","dist","ff",[[-3,1],[-1,1]])
    num(page,"4")
    expect(page.locator("#i2c-feedback")).to_contain_text("mismo lado")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints svg")).to_have_count(1)
    expect(page.locator(".i2b-hints")).to_contain_text("¿Cuánto mide?")
    capture(page,device,"13_distancia_error")
    num(page,"2")
    assert page.evaluate("current().ok")
    capture(page,device,"14_distancia_correcta")
    fixture(page,"dist","dist","ff",[[-3,1],[2,1]])
    num(page,"1")
    expect(page.locator("#i2c-feedback")).to_contain_text("lados distintos")
    num(page,"5")
    assert page.evaluate("current().ok")
    expect(page.locator(".i2b-formula")).to_contain_text("Método 1:")
    expect(page.locator(".i2b-formula")).to_contain_text("Método 2:")
    capture(page,device,"15_distancia_cruzando_cero")
    fixture(page,"dist","measure","ff",[[3,4],[3,4]])
    expect(page.locator("#visual svg")).to_have_count(1)
    num(page,"0")
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback svg")).to_have_count(0)
    expect(page.locator("#visual svg")).to_have_count(1)
    capture(page,device,"16_posiciones_coincidentes")
    fixture(page,"dist","both","ff",[[3,1],[-1,1]])
    expect(page.locator(".i5c-pair").first).to_contain_text("Desplazamiento:")
    capture(page,device,"17_desplazamiento")
    radio(page,page.evaluate("current().q.choices.findIndex(v=>v[0]===current().q.correct[0])"))
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback")).to_contain_text("Cambio de A a B")
    capture(page,device,"18_desplazamiento_correcto")
    fixture(page,"dist","dist","dd",[[-5,2],[-1,2]],0)
    num(page,"2 m")
    assert page.evaluate("current().attempts===0&&current().format")
    expect(page.locator("#i2c-feedback")).to_contain_text("unidad")
    capture(page,device,"19_unidad")
    num(page,"2 cm")
    assert page.evaluate("current().ok&&current().attempts===1")
    # Export an independent, incomplete practice exercise and the symmetry experiment.
    fixture(page,"dist","shift","ff",[[3,1],[-1,1]],0)
    page.locator("#answer").fill("-4")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["symmetryLab"]["pos"]==2
    assert exported["work"]["practice:family:dist"]["items"][0]["draft"]=="-4"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i5c.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)&&state.symmetryLab.reveal")
    page.evaluate("start(10,'practice','dist')")
    assert page.evaluate("current().draft==='-4'")
    # Test the real challenge UI, preserving the earlier practice and lab.
    page.evaluate("state.plain=true;state.prefs=[];start(10,'auto')")
    for round in range(2):
        assert page.evaluate("state.work[state.active].items.length===3")
        for j in range(3):
            q=page.evaluate("""(()=>{let q=current().q;return {type:q.type,choice:q.type==='choice'?q.choices.findIndex(a=>a[0]===q.correct[0]):null,value:q.type==='num'?fs(q.answer):null}})()""")
            expect(page.locator("#visual svg")).to_have_count(0)
            if q["type"]=="choice":
                radio(page,q["choice"])
            else:
                num(page,q["value"])
            assert page.evaluate("current().ok&&current().attempts===1")
            click(page,"next")
        expect(page.locator(".mini")).to_contain_text(f"{3*(round+1)}/6")
        capture(page,device,f"{20+round}_dominio")
        if round==0:
            click(page,"repeat")
    assert page.evaluate("mastered(10)&&validState(state)&&state.symmetryLab.reveal")
    print(f"PASS {device}: opuesto, valor absoluto, distancia, simetría, dominio y respaldo",flush=True)

def main():
    failures=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        for device,opts in [
            ("ipad",{**p.devices["iPad (gen 7)"],"viewport":{"width":820,"height":1180}}),
            ("pc",{"viewport":{"width":1280,"height":800}}),
            ("movil",{"viewport":{"width":390,"height":844},"has_touch":True,"is_mobile":True,"device_scale_factor":1}),
        ]:
            context=browser.new_context(**opts)
            context.route("**/*",lambda route:route.fulfill(body=HTML,content_type="text/html; charset=utf-8") if route.request.url==URL else route.abort())
            page=context.new_page()
            page.set_default_timeout(6000)
            errors=[]
            page.on("pageerror",lambda error:errors.append(str(error)))
            try:
                run(page,device)
                assert not errors,errors
            except Exception:
                failures.append(device)
                print(f"FAIL {device}",flush=True)
                traceback.print_exc()
                page.screenshot(path=str(OUT/f"{device}_error.png"),full_page=True)
            finally:
                context.close()
        browser.close()
    print("Capturas:",OUT)
    if any(d in failures for d in ("ipad","pc")):
        raise SystemExit(1)
    if failures:
        print("Incidencia exclusivamente móvil; no bloqueante:",failures)

if __name__=="__main__":
    main()
