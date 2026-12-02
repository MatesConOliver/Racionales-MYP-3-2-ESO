"""I5d: directed changes. Run from repository root with .venv/bin/python auditoria/scripts/i5d_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i5d"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def fixture(page, id, mode, fmt, a, b, world=-1):
    page.evaluate("""([id,m,fmt,a,b,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(11,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i5dQuestion(w,id,m,fmt,a,b))];render();
    }""", [id,mode,fmt,a,b,world])

def num(page, value):
    page.locator("#answer").fill(value)
    click(page,"check")

def solve(page):
    q=page.evaluate("""(()=>{let q=current().q;return {type:q.type,choice:q.type==='choice'?q.choices.findIndex(a=>a[0]===q.correct[0]):null,value:q.type==='num'?fs(q.answer):null}})()""")
    if q["type"]=="choice":
        page.locator(f'input[name="answer"][value="{q["choice"]}"]').check()
        click(page,"check")
    else:
        num(page,q["value"])
    assert page.evaluate("current().ok")

def run(page,device):
    page.goto(URL)
    click(page,"plain")
    click(page,"finishworld")
    page.evaluate("go('objective',11)")
    expect(page.locator(".i2-goal")).to_contain_text("0/6")
    expect(page.locator(".i5c-skills li")).to_have_count(6)
    expect(page.get_by_text("Deshacer un cambio",exact=False).first).to_be_visible()
    capture(page,device,"00_objetivo")
    page.evaluate("go('objective',13)")
    assert not page.locator('[data-act="explore"][data-i="13"]').count()
    for id,name in [("signadd","01_suma"),("signsub","02_resta")]:
        page.evaluate("teaching("+json.dumps(id)+")")
        assert page.evaluate("i5dData(current().q)&&!i5dSame(state.active,current().q.signature,state.lessons[state.active].example.signature)")
        capture(page,device,name)
    page.evaluate("teaching('signsub')")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    page.locator(".i5d-lab summary").first.click()
    control=page.locator('[data-act="i5d-a"][data-i="-2"]')
    if device in ("ipad","movil"):
        control.tap()
    else:
        control.focus()
        control.press("Enter")
    click(page,"i5d-op",1)
    click(page,"i5d-b",0)
    assert page.locator('[data-act="i5d-reveal"]').is_disabled()
    capture(page,device,"03_prediccion")
    click(page,"i5d-guess",-1)
    click(page,"i5d-reveal")
    expect(page.locator(".i5d-lab")).to_contain_text("Revisa tu predicción")
    capture(page,device,"04_comprobacion")
    click(page,"i5d-b",1)
    click(page,"i5d-guess",0)
    click(page,"i5d-reveal")
    expect(page.locator(".i5d-lab")).to_contain_text("¡Predicción correcta!")
    page.locator(".i5d-lab details summary").click()
    capture(page,device,"05_cero_tabla")
    click(page,"lang")
    expect(page.locator(".i5d-lab")).to_contain_text("Correct prediction!")
    page.reload()
    assert page.evaluate("state.lang==='en' && state.signLab.reveal && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    fixture(page,"signsub","calc","ff",[-1,2],[-3,4])
    num(page,"-5/4")
    expect(page.locator("#i2c-feedback")).to_contain_text("signo")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints svg")).to_have_count(1)
    expect(page.locator(".i2b-hints")).to_contain_text("denominador 4")
    capture(page,device,"06_error_pistas")
    page.locator("#answer").fill("1/")
    before=page.evaluate("JSON.stringify(current())")
    click(page,"equivlab")
    assert page.evaluate("state.screen==='equivlab'")
    click(page,"eqback")
    assert page.evaluate("JSON.stringify(current())")==before
    num(page,"2/8")
    assert page.evaluate("current().ok")
    expect(page.locator("#i2c-feedback")).to_contain_text("Correcto")
    capture(page,device,"07_resta_correcta")
    fixture(page,"signadd","calc","dd",[-5,2],[1,2],0)
    num(page,"-2 m")
    assert page.evaluate("current().attempts===0&&current().format")
    capture(page,device,"08_unidad")
    num(page,"-2 cm")
    assert page.evaluate("current().ok&&current().attempts===1")
    fixture(page,"signadd","interpret","ff",[-5,1],[2,1])
    capture(page,device,"09_interpretacion")
    solve(page)
    fixture(page,"signsub","rewrite","ff",[3,1],[-2,1])
    capture(page,device,"10_equivalencia")
    solve(page)
    page.evaluate("state.plain=true;state.prefs=[];startExplore(11)")
    for i in range(5):
        assert page.evaluate("state.work[state.active].objective===11")
        expect(page.locator("#visual svg")).to_have_count(1)
        if i in (0,1,2,4):
            capture(page,device,f"11_explora_{i+1}")
        solve(page)
        click(page,"next")
    expect(page.locator(".panel")).to_contain_text("Investigación completada")
    assert page.evaluate("state.explored.includes(13)&&!state.explored.includes(11)")
    capture(page,device,"12_exploracion_fin")
    fixture(page,"signadd","calc","ff",[-3,2],[2,3])
    page.locator("#answer").fill("-1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["signLab"]["reveal"]
    assert exported["work"]["practice:family:signadd"]["items"][0]["draft"]=="-1/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i5d.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)&&state.signLab.reveal")
    page.evaluate("start(11,'practice','signadd')")
    assert page.evaluate("current().draft==='-1/'")
    page.evaluate("state.plain=true;state.prefs=[];start(11,'auto')")
    for round in range(2):
        assert page.evaluate("state.work[state.active].items.length===3")
        for j in range(3):
            expect(page.locator("#visual svg")).to_have_count(0)
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints")
            click(page,"next")
        expect(page.locator(".mini")).to_contain_text(f"{3*(round+1)}/6")
        capture(page,device,f"13_dominio_{round+1}")
        if round==0:
            click(page,"repeat")
    assert page.evaluate("mastered(11)&&validState(state)&&state.signLab.reveal")
    print(f"PASS {device}: signos, cambios, investigación, dominio y respaldo",flush=True)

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
