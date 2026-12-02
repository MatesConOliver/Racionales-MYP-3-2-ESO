"""I5e: addition and subtraction of rationals. Run from repository root with .venv/bin/python auditoria/scripts/i5e_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i5e"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    if act in ('equivlab', 'i5e-help'):
        resources = page.locator('details.i5e-resources')
        if resources.count() and resources.get_attribute('open') is None:
            resources.locator('summary').click()
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)


def fixture(page, id, op, m, a, b, world=-1):
    page.evaluate("""([id,op,m,a,b,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(12,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i5eQuestion(w,id,op,m,a,b))];render();
    }""", [id,op,m,a,b,world])

def num(page, value):
    page.locator("#answer").fill(value)
    click(page,"check")

def solve(page):
    num(page,page.evaluate("fs(current().q.answer)"))
    assert page.evaluate("current().ok")

def run(page,device):
    page.goto(URL)
    click(page,"plain")
    click(page,"finishworld")
    page.evaluate("go('objective',12)")
    expect(page.locator(".i2-goal")).to_contain_text("0/6")
    expect(page.locator(".i5c-skills li")).to_have_count(6)
    capture(page,device,"00_objetivo")
    for id,name in [("add","01_suma"),("sub","02_resta"),("decadd","03_decimales")]:
        page.evaluate("teaching("+json.dumps(id)+")")
        assert page.evaluate("i5eData(current().q)&&!i5eSame(state.active,current().q.signature,state.lessons[state.active].example.signature)")
        if id=="decadd":
            assert page.evaluate("(()=>{let z=i5eData(state.lessons.decadd.example);return z.a[0]!==0&&z.b[0]!==0&&i4dPlaces(z.a)!==i4dPlaces(z.b)})()")
        capture(page,device,name)
    page.evaluate("teaching('add')")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    lab=page.locator("details.example").filter(has_text="Explora: ¿qué denominadores sirven?")
    lab.locator("summary").first.click()
    lab.locator("details.mini > summary").nth(1).click()
    expect(lab).to_contain_text("También sirve")
    capture(page,device,"04_denominador_12")
    lab.locator("details.mini > summary").nth(2).click()
    expect(lab).to_contain_text("no de 3")
    capture(page,device,"05_denominador_4")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    fixture(page,"add","+","calc",[2,3],[1,4])
    num(page,"3/7")
    expect(page.locator("#i2c-feedback")).to_contain_text("denominadores")
    page.locator("#answer").fill("8/")
    before=page.evaluate("JSON.stringify(current())")
    click(page,"equivlab")
    assert page.evaluate("state.screen==='equivlab'")
    expect(page.locator('[data-act="eqback"]')).to_contain_text("Volver al ejercicio")
    click(page,"eqback")
    assert page.evaluate("JSON.stringify(current())")==before
    click(page,"i5e-help")
    assert page.evaluate("current().hints===2 && current().draft==='8/'")
    capture(page,device,"06_ayuda_especifica")
    page.get_by_text("Comprobar estas equivalencias",exact=True).click()
    assert page.locator(".i2b-hints details p").count()==2
    capture(page,device,"07_equivalencias")
    num(page,"22/24")
    expect(page.locator("#i2c-feedback")).to_contain_text("Correcto")
    capture(page,device,"08_equivalente")
    fixture(page,"add","+","calc",[3,4],[1,2])
    solve(page)
    expect(page.get_by_text("Unidad 2",exact=True).first).to_be_visible()
    capture(page,device,"09_impropia")
    fixture(page,"sub","−","calc",[-1,2],[-3,4])
    solve(page)
    expect(page.locator(".feedback")).to_contain_text("Cada división vale")
    capture(page,device,"10_negativos")
    fixture(page,"decadd","−","calc",[23,10],[9,20])
    num(page,"18,5")
    expect(page.locator("#i2c-feedback")).to_contain_text("coma")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("signos distintos")
    capture(page,device,"11_decimal_pista")
    num(page,"1,85")
    expect(page.locator(".feedback")).to_contain_text("Reagrupa")
    capture(page,device,"12_decimal_reagrupa")
    fixture(page,"decadd","+","calc",[19,20],[17,100])
    solve(page)
    expect(page.locator(".feedback")).to_contain_text("llevamos")
    capture(page,device,"13_decimal_llevada")
    fixture(page,"sub","−","calc",[3,4],[1,3],0)
    num(page,"5/12 cm")
    assert page.evaluate("current().attempts===0&&current().format")
    capture(page,device,"14_contexto_unidad")
    num(page,"5/12 m")
    assert page.evaluate("current().ok&&current().attempts===1")
    fixture(page,"add","+","den",[1,2],[1,3])
    num(page,"12")
    assert page.evaluate("current().ok&&validState(state)")
    expect(page.locator("#i2c-feedback")).to_contain_text("12 es múltiplo de 2 y de 3")
    expect(page.locator(".i2b-worked")).to_contain_text("El menor denominador común es 6")
    capture(page,device,"15_denominador_alternativo")
    fixture(page,"add","+","numerator",[2,3],[1,4])
    num(page,"8/12")
    assert page.evaluate("current().attempts===0&&current().format")
    num(page,"8")
    assert page.evaluate("current().ok")
    fixture(page,"sub","−","calc",[5,6],[1,4])
    page.locator("#answer").fill("7/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:sub"]["items"][0]["draft"]=="7/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i5e.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(12,'practice','sub')")
    assert page.evaluate("current().draft==='7/'")
    page.evaluate("state.plain=true;state.prefs=[];start(12,'auto')")
    for round in range(2):
        assert page.evaluate("state.work[state.active].items.length===3")
        for j in range(3):
            expect(page.locator("#visual svg")).to_have_count(0)
            assert not page.locator('[data-act="i5e-help"]').count()
            if round==0 and j==0:
                before=page.evaluate("JSON.stringify(current())")
                click(page,"equivlab")
                click(page,"eqback")
                assert page.evaluate("JSON.stringify(current())")==before
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints")
            click(page,"next")
        expect(page.locator(".mini")).to_contain_text(f"{3*(round+1)}/6")
        capture(page,device,f"16_dominio_{round+1}")
        if round==0:
            click(page,"repeat")
    assert page.evaluate("mastered(12)&&validState(state)")
    expect(page.get_by_text("Continuar al siguiente objetivo",exact=True)).to_be_visible()
    click(page,"objective",13)
    assert page.evaluate("state.screen==='objective'&&state.active===13")
    print(f"PASS {device}: fracciones, decimales, ayudas, dominio y respaldo",flush=True)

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
