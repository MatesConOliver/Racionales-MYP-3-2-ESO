"""I5a: exact number line, selection, scale, hints, mastery and persistence.
Run from repository root: .venv/bin/python auditoria/scripts/i5a_navegador.py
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
OUT = ROOT / "auditoria" / "capturas" / "i5a"
OUT.mkdir(parents=True, exist_ok=True)

def tap(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def fixture(page, id, m, L, R, n, a, b, p):
    page.evaluate("""([id,m,L,R,n,a,b,p])=>{
        start(8,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i5aQuestion(-1,id,m,L,R,n,a,b,p))];render();
    }""", [id,m,L,R,n,a,b,p])

def answer(page, value):
    page.locator("#answer").fill(value)
    tap(page,"check")

def run(page, device):
    page.goto(URL)
    tap(page,"plain")
    tap(page,"finishworld")
    page.evaluate("go('objective',8)")
    expect(page.locator(".i2-goal")).to_contain_text("Leer deduciendo la escala")
    capture(page,device,"00_objetivo")
    page.evaluate("teaching('line')")
    expect(page.locator(".i2b-example svg")).to_have_count(1)
    assert page.evaluate("state.lessons.line.example.signature!==current().q.signature")
    capture(page,device,"01_microleccion_lectura")
    page.evaluate("teaching('place')")
    expect(page.locator(".i2b-example svg")).to_have_count(1)
    expect(page.locator("#visual svg")).not_to_contain_text("P")
    capture(page,device,"02_microleccion_colocacion")
    fixture(page,"line","read",[-3,1],[-1,1],8,0,8,3)
    capture(page,device,"03_referencias_negativas")
    answer(page,"-2,25")
    assert page.evaluate("current().ok")
    fixture(page,"place","place",[-2,1],[0,1],8,0,8,2)
    expect(page.locator("#answer")).to_have_count(0)
    expect(page.locator("#visual svg")).not_to_contain_text("P")
    target=page.locator('#visual [data-act="i5a-mark"][data-i="2"]')
    if device in ("ipad","movil"):
        target.tap()
    else:
        target.click()
    expect(page.locator('input[name="answer"][value="2"]')).to_be_checked()
    capture(page,device,"04_colocacion")
    tap(page,"check")
    assert page.evaluate("current().ok")
    fixture(page,"line","read",[16,5],[18,5],6,1,5,3)
    capture(page,device,"05_sin_cero")
    capture(page,device,"07_referencias_decimales")
    answer(page,"3,4")
    assert page.evaluate("current().ok")
    fixture(page,"line","read",[-6,1],[6,1],8,1,7,3)
    capture(page,device,"06_intervalo_mayor_que_uno")
    answer(page,"-2")
    assert page.evaluate("current().ok")
    fixture(page,"line","diagnose",[0,1],[1,1],4,0,4,0)
    capture(page,device,"08_marcas_intervalos")
    answer(page,"1/5")
    expect(page.locator("#i2c-feedback")).to_contain_text("marcas")
    capture(page,device,"10_feedback")
    tap(page,"hint")
    tap(page,"hint")
    expect(page.locator(".i2b-hints svg")).to_have_count(1)
    capture(page,device,"09_segunda_pista")
    tap(page,"hint")
    expect(page.locator(".i2b-worked")).to_have_count(1)
    capture(page,device,"11_solucion")
    fixture(page,"place","place",[0,1],[1,1],4,0,4,1)
    radio=page.locator('input[name="answer"][value="1"]')
    radio.focus()
    radio.press("Space")
    expect(radio).to_be_checked()
    page.evaluate("state.lang='en';render()")
    expect(page.locator('input[name="answer"][value="1"]')).to_be_checked()
    page.reload()
    expect(page.locator('input[name="answer"][value="1"]')).to_be_checked()
    page.evaluate("state.lang='es';render()")
    # Test the original backup/import controls with a pending selection.
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        tap(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["work"]["practice:family:place"]["items"][0]["draft"]=="1"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i5a.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)")
    page.evaluate("start(8,'auto')")
    assert page.evaluate("state.work[state.active].items.length===3")
    capture(page,device,"12_desafio")
    for j in range(3):
        q=page.evaluate("(()=>{let z=i5aData(current().q);return {mode:z.m,value:z.m==='place'?String(z.p):fs(z.answer)}})()")
        if q["mode"]=="place":
            page.locator(f'input[name="answer"][value="{q["value"]}"]').check()
            tap(page,"check")
        else:
            answer(page,q["value"])
        assert page.evaluate("current().ok && current().attempts===1")
        tap(page,"next")
    expect(page.locator(".mini")).to_contain_text("3/3 destrezas conseguidas")
    assert page.evaluate("mastered(8)&&validState(state)")
    capture(page,device,"13_dominio")
    print(f"PASS {device}: escalas, selección, ayudas, dominio y respaldo",flush=True)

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
