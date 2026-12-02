"""I3c · Divisores sistemáticos y recuento de figuras.
Desde la raíz: .venv/bin/python auditoria/scripts/i3c_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i3c"
OUT.mkdir(parents=True, exist_ok=True)

def tap(page, action):
    page.locator(f'[data-act="{action}"]:visible').first.click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def fixture(page, expression, id):
    page.evaluate("""([expression,id]) => {
        let q=eval(expression);q.id=id;q.signature=coreSig(q);
        if(state.screen==='learn')state.lessons[id].item=item(q);
        else state.work[state.active].items[state.work[state.active].index]=item(q);
        render();
    }""", [expression,id])

def run(page, device):
    page.goto(URL)
    tap(page,"plain")
    tap(page,"finishworld")
    page.locator('[data-act="space"][data-i="0"]:visible').click()
    page.locator('[data-act="objective"][data-i="2"]:visible').click()
    tap(page,"learnfirst")
    fixture(page,"factorsQ(-1,72)","factors")
    page.evaluate("""() => {let e=factorsQ(-1,12);e.id='factors';e.signature=coreSig(e);
        state.lessons.factors.example=e;render()}""")
    expect(page.locator(".i3-example .i3c-prime-tree")).to_be_visible()
    expect(page.locator(".i3-example .i3c-power-table td")).to_have_count(6)
    expect(page.locator("textarea#answer")).to_be_visible()
    expect(page.locator("#answer")).to_have_attribute("placeholder","")
    assert page.locator("#answer").evaluate("el=>el.clientWidth>=el.parentElement.clientWidth-4 || el.clientWidth>=el.parentElement.clientWidth*0.9")
    expect(page.locator("#visual .i3c-prime-tree")).to_have_count(0)
    capture(page,device,"01_divisores")
    page.locator("#visual .i3c-tool summary").click()
    page.locator("#i3c-factor").focus()
    page.locator("#i3c-factor").select_option(value="5")
    expect(page.locator("#i3c-factor-result")).to_contain_text("resto 2")
    expect(page.locator("#i3c-factor")).to_be_focused()
    page.locator("#i3c-factor").select_option(value="8")
    expect(page.locator("#i3c-factor-result")).to_have_text("8 × 9 = 72")
    page.locator("#answer").fill("1 2 3 4 5 6 6 8 9 12 18 24 36")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("5 no divide")
    expect(page.locator("#i2c-feedback")).to_contain_text("repetidos")
    expect(page.locator("#i2c-feedback")).to_contain_text("Faltan")
    assert page.locator("#i2c-feedback").evaluate("el=>el.textContent.split('\\n').length===3 && getComputedStyle(el).whiteSpace==='pre-line'")
    assert page.evaluate("current().attempts===1 && !current().finished")
    capture(page,device,"02_feedback_divisores")
    snapshot=page.evaluate("JSON.stringify(current())")
    tap(page,"lang")
    expect(page.locator("#i3c-factor")).to_have_value("8")
    expect(page.locator("#i2c-feedback")).to_contain_text("Some factors are missing")
    page.reload()
    assert page.evaluate("JSON.stringify(current())")==snapshot
    tap(page,"lang")
    tap(page,"hint")
    tap(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("escribe también el cociente")
    page.locator("#answer").fill("72; 36; 24; 18; 12; 9; 8; 6; 4; 3; 2; 1")
    tap(page,"check")
    assert page.evaluate("current().ok && state.lessons.factors.done && !record('factors').auto.length")
    expect(page.locator(".feedback .i3c-power-table td")).to_have_count(12)
    expect(page.locator(".feedback .i3c-prime-tree")).to_be_visible()
    capture(page,device,"03_solucion_72")

    # Square number: a repeated square-root factor is not two different divisors.
    page.evaluate("start(2,'practice','factors')")
    fixture(page,"factorsQ(-1,36)","factors")
    page.locator("#answer").fill("1 2 3 4 6 6 9 12 18 36")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("repetidos")
    page.locator("#answer").fill("1 2 3 4 6 9 12 18 36")
    tap(page,"check")
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback")).to_contain_text("escríbelos una sola vez")

    # Size and position can be chosen with keyboard-compatible controls.
    page.evaluate("teaching('rect')")
    fixture(page,"rectQ(-1,3,4)","rect")
    expect(page.locator(".i3-example .i3c-rect-table")).to_be_visible()
    expect(page.locator("#visual .i3c-rect-table")).to_have_count(0)
    page.locator("#i3c-pick-1").select_option(value="2")
    expect(page.locator("#i3c-pick-1")).to_have_value("2")
    page.locator("#i3c-pick-2").focus()
    page.locator("#i3c-pick-2").select_option(value="2")
    expect(page.locator("#i3c-pick-2")).to_have_value("2")
    assert page.evaluate("JSON.stringify(current().rectPick)==='[2,2,1,0]'")
    page.locator("#i3c-pick-3").focus()
    page.locator("#i3c-pick-3").select_option(value="3")
    expect(page.locator("#i3c-pick-3")).to_be_focused()
    expect(page.locator("#visual .i3c-grid")).to_have_attribute("aria-label","Cuadrícula de 3 columnas y 4 filas. Rectángulo de ancho 2 y alto 2, empieza en columna 2, fila 3.")
    assert page.evaluate("JSON.stringify(current().rectPick)==='[2,2,1,2]'")
    page.reload()
    expect(page.locator("#i3c-pick-3")).to_have_value("3")
    page.locator("#i3c-pick-0").select_option(value="3")
    expect(page.locator("#i3c-pick-2")).to_have_value("1")
    assert page.evaluate("JSON.stringify(current().rectPick)==='[3,2,0,2]' && validState(state)")
    page.locator("#i3c-pick-1").select_option(value="4")
    expect(page.locator("#i3c-pick-3")).to_have_value("1")
    assert page.evaluate("JSON.stringify(current().rectPick)==='[3,4,0,0]'")
    page.locator("#i3c-pick-0").select_option(value="2")
    page.locator("#i3c-pick-1").select_option(value="2")
    page.locator("#i3c-pick-2").select_option(value="2")
    page.locator("#i3c-pick-3").select_option(value="3")
    assert page.evaluate("JSON.stringify(current().rectPick)==='[2,2,1,2]'")
    capture(page,device,"04_rectangulos")
    page.locator("#answer").fill("12")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("1 × 1")
    page.locator("#answer").fill("60")
    tap(page,"check")
    assert page.evaluate("current().ok && !record('rect').auto.length")
    expect(page.locator(".feedback .i3c-rect-table tfoot")).to_contain_text("60")
    expect(page.locator(".feedback .i3c-rect-table .i3c-square")).to_have_count(3)
    capture(page,device,"05_solucion_rectangulos")

    # Challenge has a blank grid but no calculator of possible positions.
    # The generated lesson may have reserved 2×5 (or its rotation) as a
    # retired worked example. Choose a genuinely unseen non-square grid.
    cols, rows = page.evaluate("""() => {
        start(2,'auto');let w=state.work[state.active];
        let candidates=[[2,5],[2,6],[3,5],[3,6],[4,5],[4,6]];
        for(let [x,y] of candidates){
            let a=rectQ(-1,x,y),b=rectQ(-1,y,x);
            for(let q of [a,b]){q.id='rect';q.signature=coreSig(q)}
            if(seenInHistory(a)||seenInHistory(b))continue;
            w.items=[item(a),item(b)];w.index=0;render();
            return [x,y];
        }
        throw Error('No unseen grid for rotation regression');
    }""")
    # Independent oracle: choose two vertical and two horizontal grid lines.
    total = (cols * (cols + 1) // 2) * (rows * (rows + 1) // 2)
    assert page.evaluate("!current().seenBefore")
    expect(page.locator("#visual .i3c-grid")).to_be_visible()
    expect(page.locator("#visual .i3c-tool")).to_have_count(0)
    expect(page.locator(".i3c-rect-table")).to_have_count(0)
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    page.locator(".i3-organizer summary").click()
    page.locator("#count-notes").fill(f"{rows * (rows + 1) // 2} × {cols * (cols + 1) // 2}")
    page.locator("#answer").fill(str(total))
    tap(page,"check")
    assert page.evaluate("current().ok && record('rect').auto.length===1 && !current().hints")
    tap(page,"next")
    page.locator("#answer").fill(str(total))
    tap(page,"check")
    assert page.evaluate("current().ok && current().seenBefore && record('rect').auto.length===1 && validState(state)")

    # No trial tool in a divisor challenge; only after the learner requests practice.
    page.evaluate("start(2,'auto')")
    fixture(page,"factorsQ(-1,84)","factors")
    expect(page.locator("#i3c-factor")).to_have_count(0)
    tap(page,"assist")
    expect(page.locator("#visual .i3c-tool")).to_be_visible()
    assert page.evaluate("current().assisted && validState(state)")
    print(f"PASS {device}: divisores, factorización, posiciones, tabla de tamaños, novedad y guardado",flush=True)

def main():
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        for device,opts in [
            ("ipad",{**p.devices["iPad (gen 7)"],"viewport":{"width":820,"height":1180}}),
            ("movil",{"viewport":{"width":390,"height":844},"has_touch":True,"is_mobile":True,"device_scale_factor":1}),
            ("pc",{"viewport":{"width":1280,"height":800}})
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
            finally:
                context.close()
        browser.close()
    print("Capturas:",OUT)

if __name__=="__main__":
    main()
