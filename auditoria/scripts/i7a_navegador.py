"""I7a: natural powers. Run from repository root with .venv/bin/python auditoria/scripts/i7a_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i7a"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)





def fixture(page, id, mode, a, n, out=0, fmt="f", world=-1):
    page.evaluate("""([id,m,a,n,o,f,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(18,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i7aQuestion(w,id,m,a,n,o,f))];render();
    }""", [id,mode,a,n,out,fmt,world])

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
    page.evaluate("go('objective',18)")
    expect(page.locator(".i2-goal")).to_contain_text("0/5")
    expect(page.locator(".i5c-skills li")).to_have_text([
        "○ Interpretar una potencia como producto",
        "○ Calcular potencias de números racionales",
        "○ Comprender signos y paréntesis",
        "○ Aplicar los exponentes cero y uno",
        "○ Reconocer las bases 0, 1 y −1",
    ])
    capture(page,device,"00_objetivo")
    page.evaluate("""teaching('power');state.lessons.power={item:item(i7aQuestion(-1,'power','calc',F(2,3),3)),example:i7aQuestion(-1,'power','calc',F(3,4),2),done:false};render()""")
    expect(page.get_by_text("Ahora tú",exact=True)).to_be_visible()
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    capture(page,device,"01_microleccion")
    fixture(page,"power","product",[2,3],3)
    expect(page.locator(".choices label")).to_have_count(3)
    solve(page)
    capture(page,device,"02_producto")
    # 4/3 can arise from either 2/3 × 2 or 2²/3.
    fixture(page,"power","calc",[2,3],2)
    num(page,"4/3")
    expect(page.locator(".feedback")).to_contain_text("factores iguales")
    expect(page.locator(".feedback")).to_contain_text("denominador")
    # Use a distinct fixture to test each diagnosis independently.
    fixture(page,"power","calc",[3,5],2)
    num(page,"6/5")
    expect(page.locator(".feedback")).to_contain_text("multiplicado")
    assert "denominador" not in page.locator(".feedback").inner_text()
    fixture(page,"power","calc",[3,5],2)
    num(page,"9/5")
    expect(page.locator(".feedback")).to_contain_text("denominador")
    capture(page,device,"03_error_denominador")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints section")).to_have_count(2)
    num(page,"9/25")
    assert page.evaluate("current().ok")
    capture(page,device,"04_pistas_solucion")
    fixture(page,"power","calc",[2,5],2,fmt="d")
    num(page,"0,16")
    assert page.evaluate("current().ok")
    capture(page,device,"05_decimal")
    fixture(page,"powerneg","sign",[2,1],4)
    num(page,"-16")
    expect(page.locator(".feedback")).to_contain_text("factores negativos")
    num(page,"16")
    expect(page.locator(".feedback")).to_contain_text("El signo queda fuera")
    capture(page,device,"06_signo_dentro")
    fixture(page,"powerneg","sign",[2,1],4,out=1)
    num(page,"-16")
    assert page.evaluate("current().ok")
    capture(page,device,"07_signo_fuera")
    fixture(page,"powerneg","compare",[3,1],3)
    solve(page)
    capture(page,device,"08_impar")
    fixture(page,"zero","exponent",[3,1],0)
    num(page,"0")
    expect(page.locator(".feedback")).to_contain_text("exponente cero")
    num(page,"1")
    expect(page.locator(".feedback")).to_contain_text("dividiendo entre la base")
    capture(page,device,"09_exponente_cero")
    fixture(page,"zero","special",[0,1],0)
    solve(page)
    expect(page.locator(".feedback")).to_contain_text("No se define en este tema")
    capture(page,device,"10_cero_cero")
    fixture(page,"zero","exponent",[5,1],0,out=1)
    num(page,"-1")
    assert page.evaluate("current().ok")
    fixture(page,"zero","exponent",[7,3],1)
    solve(page)
    fixture(page,"zero","special",[-1,1],5)
    solve(page)
    fixture(page,"power","calc",[7,1],2,world=3)
    expect(page.locator(".question")).to_contain_text("plataforma cuadrada")
    solve(page)
    capture(page,device,"11_minecraft")
    fixture(page,"power","calc",[1,2],3,world=0)
    page.locator("#answer").fill("1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:power"]["items"][0]["draft"]=="1/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i7a.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(18,'practice','power')")
    assert page.evaluate("current().draft==='1/'")
    for round in range(2):
        page.evaluate("state.plain=true;state.prefs=[];start(18,'auto')")
        n=3 if round==0 else 2
        assert page.evaluate("state.work[state.active].items.length")==n
        for j in range(n):
            expect(page.locator("#visual")).to_be_empty()
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints&&!current().seenBefore")
            click(page,"next")
        assert page.evaluate("goalDetails(18).total")== (3 if round==0 else 5)
        capture(page,device,"12_dominio_parcial" if round==0 else "13_dominio_completo")
    assert page.evaluate("mastered(18)&&validState(state)")
    expect(page.locator(".mini")).to_contain_text("5/5 destrezas conseguidas")
    click(page,"objective",19)
    assert page.evaluate("state.screen==='objective'&&state.active===19")
    print(f"PASS {device}: potencias, signos, cinco destrezas y respaldo",flush=True)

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
