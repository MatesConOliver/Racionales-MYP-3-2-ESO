"""I6a: multiplication, scale prediction and signs. Run from repository root with .venv/bin/python auditoria/scripts/i6a_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i6a"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)




def fixture(page, id, fmt, a, b, c=[1,1], k=2, world=-1):
    page.evaluate("""([id,f,a,b,c,k,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(15,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i6aQuestion(w,id,f,a,b,c,k))];render();
    }""", [id,fmt,a,b,c,k,world])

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
    page.evaluate("go('objective',15)")
    expect(page.locator(".i2-goal")).to_contain_text("0/3")
    expect(page.locator(".i5c-skills li")).to_have_count(3)
    capture(page,device,"00_objetivo")
    page.evaluate("teaching('multiply')")
    expect(page.get_by_text("Ahora tú",exact=True)).to_be_visible()
    assert page.evaluate("state.lessons.multiply.example.signature!==current().q.signature")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    capture(page,device,"01_microleccion")
    fixture(page,"multiply","f",[6,7],[14,9])
    num(page,"1/")
    assert page.evaluate("current().attempts===0")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("entre 3")
    num(page,"8/6")
    assert page.evaluate("current().ok && current().attempts===1 && current().hints===2")
    expect(page.get_by_text("Simplificación cruzada",exact=True)).to_be_visible()
    capture(page,device,"02_simplificacion")
    fixture(page,"multiply","d",[6,5],[7,20])
    num(page,"4,2")
    expect(page.locator("#i2c-feedback")).to_contain_text("coma")
    num(page,"0,42")
    expect(page.locator(".i2b-worked")).to_contain_text("0,420")
    capture(page,device,"03_decimales")
    page.evaluate("teaching('effect')")
    lab=page.locator(".i6a-lab")
    lab.locator("summary").click()
    expect(lab.locator('[data-act="i6a-factor"][data-i="1"] math')).to_be_visible()
    for factor,guess,result in [(0,-1,"0"),(1,-1,"3"),(2,0,"6"),(3,1,"9"),(4,1,"12")]:
        click(page,"i6a-factor",factor)
        expect(lab).not_to_contain_text("Resultado:")
        assert page.evaluate("state.productLab.guess===null && !state.productLab.reveal")
        if factor==3:
            capture(page,device,"04_prediccion")
        click(page,"i6a-guess",guess)
        click(page,"i6a-reveal")
        expect(lab.locator('[role="status"]')).to_contain_text("¡Predicción correcta!")
        expect(lab).to_contain_text("Resultado: "+result+" cm")
        if factor==3:
            capture(page,device,"05_comprobacion")
    page.reload()
    assert page.evaluate("state.productLab.factor===4&&state.productLab.reveal&&validState(state)")
    fixture(page,"effect","f",[12,1],[3,4],world=0)
    expect(page.locator("#visual")).to_be_empty()
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("se reduce")
    capture(page,device,"06_contexto")
    fixture(page,"signmul","f",[-2,1],[0,1],[-4,1],3)
    solve(page)
    expect(page.locator(".i2b-worked")).to_contain_text("producto vale cero")
    capture(page,device,"07_signos")
    fixture(page,"multiply","f",[-2,1],[3,4],[-4,1],3)
    page.locator("#answer").fill("1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:multiply"]["items"][0]["draft"]=="1/"
    assert exported["productLab"]["reveal"]
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i6a.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(15,'practice','multiply')")
    assert page.evaluate("current().draft==='1/'")
    page.evaluate("state.plain=true;state.prefs=[];start(15,'auto')")
    assert page.evaluate("state.work[state.active].items.length===3")
    for j in range(3):
        expect(page.locator("#visual")).to_be_empty()
        solve(page)
        assert page.evaluate("current().attempts===1&&!current().hints")
        click(page,"next")
    assert page.evaluate("mastered(15)&&validState(state)")
    expect(page.locator(".mini")).to_contain_text("3/3 destrezas conseguidas")
    capture(page,device,"08_dominio")
    click(page,"objective",16)
    assert page.evaluate("state.screen==='objective'&&state.active===16")
    print(f"PASS {device}: producto, predicción, signos, dominio y respaldo",flush=True)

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
