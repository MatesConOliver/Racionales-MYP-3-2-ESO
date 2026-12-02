"""I7c: patterns and square roots. Run from repository root with .venv/bin/python auditoria/scripts/i7c_navegador.py"""
from pathlib import Path
import json
import os
import shutil
import traceback
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i7c"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)





def fixture(page,id,mode,a,n=2,fmt="f",scale=1,world=-1):
    page.evaluate("""([id,m,a,n,f,scale,w])=>{
        state.plain=w<0;state.prefs=w<0?[]:[w];start(20,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i7cQuestion(w,id,m,a,n,f,scale))];render();
    }""",[id,mode,a,n,fmt,scale,world])

def num(page,value):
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
    page.evaluate("go('objective',20)")
    expect(page.locator(".i2-goal")).to_contain_text("0/5")
    capture(page,device,"00_objetivo")
    page.evaluate("""teaching('root');state.lessons.root={item:item(i7cQuestion(-1,'root','calc',F(7,11))),example:i7cQuestion(-1,'root','calc',F(3,4)),done:false};render()""")
    expect(page.locator(".i7c-square")).to_be_visible()
    expect(page.locator("msqrt").first).to_be_visible()
    expect(page.locator(".i7c-square")).to_contain_text("9 de 16 casillas")
    capture(page,device,"01_microleccion")
    page.locator("#answer").fill("1/")
    sig=page.evaluate("current().q.signature")
    page.locator(".i7c-model summary").click()
    click(page,"i7c-model",0)
    width1=float(page.locator(".i7c-model .i7c-filled-square").first.get_attribute("width"))
    click(page,"i7c-model",1)
    width2=float(page.locator(".i7c-model .i7c-filled-square").first.get_attribute("width"))
    assert abs(width2/width1-1.5)<1e-8
    assert page.evaluate("current().draft==='1/'&&current().q.signature==="+json.dumps(sig))
    capture(page,device,"02_modelo")
    for _ in range(3):
        click(page,"i7c-model",-1)
    expect(page.locator(".i7c-model")).to_contain_text("9 de 16 casillas")
    capture(page,device,"02b_modelo_fraccion")
    click(page,"lang")
    page.reload()
    assert page.evaluate("state.lang==='en'&&current().draft==='1/'&&current().q.signature==="+json.dumps(sig))
    assert page.evaluate("Number.isInteger(state.lessons.root.i7cModel)")
    click(page,"lang")
    for mode,a,n,name in [
        ("predict",[1,2],2,"03_disminucion"),
        ("predict",[3,2],2,"04_crecimiento"),
        ("complete",[2,3],4,"05_completar"),
        ("predict",[-1,1],2,"06_alternancia"),
    ]:
        fixture(page,"pattern",mode,a,n)
        expect(page.locator(".i7c-pattern")).to_have_count(0)
        solve(page)
        expect(page.locator(".i7c-pattern")).to_be_visible()
        capture(page,device,name)
    fixture(page,"root","calc",[12,1])
    num(page,"72")
    expect(page.locator(".feedback")).to_contain_text("No dividas entre 2")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i7c-square")).to_be_visible()
    expect(page.locator(".i7c-square")).to_contain_text("Lado: ?")
    expect(page.locator(".i2b-hints")).to_contain_text("entre 10 y 15")
    capture(page,device,"07_ayuda")
    num(page,"12")
    assert page.evaluate("current().ok")
    capture(page,device,"08_raiz_entera")
    fixture(page,"root","calc",[2,3],scale=2)
    num(page,"2/9")
    assert not page.evaluate("current().ok")
    solve(page)
    expect(page.locator(".i7c-square")).to_contain_text("4 de 9 casillas")
    expect(page.locator("mfrac > msqrt").first).to_be_visible()
    capture(page,device,"09_raiz_fraccion")
    fixture(page,"root","calc",[3,10],fmt="d")
    num(page,"0,3")
    assert page.evaluate("current().ok")
    expect(page.locator(".i7c-square")).to_contain_text("9 de 100 casillas")
    capture(page,device,"10_raiz_decimal")
    fixture(page,"root","reverse",[3,5])
    solve(page)
    expect(page.locator(".i7c-square")).to_contain_text("Del lado al área")
    capture(page,device,"11_radicando")
    for mode,a,name in [
        ("both",[7,1],"12_dos_numeros"),
        ("negative",[5,1],"13_signo_exterior"),
        ("square",[5,1],"14_cuadrado_negativo"),
    ]:
        fixture(page,"rootmeaning",mode,a)
        solve(page)
        capture(page,device,name)
    fixture(page,"root","calc",[9,1],world=3)
    num(page,"9 bloques")
    assert page.evaluate("current().ok")
    expect(page.locator(".i7c-square")).to_contain_text("81 bloques en una capa")
    capture(page,device,"15_minecraft")
    page.evaluate("""i7cEstimate();state.work['practice:i7c-estimate'].items=[item(i7cQuestion(-1,'root','estimate',F(30)))];state.work['practice:i7c-estimate'].index=0;render()""")
    before=page.evaluate("JSON.stringify(state.errors)")
    right=page.evaluate("current().q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(current().q.correct))")
    wrong=(right+1)%page.evaluate("current().q.choices.length")
    page.locator(f'input[name="answer"][value="{wrong}"]').check()
    click(page,"check")
    assert not page.evaluate("current().ok")
    solve(page)
    assert page.evaluate("i7cGoal().total===0&&JSON.stringify(state.errors)==="+json.dumps(before))
    expect(page.locator(".i7c-estimate-picture")).to_be_visible()
    capture(page,device,"16_estimacion")
    page.evaluate("state.plain=true;state.prefs=[];startExplore(20)")
    assert page.evaluate("state.work[state.active].items.length===8")
    solve(page)
    click(page,"next")
    page.locator("#answer").fill("1/")
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["explore:20"]["items"][1]["draft"]=="1/"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i7c.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("startExplore(20)")
    assert page.evaluate("current().draft==='1/'&&state.work[state.active].index===1")
    expect(page.locator(".i7c-phases")).to_contain_text("Fase 1/5")
    capture(page,device,"17_investigacion")
    for j in range(1,8):
        solve(page)
        click(page,"next")
    assert page.evaluate("i7cGoal().total===0&&validState(state)")
    expect(page.locator(".i7c-explore-conclusion")).to_contain_text("Base −1")
    capture(page,device,"18_investigacion_completa")
    for length,total,name in [(3,3,"19_dominio_parcial"),(2,5,"20_dominio_completo")]:
        if total==3:
            click(page,"start",20)
        else:
            click(page,"repeat")
        assert page.evaluate("state.work[state.active].items.length")==length
        for j in range(length):
            expect(page.locator("#visual")).to_be_empty()
            expect(page.locator(".i7c-square,.i7c-pattern")).to_have_count(0)
            assert page.evaluate("i7cCredit(i7cData(current().q))")
            solve(page)
            assert page.evaluate("current().attempts===1&&!current().hints&&!current().seenBefore")
            click(page,"next")
        assert page.evaluate("i7cGoal().total")==total
        capture(page,device,name)
    assert page.evaluate("mastered(20)&&validState(state)")
    expect(page.locator(".mini").filter(has_text="5/5 destrezas conseguidas")).to_be_visible()
    print(f"PASS {device}: patrones, raíces, investigación, cinco destrezas y respaldo",flush=True)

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
    if failures:
        raise SystemExit(1)

if __name__=="__main__":
    main()
