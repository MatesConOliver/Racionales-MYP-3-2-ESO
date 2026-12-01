"""I2c · comprobación focalizada de accesibilidad. .venv/bin/python auditoria/scripts/i2c_navegador.py"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i2c"
OUT.mkdir(parents=True, exist_ok=True)

def action(page, name):
    return page.locator(f'[data-act="{name}"]:visible').first

def tap(page, name):
    action(page, name).click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def run(page, device):
    page.goto(URL)
    page.keyboard.press("Tab")
    expect(page.locator("#i2c-skip")).to_be_focused()
    length = page.evaluate("history.length")
    page.keyboard.press("Enter")
    expect(page.locator("#app h2").first).to_be_focused()
    assert page.evaluate("history.length") == length
    tap(page, "plain")
    tap(page, "finishworld")
    expect(page.locator("#app")).to_be_focused()
    expect(page).to_have_title("Inicio · Level Up: Números racionales")
    page.locator('[data-act="space"][data-i="1"]:visible').click()
    expect(page.locator("#app h2").first).to_be_focused()
    page.locator('[data-act="objective"][data-i="6"]:visible').click()
    expect(page.locator("#app h2").first).to_be_focused()
    tap(page, "learnfirst")
    expect(page.locator("#app h2").first).to_be_focused()
    page.evaluate("""() => {let l=state.lessons.equiv;
        l.item=item(explicitEquiv(3,5,4,true));l.example=explicitEquiv(2,3,2,true);render()}""")
    expect(page.locator("#answer")).to_have_attribute("inputmode", "numeric")
    expect(page.locator("#answer")).to_have_attribute("aria-describedby", "i2c-question")
    expect(page.locator(".keypad")).to_have_count(0)
    page.locator("#answer").fill("1 2")
    page.locator("#answer").press("Enter")
    expect(page.locator("#i2c-feedback")).to_be_focused()
    expect(page.locator("#answer")).to_have_attribute("aria-invalid", "true")
    assert page.evaluate("current().attempts===0")
    page.locator("#answer").fill("18")
    expect(page.locator(".feedback")).to_have_count(0)
    assert page.locator("#answer").get_attribute("aria-invalid") is None
    page.locator("#answer").press("Enter")
    expect(page.locator("#i2c-feedback")).to_be_focused()
    tap(page, "hint")
    expect(page.locator(".i2b-hint-title").last).to_be_focused()
    tap(page, "hint")
    expect(page.locator(".i2b-hint-title").last).to_be_focused()
    assert page.evaluate("current().hints===2 && current().attempts===1")
    capture(page, device, "01_feedback_y_pistas")
    draft = page.evaluate("JSON.stringify(current())")
    tap(page, "lang")
    expect(page).to_have_title("Learn with Nova · Scale fractions up · Level Up: Rational numbers")
    assert page.evaluate("JSON.stringify(current())") == draft
    expect(page.locator("#lang")).to_have_attribute("lang", "es")
    tap(page, "lang")
    page.locator("#answer").fill("12")
    page.locator("#answer").press("Enter")
    expect(page.locator("#i2c-feedback")).to_be_focused()
    assert page.evaluate("current().ok && !record('equiv').auto.length")

    # Number-line labels must distinguish the plotted tick, with no extra help.
    page.evaluate("""() => {start(8,'practice','line');let q=current().q;
        q.visual={kind:'line',d:3,n:-2};render()}""")
    expect(page.locator("#visual svg")).to_have_attribute("aria-label",
        "Recta de −2 a 2. Cada intervalo entre enteros tiene 3 partes iguales. P está 2 marcas pequeñas a la izquierda del cero.")
    capture(page, device, "02_recta")
    page.evaluate("start(8,'practice','place')")
    right = page.get_by_role("button",name="Mover a la derecha")
    right.focus()
    page.keyboard.press("Enter")
    expect(right).to_be_focused()
    assert page.evaluate("current().draft!=='' && current().hints===0")
    expect(page.locator("#i2c-live")).to_contain_text("Tu respuesta:")

    # Native controls and an alternative to painting cells.
    page.evaluate("start(5,'practice','uparea')")
    expect(page.locator(".question")).to_contain_text("Una figura representa")
    expect(page.locator(".drawbox")).to_contain_text("Selecciona las casillas necesarias para representar la unidad")
    cell = page.get_by_role("button",name="Casilla 1",exact=True)
    cell.focus()
    page.keyboard.press("Space")
    expect(cell).to_be_focused()
    expect(cell).to_have_attribute("aria-pressed","true")
    assert page.evaluate("current().draft==='1'")
    expect(page.get_by_role("button",name="Añadir una pieza")).to_be_visible()
    page.locator("#answer").fill("2")
    assert page.evaluate("current().draft==='2'")
    assert page.locator(".paintcell[aria-pressed=true]").count()==2
    boxes=page.locator(".paintcell").evaluate_all("(a)=>a.map(x=>({w:x.getBoundingClientRect().width,h:x.getBoundingClientRect().height}))")
    assert min(b["w"] for b in boxes)>=44 and min(b["h"] for b in boxes)>=44, boxes[0]
    capture(page, device, "03_piezas")

    # Integer fields and percentage keypad. Clear stale error on keypad use.
    page.evaluate("start(1,'practice','code')")
    expect(page.locator("#answer")).to_have_attribute("inputmode","numeric")
    expect(page.locator(".keypad")).to_have_count(0)
    page.evaluate("""() => {start(7,'practice','percent');let q;
        for(let i=0;i<100;i++){q=make('percent',-1);if(q.percentPoints)break}
        if(!q.percentPoints)throw Error('fixture');
        state.work[state.active].items[0]=item(q);render()}""")
    page.locator("#answer").fill("1 2")
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_be_focused()
    page.get_by_role("button",name="Porcentaje",exact=True).click()
    expect(page.locator(".feedback")).to_have_count(0)
    expect(page.locator("#answer")).to_be_focused()

    # Large-text mode and a scrollable tree without horizontal page overflow.
    tap(page, "settings")
    tap(page, "large")
    page.evaluate("start(0,'practice','tree')")
    expect(page.locator(".i2c-scroll-note")).to_contain_text("desplázalo")
    expect(page.locator(".tree-scroll")).to_have_attribute("tabindex","0")
    assert page.evaluate("document.body.classList.contains('large')")
    assert page.evaluate("""() => {let t=document.querySelector('.tree-scroll');return t.scrollHeight<=t.clientHeight+2}"""), "El árbol queda recortado verticalmente"
    capture(page, device, "04_arbol_letra_grande")
    print(f"PASS {device}: teclado, foco, avisos, recta, piezas, entradas, letra grande", flush=True)

def main():
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        for label,opts in [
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
                run(page,label)
                assert not errors,errors
            finally:
                context.close()
        browser.close()
    print("Capturas:",OUT)

if __name__=="__main__":
    main()
