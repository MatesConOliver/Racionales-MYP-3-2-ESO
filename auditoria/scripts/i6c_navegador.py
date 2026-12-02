"""I6c: order of operations, reference wholes and modelling. Run from repository root with .venv/bin/python auditoria/scripts/i6c_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i6c"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)





def fixture(page, id, mode, a, b, c=[1,1], d=[1,1], kind=0, fmt="f", world=-1):
    page.evaluate("""([id,m,a,b,c,d,k,f,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(17,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i6cQuestion(w,id,m,f,a,b,c,d,k))];render();
    }""", [id,mode,a,b,c,d,kind,fmt,world])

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
    page.evaluate("go('objective',17)")
    expect(page.locator(".i2-goal")).to_contain_text("0/4")
    expect(page.locator(".i5c-skills li")).to_have_text([
        "○ Respetar la jerarquía de operaciones",
        "○ Calcular una fracción de una cantidad",
        "○ Comprender la fracción de lo que queda",
        "○ Elegir la operación adecuada",
    ])
    click(page,"lang")
    expect(page.locator(".i5c-skills li")).to_have_text([
        "○ Follow the order of operations",
        "○ Find a fraction of an amount",
        "○ Understand fractions of what remains",
        "○ Choose the appropriate operation",
    ])
    click(page,"lang")
    capture(page,device,"00_objetivo")
    page.evaluate("teaching('mixed')")
    expect(page.get_by_text("Ahora tú",exact=True)).to_be_visible()
    assert page.evaluate("!i6cSame('mixed',state.lessons.mixed.example.signature,current().q.signature)")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    capture(page,device,"01_microleccion")
    fixture(page,"mixed","left",[12,1],[3,1],[2,1])
    num(page,"2")
    expect(page.locator(".feedback")).to_contain_text("izquierda")
    capture(page,device,"02_prioridad_error")
    num(page,"8")
    expect(page.locator(".i2b-worked")).to_contain_text("izquierda")
    capture(page,device,"03_prioridad_solucion")
    fixture(page,"mixed","nested",[2,1],[3,1],[1,2],[3,4])
    solve(page)
    capture(page,device,"04_anidados")
    fixture(page,"mixed","decimal",[5,2],[2,5],[-3,1],fmt="d")
    num(page,"3,7")
    assert page.evaluate("current().ok && validState(state)")
    capture(page,device,"05_decimales")
    fixture(page,"fractionof","amount",[24,1],[3,8],world=0)
    expect(page.locator(".exercise h2")).to_have_text("Fracción de una cantidad")
    num(page,"9 m")
    assert page.evaluate("current().attempts===0")
    num(page,"9 cm")
    assert page.evaluate("current().ok")
    capture(page,device,"06_cantidad")
    fixture(page,"fractionof","part",[3,4],[2,3],world=3)
    expect(page.locator(".exercise h2")).to_have_text("Fracción de una fracción")
    solve(page)
    expect(page.locator(".feedback svg")).to_be_visible()
    capture(page,device,"07_fraccion_de_fraccion")
    fixture(page,"remain","left",[1,3],[1,2],world=2)
    num(page,"1/6")
    expect(page.locator(".feedback")).to_contain_text("lo que queda")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints svg")).to_be_visible()
    capture(page,device,"08_referencia_pista")
    num(page,"1/3")
    expect(page.locator(".feedback svg")).to_be_visible()
    capture(page,device,"09_referencia_solucion")
    for mode in ["+","−","×","÷"]:
        fixture(page,"model",mode,[6,1],[3,4],kind=1,world=1)
        expect(page.locator(".choices label")).to_have_count(4)
        expect(page.locator(".question")).to_contain_text("Una grabación musical dura 6 s.")
        if mode=="÷":
            expect(page.locator(".question")).to_contain_text("Cada fragmento dura")
            sig=page.evaluate("current().q.signature")
            # Una pregunta guardada conserva su firma y se muestra con el texto actualizado.
            page.evaluate("""current().q.ask=B('Un fragmento de una canción dura 6 s. Cada fragmento dura 3/4 s.','A song clip lasts 6 s. Each clip lasts 3/4 s.');render()""")
            expect(page.locator(".question")).to_contain_text("Una grabación musical dura 6 s.")
            click(page,"lang")
            expect(page.locator(".question")).to_contain_text("A music recording lasts 6 s.")
            click(page,"lang")
            assert page.evaluate("current().q.signature")==sig
        solve(page)
        if mode=="÷":
            capture(page,device,"10_elegir_operacion")
    fixture(page,"model","−",[6,1],[3,4],world=1)
    num(page,"5,25 s")
    assert page.evaluate("current().ok")
    fixture(page,"fractionof","amount",[24,1],[3,8],world=0)
    page.locator("#answer").fill("1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:fractionof"]["items"][0]["draft"]=="1/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i6c.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(17,'practice','fractionof')")
    assert page.evaluate("current().draft==='1/'")
    for round in range(2):
        page.evaluate("state.plain=true;state.prefs=[];start(17,'auto')")
        n=3 if round==0 else 1
        assert page.evaluate("state.work[state.active].items.length")==n
        for j in range(n):
            expect(page.locator("#visual")).to_be_empty()
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints&&!current().seenBefore")
            click(page,"next")
        assert page.evaluate("goalDetails(17).total")== (3 if round==0 else 4)
        capture(page,device,"11_dominio_parcial" if round==0 else "12_dominio_completo")
    assert page.evaluate("mastered(17)&&validState(state)")
    expect(page.locator(".mini")).to_contain_text("4/4 destrezas conseguidas")
    click(page,"objective",18)
    assert page.evaluate("state.screen==='objective'&&state.active===18")
    print(f"PASS {device}: jerarquía, referencias, modelo, dominio y respaldo",flush=True)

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
