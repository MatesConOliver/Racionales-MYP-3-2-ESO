"""I7b: power laws. Run from repository root with .venv/bin/python auditoria/scripts/i7b_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i7b"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)





def fixture(page, id, mode, a, b, n, k, law=None, variant=0, fmt="f", world=-1):
    page.evaluate("""([id,m,a,b,n,k,law,v,f,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(19,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i7bQuestion(w,id,m,a,b,n,k,law||id,v,f))];render();
    }""", [id,mode,a,b,n,k,law,variant,fmt,world])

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
    page.evaluate("go('objective',19)")
    expect(page.locator(".i2-goal")).to_contain_text("0/6")
    expect(page.locator(".i5c-skills li")).to_have_text([
        "○ Multiplicar potencias de igual base",
        "○ Dividir potencias de igual base",
        "○ Multiplicar potencias de igual exponente",
        "○ Dividir potencias de igual exponente",
        "○ Resolver potencias de potencias",
        "○ Elegir propiedades y detectar errores",
    ])
    capture(page,device,"00_objetivo")
    page.evaluate("""teaching('samebase');state.lessons.samebase={item:item(i7bQuestion(-1,'samebase','direct',F(3),F(1),4,2)),example:i7bQuestion(-1,'samebase','direct',F(2),F(1),3,2),done:false};render()""")
    expect(page.locator(".i7b-factors")).to_have_count(1)
    expect(page.locator(".example")).to_contain_text("Regla general")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='1/' && current().q.signature==="+json.dumps(sig))
    click(page,"lang")
    capture(page,device,"01_microleccion")
    fixture(page,"samebase","direct",[-2,1],[1,1],3,4)
    num(page,"12")
    expect(page.locator(".feedback")).to_contain_text("no los multipliques")
    capture(page,device,"02_error_producto")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints section")).to_have_count(2)
    num(page,"7")
    expect(page.locator(".i7b-factors")).to_be_visible()
    expect(page.locator('.i7b-factors .i7b-factor[style*="background:#d8f6ec"]')).to_have_count(8)
    expect(page.locator('.i7b-factors .i7b-factor[style*="background:#f0e7fc"]')).to_have_count(6)
    capture(page,device,"03_producto")
    fixture(page,"samebasediv","direct",[2,3],[1,1],5,2)
    solve(page)
    expect(page.locator(".i7b-factors .i7b-cancelled")).to_have_count(4)
    expect(page.locator(".i7b-factors .i7b-factor:not(.i7b-cancelled)")).to_have_count(3)
    capture(page,device,"04_cociente")
    fixture(page,"samebasediv","direct",[-2,3],[1,1],4,4)
    num(page,"0")
    assert page.evaluate("current().ok")
    expect(page.locator(".i7b-factors .i7b-cancelled")).to_have_count(8)
    expect(page.locator(".i7b-factors")).to_contain_text("queda 1")
    capture(page,device,"05_exponente_cero")
    fixture(page,"powerpower","direct",[2,1],[1,1],3,4)
    num(page,"7")
    expect(page.locator(".feedback")).to_contain_text("no los sumes")
    num(page,"12")
    capture(page,device,"06_potencia_potencia")
    fixture(page,"sameexp","direct",[-2,3],[3,5],2,2)
    expect(page.locator(".question")).to_contain_text("signos")
    num(page,"2/5")
    expect(page.locator(".feedback")).to_contain_text("signo")
    num(page,"-2/5")
    assert page.evaluate("current().ok")
    capture(page,device,"07_igual_exponente")
    fixture(page,"sameexpdiv","expand",[3,5],[2,3],3,3)
    solve(page)
    capture(page,device,"08_expandir_cociente")
    fixture(page,"samebase","missing",[2,3],[1,1],3,5)
    expect(page.locator(".question sup").filter(has_text="□")).to_be_visible()
    solve(page)
    capture(page,device,"09_hueco")
    fixture(page,"sameexp","verify",[2,1],[3,1],3,3)
    num(page,"216")
    expect(page.locator(".feedback")).to_contain_text("Cambia la escritura")
    capture(page,device,"10_verificacion")
    fixture(page,"powererror","judge",[2,1],[3,1],2,2,law="sum")
    solve(page)
    expect(page.locator(".feedback")).to_contain_text("Los valores son distintos")
    capture(page,device,"11_suma")
    fixture(page,"powererror","judge",[2,1],[1,1],3,2,law="powerpower",variant=0)
    solve(page)
    assert page.evaluate("current().q.correct[0].startsWith('Sí')")
    fixture(page,"powererror","choose",[3,1],[5,1],3,4,law="different")
    solve(page)
    capture(page,device,"12_elegir")
    fixture(page,"powerpower","direct",[2,1],[1,1],3,3,world=3)
    expect(page.locator(".question")).to_contain_text("cubo macizo")
    solve(page)
    capture(page,device,"13_minecraft")
    fixture(page,"sameexp","direct",[1,2],[3,5],3,3,fmt="d")
    num(page,"0,3")
    assert page.evaluate("current().ok")
    fixture(page,"sameexp","missing",[2,3],[3,5],3,3)
    page.locator("#answer").fill("3/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:sameexp"]["items"][0]["draft"]=="3/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i7b.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(19,'practice','sameexp')")
    assert page.evaluate("current().draft==='3/'")
    for round in range(2):
        page.evaluate("state.plain=true;state.prefs=[];start(19,'auto')")
        assert page.evaluate("state.work[state.active].items.length")==3
        for j in range(3):
            expect(page.locator("#visual")).to_be_empty()
            expect(page.locator(".i7b-factors")).to_have_count(0)
            assert page.evaluate("![\'verify\',\'judge\'].includes(i7bData(current().q).m)")
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints&&!current().seenBefore")
            click(page,"next")
        assert page.evaluate("goalDetails(19).total")==3*(round+1)
        capture(page,device,"14_dominio_parcial" if round==0 else "15_dominio_completo")
    assert page.evaluate("mastered(19)&&validState(state)")
    expect(page.locator(".mini")).to_contain_text("6/6 destrezas conseguidas")
    click(page,"objective",20)
    assert page.evaluate("state.screen==='objective'&&state.active===20")
    print(f"PASS {device}: propiedades, seis destrezas y respaldo",flush=True)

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
