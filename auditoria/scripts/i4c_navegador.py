"""I4c: reconstrucción, condiciones geométricas, subdivisión e investigación.
Ejecutar desde la raíz: .venv/bin/python auditoria/scripts/i4c_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i4c"
OUT.mkdir(parents=True, exist_ok=True)

def button(page, name, i=None):
    selector = f'[data-act="{name}"]'
    if i is not None:
        selector += f'[data-i="{i}"]'
    return page.locator(selector + ":visible").first

def tap(page, name, i=None):
    button(page, name, i).click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def fixture(page, family, a, b, g, shape, condition, c=1, d=1):
    page.evaluate("""([id,a,b,g,shape,cond,c,d]) => {
        start(5,'practice',id);
        let s=state.work[state.active];
        s.index=0;s.items=[item(i4cQuestion(-1,id,a,b,g,shape,cond,c,d))];render();
    }""", [family, a, b, g, shape, condition, c, d])

def answer(page, value):
    page.locator("#answer").fill(str(value))
    tap(page, "check")

def pick_cells(page, cells):
    for i in cells:
        tap(page, "i4c-cell", i)

def lab_answer(page, value):
    page.locator("#i4c-lanswer").fill(str(value))
    tap(page, "i4c-lcheck")

def run(page, device):
    page.goto(URL)
    tap(page, "plain")
    tap(page, "finishworld")
    tap(page, "space", 1)
    tap(page, "objective", 5)
    assert page.evaluate("activeSkills(5).length===4 && !mastered(5)")
    tap(page, "learnfirst")
    assert page.evaluate("state.active==='upbar'")
    page.evaluate("""() => {
        let l=state.lessons.upbar;
        l.example=i4cQuestion(-1,'upbar',3,4,9,'strip','length');
        l.item=item(i4cQuestion(-1,'upbar',3,4,6,'strip','length'));render();
    }""")
    expect(page.locator(".i2b-example .i4c-model")).to_be_visible()
    expect(page.locator("#visual svg")).to_be_visible()
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    capture(page, device, "01_microleccion")
    # One live construction, controlled by a native accessible range.
    expect(page.locator('[data-act="i4c-end"]')).to_have_count(0)
    expect(page.locator("#i4c-preview svg")).to_have_count(1)
    slider = page.locator("#buildrange")
    slider.focus()
    slider.press("Home")
    for _ in range(6):
        slider.press("ArrowRight")
    expect(slider).to_be_focused()
    expect(page.locator("#answer")).to_have_value("6")
    assert page.evaluate("""() => {
        let given=document.querySelector('#visual svg rect');
        let built=document.querySelector('#i4c-preview svg rect');
        return Math.abs(given.getBoundingClientRect().width-built.getBoundingClientRect().width)<0.1;
    }""")
    tap(page, "i4c-step", 1)
    expect(slider).to_have_value("7")
    tap(page, "i4c-step", -1)
    expect(slider).to_have_value("6")
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("figura inicial")
    tap(page, "hint")
    tap(page, "hint")
    expect(page.locator(".hint .i4c-model")).to_be_visible()
    answer(page, 8)
    assert page.evaluate("current().ok && state.lessons.upbar.done && !record('upbar').auto.length")

    # Free area: a dispersed selection is valid if the question only asks for area.
    fixture(page, "uparea", 3, 4, 6, "T6", "area")
    cells = [0,2,4,6,16,18,20,22]
    pick_cells(page, cells)
    expect(page.locator("#answer")).to_have_value("8")
    tap(page, "check")
    assert page.evaluate("current().ok && !record('uparea').auto.length")

    # The same area is not sufficient when the question explicitly requires continuity.
    fixture(page, "uparea", 3, 4, 6, "T6", "continuous")
    expect(page.locator(".i4c-grid .i4c-cell")).to_have_count(48)
    assert page.locator(".i4c-grid .i4c-cell").evaluate_all(
        "els=>els.every(e=>e.getBoundingClientRect().width>=44 && e.getBoundingClientRect().height>=44)")
    assert page.locator("#answer").count() == 0
    pick_cells(page, cells)
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("Une todas")
    capture(page, device, "02_continuidad")
    tap(page, "i4c-clear")
    # Standard keyboard activation must behave like touch.
    first = button(page, "i4c-cell", 0)
    first.focus()
    first.press("Space")
    pick_cells(page, list(range(1,8)))
    tap(page, "check")
    assert page.evaluate("current().ok")

    fixture(page, "uparea", 3, 4, 6, "T6", "include")
    pick_cells(page, list(range(8)))
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("conservar")
    tap(page, "i4c-copy")
    assert page.evaluate("current().cells.length===6")
    for i in page.evaluate("i4cModelCells(i4cData(current().q)).filter(i=>!current().cells.includes(i))"):
        tap(page, "i4c-cell", i)
    capture(page, device, "03_ampliar")
    tap(page, "check")
    assert page.evaluate("current().ok")

    fixture(page, "uparea", 7, 3, 14, "L14", "inside")
    pick_cells(page, list(range(6)))
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("fuera")
    tap(page, "i4c-copy")
    assert page.evaluate("current().cells.length===14")
    for i in page.evaluate("current().cells.slice(0,8)"):
        tap(page, "i4c-cell", i)
    capture(page, device, "04_reducir")
    tap(page, "check")
    assert page.evaluate("current().ok")

    fixture(page, "uptriangle", 2, 3, 8, "tri4", "area")
    expect(page.locator("#visual svg")).to_be_visible()
    answer(page, 12)
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback .i4c-model polygon")).to_have_count(16)
    capture(page, device, "05_triangulo_solucion")

    fixture(page, "uptarget", 5, 3, 5, "strip", "length", 3, 4)
    answer(page, 2)
    expect(page.locator("#i2c-feedback")).to_contain_text("subdividir")
    before = page.locator("#visual svg rect").first.evaluate("(e)=>e.getBoundingClientRect().width")
    tap(page, "i4c-sub", 4)
    expect(page.locator("#visual svg rect")).to_have_count(20)
    expect(page.locator("#visual .i4c-original-line")).to_have_count(6)
    assert abs(page.locator("#visual svg rect").first.evaluate("(e)=>e.getBoundingClientRect().width")*4-before)<0.1
    page.locator("#answer").fill("8")
    expect(page.locator("#buildrange")).to_have_value("8")
    assert page.evaluate("current().subdivision===4 && current().draft==='8'")
    snap = page.evaluate("JSON.stringify(current())")
    tap(page, "lang")
    page.reload()
    assert page.evaluate("state.screen==='exercise' && state.lang==='en' && JSON.stringify(current())")==snap
    expect(page.locator("#answer")).to_have_value("8")
    tap(page, "lang")
    page.locator("#answer").fill("9")
    expect(page.locator("#i4c-preview svg rect")).to_have_count(9)
    expect(page.locator("#buildrange")).to_have_value("9")
    assert page.evaluate("""() => Math.abs(document.querySelector('#visual svg rect').getBoundingClientRect().width-
        document.querySelector('#i4c-preview svg rect').getBoundingClientRect().width)<0.1""")
    capture(page, device, "06_subdivision")
    tap(page, "check")
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback")).to_contain_text("Unidad subdividida")
    capture(page, device, "07_subdivision_solucion")

    fixture(page, "uptarget", 3, 5, 12, "T12", "area", 3, 10)
    answer(page, 20)
    expect(page.locator("#i2c-feedback")).to_contain_text("Has encontrado la unidad")
    answer(page, 6)
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback")).to_contain_text("Una construcción de la fracción buscada")
    capture(page, device, "08_transformacion_area")

    # Real challenge generated by the app; do not inject the questions or the responses.
    page.evaluate("start(5,'auto')")
    assert page.evaluate("state.work[state.active].items.map(x=>x.q.id).join()==='upbar,uparea,uptarget,uptriangle'")
    for j in range(4):
        expect(page.locator('[data-act="hint"]')).to_have_count(0)
        assert page.evaluate("!current().seenBefore && !!i4cData(current().q)")
        data = page.evaluate("""() => {
            let z=i4cData(current().q);
            return {id:z.id,area:z.area,condition:z.condition,sub:z.target[1],
                value:z.target[0],cells:z.area?i4cModelCells(z):[]};
        }""")
        if data["area"] and data["condition"] != "area":
            pick_cells(page, data["cells"])
            tap(page, "check")
        elif data["area"]:
            answer(page, data["value"])
        else:
            if data["id"] == "uptarget":
                assert data["sub"] > 1
                tap(page, "i4c-sub", data["sub"])
            answer(page, data["value"])
        assert page.evaluate("current().ok && current().attempts===1 && validState(state)")
        assert page.evaluate("mastered(5)") == (j == 3)
        tap(page, "next")
    autos = page.evaluate("JSON.stringify(activeSkills(5).map(id=>record(id).auto))")

    # Connected investigation: prediction, unit fraction, whole, subdivision, synthesis and transfer.
    page.evaluate("go('objective',5)")
    tap(page, "explore", 5)
    expect(page.locator("#i4c-lstep")).to_have_text("Predice")
    expect(page.locator("#i4c-lanswer")).to_have_count(0)
    tap(page, "i4c-lpred", 0)
    tap(page, "i4c-lcheck")
    expect(page.locator("#i4c-lstep")).to_have_text("Encuentra una parte")
    lab_answer(page, 2)
    expect(page.locator("#i4c-lstatus")).to_be_visible()
    lab_answer(page, 1)
    expect(page.locator("#i4c-lstep")).to_have_text("Reconstruye la unidad")
    lab_answer(page, 3)
    expect(page.locator("#i4c-lstep")).to_have_text("Construye otra fracción")
    tap(page, "i4c-lsub", 4)
    page.locator("#i4c-lanswer").fill("8")
    snap = page.evaluate("JSON.stringify(state.upLab)")
    tap(page, "lang")
    page.reload()
    expect(page.locator("#i4c-lstep")).to_have_text("Build another fraction")
    expect(page.locator("#app")).to_have_attribute("aria-label","Explore: rebuild a whole")
    expect(page.locator("#i4c-lanswer")).to_have_value("8")
    assert page.evaluate("state.screen==='uplab' && state.lang==='en' && validState(state)")
    assert page.evaluate("JSON.stringify(state.upLab)") == snap
    tap(page, "lang")
    page.locator("#i4c-lanswer").fill("9")
    expect(page.locator(".i4c-model .i4c-length-svg")).to_have_count(1)
    expect(page.locator("#i4c-lpreview svg rect")).to_have_count(9)
    assert page.evaluate("""() => Math.abs(document.querySelector('.i4c-model svg rect').getBoundingClientRect().width-
        document.querySelector('#i4c-lpreview svg rect').getBoundingClientRect().width)<0.1""")
    capture(page, device, "09_investigacion")
    page.locator("#i4c-lanswer").press("Enter")
    expect(page.locator("#i4c-lstep")).to_have_text("Descubre la regla")
    tap(page, "i4c-lrule", 2)
    tap(page, "i4c-lcheck")
    expect(page.locator("#i4c-lstatus")).to_be_visible()
    tap(page, "i4c-lrule", 0)
    tap(page, "i4c-lcheck")
    expect(page.locator("#i4c-lstep")).to_have_text("Aplica la regla")
    lab_answer(page, 12)
    expect(page.locator("#i4c-lstep")).to_have_text("Investigación completada")
    assert page.evaluate("state.explored.includes(5) && studied(5) && mastered(5) && validState(state)")
    assert page.evaluate("JSON.stringify(activeSkills(5).map(id=>record(id).auto))") == autos
    capture(page, device, "10_cierre")
    tap(page, "i4c-lnew")
    assert page.evaluate("state.upLab.sample===1 && state.upLab.step===0 && state.explored.filter(i=>i===5).length===1 && validState(state)")
    print(f"PASS {device}: longitudes, áreas, geometría, subdivisión, dominio, investigación y guardado", flush=True)

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        for device, opts in [
            ("ipad", {**p.devices["iPad (gen 7)"], "viewport": {"width": 820, "height": 1180}}),
            ("movil", {"viewport": {"width": 390, "height": 844}, "has_touch": True, "is_mobile": True, "device_scale_factor": 1}),
            ("pc", {"viewport": {"width": 1280, "height": 800}}),
        ]:
            context = browser.new_context(**opts)
            context.route("**/*", lambda route: route.fulfill(body=HTML, content_type="text/html; charset=utf-8") if route.request.url == URL else route.abort())
            page = context.new_page()
            page.set_default_timeout(6000)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            try:
                run(page, device)
                assert not errors, errors
            finally:
                context.close()
        browser.close()
    print("Capturas:", OUT)

if __name__ == "__main__":
    main()
