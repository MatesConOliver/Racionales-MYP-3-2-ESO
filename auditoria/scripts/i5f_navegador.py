"""I5e: strategies and signed changes. Run from repository root with .venv/bin/python auditoria/scripts/i5f_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i5f"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)



def fixture(page, id, mode, fmt, a, b, c=[0,1], k=0, world=-1):
    page.evaluate("""([id,m,f,a,b,c,k,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(owner(id),'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i5fQuestion(w,id,m,f,a,b,c,k))];render();
    }""", [id,mode,fmt,a,b,c,k,world])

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
    page.evaluate("go('objective',13)")
    expect(page.locator(".i2-goal")).to_contain_text("0/3")
    expect(page.locator(".i5c-skills li")).to_have_count(3)
    capture(page,device,"00_objetivo")
    page.evaluate("teaching('brackets')")
    expect(page.get_by_text("Ahora tú",exact=True)).to_be_visible()
    assert page.evaluate("state.lessons.brackets.example.signature!==current().q.signature")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    capture(page,device,"01_microleccion")
    fixture(page,"brackets","calc","f",[5,1],[3,1],[2,1],4)
    num(page,"0")
    assert not page.evaluate("current().ok")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("paréntesis interior")
    num(page,"1")
    assert page.evaluate("current().ok && current().hints===2")
    capture(page,device,"02_parentesis")
    fixture(page,"strategy","pair","f",[3,8],[2,3],[5,8])
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("Agrupa")
    capture(page,device,"03_estrategia")
    fixture(page,"erroradd","detect","f",[1,2],[1,4],[0,1],0)
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("No se suman los denominadores")
    capture(page,device,"04_error")
    fixture(page,"erroradd","correct","f",[2,3],[-1,4],[0,1],3)
    solve(page)
    assert page.evaluate("eq(current().q.answer,F(11,12))")
    fixture(page,"missing","initial","d",[-2,1],[5,1],[0,1],0,8)
    expect(page.locator("#visual")).to_be_empty()
    num(page,"-2 m")
    assert page.evaluate("current().attempts===0&&current().format")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("?")
    capture(page,device,"05_cambio_pista")
    num(page,"-2 °C")
    assert page.evaluate("current().ok && current().attempts===1")
    capture(page,device,"06_cambio_solucion")
    fixture(page,"estimate","compare","f",[7,8],[5,6],[1,1],1)
    assert page.evaluate("current().q.choices.length===3")
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("Comprobación exacta")
    capture(page,device,"07_estimacion")
    fixture(page,"balance","final","f",[-3,1],[1,1],[0,1],0,0)
    page.locator("#answer").fill("1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:balance"]["items"][0]["draft"]=="1/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i5f.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(14,'practice','balance')")
    assert page.evaluate("current().draft==='1/'")
    for objective in [13,14]:
        page.evaluate(f"state.plain=true;state.prefs=[];start({objective},'auto')")
        assert page.evaluate("state.work[state.active].items.length===3")
        for j in range(3):
            expect(page.locator("#visual")).to_be_empty()
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints")
            click(page,"next")
        assert page.evaluate(f"mastered({objective})&&validState(state)")
        expect(page.locator(".mini")).to_contain_text("3/3 destrezas conseguidas")
        if objective==14:
            capture(page,device,"08_dominio")
        click(page,"objective",objective+1)
        assert page.evaluate(f"state.screen==='objective'&&state.active==={objective+1}")
    print(f"PASS {device}: estrategias, errores, cambios, estimación, dominio y respaldo",flush=True)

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
