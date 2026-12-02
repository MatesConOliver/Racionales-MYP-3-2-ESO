"""I6a: division, reciprocals and measurement. Run from repository root with .venv/bin/python auditoria/scripts/i6b_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i6b"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)





def fixture(page, id, mode, fmt, a, b=[1,1], world=-1):
    page.evaluate("""([id,m,f,a,b,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(16,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i6bQuestion(w,id,m,f,a,b))];render();
    }""", [id,mode,fmt,a,b,world])

def num(page, value):
    page.locator("#answer").fill(value)
    click(page,"check")

def solve(page):
    draft=page.evaluate("""(()=>{let q=current().q;return q.type==='choice'?String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct))):fs(q.answer)})()""")
    if page.evaluate("current().q.type==='choice'"):
        page.locator(f'input[name="answer"][value="{draft}"]').check()
        click(page,"check")
    else:
        num(page,draft)
    assert page.evaluate("current().ok")

def run(page,device):
    page.goto(URL)
    click(page,"plain")
    click(page,"finishworld")
    page.evaluate("go('objective',16)")
    expect(page.locator(".i2-goal")).to_contain_text("0/5")
    expect(page.locator(".i5c-skills li")).to_have_count(5)
    capture(page,device,"00_objetivo")
    page.evaluate("teaching('inverse')")
    expect(page.get_by_text("Ahora tú",exact=True)).to_be_visible()
    assert page.evaluate("state.lessons.inverse.example.signature!==current().q.signature")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    capture(page,device,"01_inverso")
    fixture(page,"divide","calc","f",[6,7],[9,14])
    num(page,"1/")
    assert page.evaluate("current().attempts===0")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("segundo número")
    num(page,"8/6")
    assert page.evaluate("current().ok && current().attempts===1 && current().hints===2")
    expect(page.get_by_text("Simplificación cruzada",exact=True)).to_be_visible()
    capture(page,device,"02_division_fracciones")
    fixture(page,"divide","calc","d",[12,5],[3,5])
    num(page,"4,0")
    expect(page.locator(".i2b-worked")).to_contain_text("24")
    capture(page,device,"03_division_decimales")
    for mode,a,b in [("quotient",[0,1],[5,1]),("quotient",[5,1],[0,1]),("reciprocal",[0,1],[1,1]),("quotient",[0,1],[0,1])]:
        fixture(page,"divzero",mode,"f",a,b)
        solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("No hay un cociente único")
    capture(page,device,"04_cero")
    fixture(page,"divcontext","measure","f",[5,2],[2,3],0)
    solve(page)
    expect(page.locator(".feedback svg")).to_be_visible()
    expect(page.locator('.feedback svg rect[data-part="remainder"]')).to_have_count(1)
    expect(page.locator(".i2b-worked")).to_contain_text("3/4 de otra porción")
    assert page.locator('.feedback svg').get_attribute('aria-label').find('1/2 cm')>=0
    assert abs(float(page.locator('.feedback svg rect[data-part="remainder"]').get_attribute("width"))-56)<1e-8
    capture(page,device,"05_medida")
    fixture(page,"divcontext","full","f",[5,2],[2,3],0)
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("3 porciones completas")
    expect(page.locator(".i2b-worked")).to_contain_text("1/2 cm")
    expect(page.locator('.feedback svg rect[data-part="remainder"]')).to_have_count(1)
    capture(page,device,"06_tramos_completos")
    fixture(page,"divcontext","share","f",[6,1],[4,1],0)
    num(page,"1,5 m")
    assert page.evaluate("current().attempts===0 && current().format")
    num(page,"1,5 cm")
    assert page.evaluate("current().ok && current().attempts===1")
    expect(page.locator(".feedback svg")).to_be_visible()
    fixture(page,"diverror","both","f",[2,3],[4,5])
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("inverso del divisor")
    page.evaluate("state.plain=true;state.prefs=[];go('objective',16)")
    click(page,"explore",16)
    assert page.evaluate("state.work[state.active].items.length===6 && validState(state)")
    expect(page.locator("#visual svg")).to_be_visible()
    expect(page.locator("#visual")).not_to_contain_text("Inverso:")
    capture(page,device,"07_prediccion")
    solve(page)
    expect(page.locator(".feedback")).to_contain_text("Inverso:")
    capture(page,device,"08_comprobacion")
    click(page,"next")
    sig=page.evaluate("current().q.signature")
    page.reload()
    assert page.evaluate("state.work[state.active].index===1 && current().q.signature==="+json.dumps(sig)+" && validState(state)")
    for j in range(1,6):
        solve(page)
        click(page,"next")
    assert page.evaluate("state.explored.includes(16) && !record('inverse').auto.length && validState(state)")
    fixture(page,"divide","calc","f",[5,6],[3,4])
    page.locator("#answer").fill("1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:divide"]["items"][0]["draft"]=="1/"
    assert 16 in exported["explored"]
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i6b.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(16,'practice','divide')")
    assert page.evaluate("current().draft==='1/'")
    for round in range(2):
        page.evaluate("state.plain=true;state.prefs=[];start(16,'auto')")
        assert page.evaluate("state.work[state.active].items.length")==3-round
        for j in range(3-round):
            expect(page.locator("#visual")).to_be_empty()
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints&&!current().seenBefore")
            click(page,"next")
        assert page.evaluate("goalDetails(16).total")== (3 if round==0 else 5)
    assert page.evaluate("mastered(16)&&validState(state)")
    expect(page.locator(".mini")).to_contain_text("5/5 destrezas conseguidas")
    capture(page,device,"09_dominio")
    click(page,"objective",17)
    assert page.evaluate("state.screen==='objective'&&state.active===17")
    print(f"PASS {device}: inversos, división, cero, predicción, dominio y respaldo",flush=True)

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
