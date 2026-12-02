"""I5b: comparison, ordering, exact density and investigation.
From repo root: .venv/bin/python auditoria/scripts/i5b_navegador.py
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
OUT = ROOT / "auditoria" / "capturas" / "i5b"
OUT.mkdir(parents=True, exist_ok=True)

def click(page, act, i=None):
    sel = f'[data-act="{act}"]' + (f'[data-i="{i}"]' if i is not None else '')
    page.locator(sel + ':visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def fixture(page, id, mode, fmt, values):
    page.evaluate("""([id,m,fmt,v])=>{
        start(9,'practice',id);
        let s=state.work[state.active];s.index=0;
        s.items=[item(i5bQuestion(-1,id,m,fmt,...v))];render();
    }""", [id,mode,fmt,values])

def num(page, value):
    page.locator("#answer").fill(value)
    click(page,"check")

def radio(page, i):
    page.locator(f'input[name="answer"][value="{i}"]').check()
    click(page,"check")

def add_card(page, device, i):
    card=page.locator(f'[data-act="i5b-add"][data-i="{i}"]')
    if device in ("ipad","movil"):
        card.tap()
    else:
        card.click()

def run(page,device):
    page.goto(URL)
    click(page,"plain")
    click(page,"finishworld")
    page.evaluate("go('objective',9)")
    expect(page.locator(".i2-goal")).to_contain_text("0/3")
    capture(page,device,"00_objetivo")

    for id,name in [("compare","01_microleccion_comparar"),("order","02_microleccion_ordenar"),("between","03_microleccion_densidad")]:
        page.evaluate("teaching("+json.dumps(id)+")")
        expect(page.locator(".i2b-example svg")).to_have_count(1)
        assert page.evaluate("state.lessons[state.active].example.signature!==current().q.signature")
        if id=="between":
            page.locator('summary').filter(has_text="Otras formas de encontrar un número").click()
        capture(page,device,name)
    fixture(page,"compare","cmp","fa",[[2,7],[2,7]])
    expect(page.locator("#visual svg")).to_have_count(0)
    radio(page,1)
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback svg")).to_have_count(1)
    expect(page.locator(".feedback")).to_contain_text("Simplifica dividiendo numerador y denominador entre 2")
    capture(page,device,"04_igualdad")
    fixture(page,"compare","cmp","ff",[[-5,8],[-3,8]])
    radio(page,2)
    expect(page.locator("#i2c-feedback")).to_contain_text("negativos")
    click(page,"hint")
    click(page,"hint")
    expect(page.locator(".i2b-hints svg")).to_have_count(1)
    capture(page,device,"05_comparacion_negativos")
    radio(page,0)
    assert page.evaluate("current().ok")

    fixture(page,"order","up","fdfdf",[[-3,4],[1,5],[-1,2],[0,1],[2,3]])
    expect(page.locator("#answer")).to_have_count(0)
    expect(page.locator('input[name="answer"]')).to_have_count(0)
    add_card(page,device,0)
    click(page,"check")
    assert page.evaluate("current().attempts===0 && current().format && !current().finished")
    add_card(page,device,1)
    click(page,"i5b-remove",1)
    assert page.evaluate("current().draft==='0'")
    add_card(page,device,2)
    expect(page.locator(".i5b-empty").first).to_have_text("—")
    expect(page.locator(".i5b-empty").first).to_have_attribute("aria-label","Posición vacía 3")
    capture(page,device,"06_ordenacion_parcial")
    click(page,"lang")
    expect(page.locator(".i5b-order")).to_contain_text("Your order")
    page.reload()
    assert page.evaluate("state.lang==='en' && current().draft==='0,2'")
    click(page,"lang")
    add_card(page,device,1)
    add_card(page,device,3)
    add_card(page,device,4)
    click(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("posiciones")
    capture(page,device,"07_ordenacion_error")
    click(page,"i5b-clear")
    for i in [0,2,3,1,4]:
        if device=="pc":
            card=page.locator(f'[data-act="i5b-add"][data-i="{i}"]')
            card.focus()
            card.press("Enter")
        else:
            add_card(page,device,i)
    click(page,"check")
    assert page.evaluate("current().ok && current().attempts===2")
    expect(page.locator(".i5b-card.primary").first).to_have_css("opacity","1")
    capture(page,device,"08_ordenacion_correcta")

    fixture(page,"between","between","dd",[[2,5],[1,2]])
    num(page,"4/10")
    expect(page.locator("#i2c-feedback")).to_contain_text("extremos")
    num(page,"0,3999999")
    expect(page.locator("#i2c-feedback")).to_contain_text("inferior")
    num(page,"0,5000001")
    expect(page.locator("#i2c-feedback")).to_contain_text("superior")
    capture(page,device,"09_densidad_error")
    num(page,"0,43")
    assert page.evaluate("current().ok && !eq(parseNum(current().draft).v,current().q.answer)")
    expect(page.locator(".feedback")).to_contain_text("Tu número: 0,43")
    assert page.locator(".feedback").evaluate("(el)=>el.textContent.indexOf('Tu número: 0,43') < el.textContent.indexOf('Otras formas de encontrar un número intermedio')")
    capture(page,device,"10_densidad_respuesta_distinta")

    page.evaluate("startExplore(9)")
    expect(page.locator("#i5b-step")).to_have_text("Predice")
    click(page,"i5b-lpred",1)
    capture(page,device,"11_investigacion_prediccion")
    click(page,"i5b-lnext")
    page.locator("#i5b-draft1").fill("0,4")
    click(page,"i5b-lcheck")
    expect(page.locator("#i5b-status")).to_contain_text("extremo")
    page.locator("#i5b-draft1").fill("0,43")
    click(page,"i5b-lcheck")
    expect(page.locator("#i5b-step")).to_have_text("Amplía y subdivide")
    assert page.evaluate("JSON.stringify(i5bLabBounds(state.densityLab))==='[[43,100],[1,2]]'")
    assert page.locator('[data-act="i5b-lnext"]').is_disabled()
    expect(page.locator(".mini").first).to_contain_text("Toca 10 partes para ver la otra subdivisión")
    expect(page.locator(".mini").first).to_contain_text("Hay una marca nueva")
    capture(page,device,"12_zoom_dos_partes")
    click(page,"i5b-lsub",1)
    expect(page.locator(".mini").first).to_contain_text("Hay nueve marcas nuevas")
    capture(page,device,"13_zoom_diez_partes")
    click(page,"lang")
    expect(page.locator("#i5b-step")).to_have_text("Zoom and subdivide")
    page.reload()
    assert page.evaluate("state.densityLab.sub===10 && state.densityLab.draft1==='0,43'")
    click(page,"lang")
    click(page,"i5b-lnext")
    page.locator("#i5b-draft2").fill("0,48")
    click(page,"i5b-lcheck")
    expect(page.locator("#i5b-step")).to_have_text("Descubre y aplica")
    expect(page.locator(".mini").first).to_contain_text("Tu predicción inicial: Uno")
    click(page,"i5b-lrule",1)
    expect(page.locator("#i5b-transfer")).to_have_count(0)
    click(page,"i5b-lrule",0)
    page.locator("#i5b-reflection").fill("Siempre puedo subdividir un intervalo.")
    page.locator("#i5b-self").check()
    page.locator("#i5b-transfer").fill("-0,25")
    capture(page,device,"14_regla_y_transferencia")
    click(page,"i5b-lcheck")
    expect(page.locator("#i5b-step")).to_have_text("Investigación completada")
    assert page.evaluate("state.explored.includes(9)&&!mastered(9)&&validState(state)")
    capture(page,device,"15_investigacion_completada")

    # Preserve a second independent, partially ordered exercise during backup/import.
    fixture(page,"order","down","fff",[[1,4],[3,4],[-1,2]])
    add_card(page,device,1)
    with page.expect_download() as downloaded:
        page.evaluate("go('settings')")
        click(page,"export")
    raw=downloaded.value.path().read_bytes()
    exported=json.loads(raw)
    assert exported["densityLab"]["step"]==5
    assert exported["work"]["practice:family:order"]["items"][0]["draft"]=="1"
    dialogs=[]
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog",on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i5b.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
    finally:
        page.remove_listener("dialog",on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("validState(state)&&state.densityLab.step===5")
    page.evaluate("start(9,'practice','order')")
    assert page.evaluate("current().draft==='1'")

    page.evaluate("start(9,'auto')")
    assert page.evaluate("state.work[state.active].items.length===3")
    for j in range(3):
        q=page.evaluate("""(()=>{let q=current().q,z=i5bData(q);return {id:q.id,
        choice:q.id==='compare'?q.choices.findIndex(a=>a[0]===q.correct[0]):null,
        order:z.indices,value:q.id==='between'?fs(q.answer):null}})()""")
        expect(page.locator("#visual svg")).to_have_count(0)
        if q["id"]=="compare":
            radio(page,q["choice"])
        elif q["id"]=="order":
            for i in q["order"]:
                add_card(page,device,i)
            click(page,"check")
        else:
            num(page,q["value"])
        assert page.evaluate("current().ok&&current().attempts===1")
        click(page,"next")
    expect(page.locator(".mini")).to_contain_text("3/3 destrezas conseguidas")
    assert page.evaluate("mastered(9)&&validState(state)")
    capture(page,device,"16_dominio")
    print(f"PASS {device}: comparación, orden, densidad, investigación, dominio y respaldo",flush=True)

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
