"""I4b · significado, representación, aplicación y unidad de referencia.
Desde la raíz: .venv/bin/python auditoria/scripts/i4b_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i4b"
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

def fixture(page, family, mode, n, d, k=0):
    # Deterministic mathematical structure, exercised through the real UI.
    page.evaluate("""([id,m,n,d,k]) => {
        start(4,'practice',id);
        let s=state.work[state.active];
        s.index=0;s.items=[item(i4bQuestion(-1,id,m,n,d,k))];render();
    }""", [family, mode, n, d, k])

def answer(page, value):
    page.locator("#answer").fill(value)
    tap(page, "check")

def run(page, device):
    page.goto(URL)
    tap(page, "plain")
    tap(page, "finishworld")
    tap(page, "space", 1)
    tap(page, "objective", 4)
    tap(page, "learnfirst")
    assert page.evaluate("state.active==='part' && i4bData(current().q).mode==='area'")
    page.evaluate("""() => {
        let l=state.lessons.part;
        l.example=i4bQuestion(-1,'part','area',1,4,0);
        l.item=item(i4bQuestion(-1,'part','area',2,4,1));render();
    }""")
    expect(page.locator(".i2b-example .i4b-diagram")).to_be_visible()
    expect(page.locator("#visual .i4b-diagram")).to_be_visible()
    expect(page.locator(".i2b-example .i2b-worked")).to_be_visible()
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    capture(page, device, "01_areas_iguales")
    answer(page, "1/4")
    expect(page.locator("#i2c-feedback")).to_contain_text("Compara áreas")
    tap(page, "hint")
    expect(page.locator(".i2b-hints")).to_be_visible()
    answer(page, "1/2")
    assert page.evaluate("current().ok && state.lessons.part.done && !record('part').auto.length")

    fixture(page, "part", "unequal", 4, 8)
    expect(page.locator("#visual .i4b-diagram")).to_be_visible()
    answer(page, "1/4")
    expect(page.locator("#i2c-feedback")).to_contain_text("sus áreas son diferentes")
    capture(page, device, "02_areas_desiguales")
    answer(page, "4/8")
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback .i4b-diagram")).to_have_count(0)

    fixture(page, "part", "bar", 7, 4)
    answer(page, "7/8")
    expect(page.locator("#i2c-feedback")).to_contain_text("dos unidades")
    capture(page, device, "03_impropias")
    answer(page, "7/4")
    assert page.evaluate("current().ok")

    fixture(page, "part", "build", 5, 4)
    expect(page.locator(".i4b-build .paintcell")).to_have_count(8)
    for i in [0,2,4,6,7]:
        tap(page, "paint", i)
    assert page.evaluate("current().draft==='5' && current().cells.length===5")
    assert page.locator('.paintcell[aria-pressed="true"]').count() == 5
    assert page.locator(".paintcell").evaluate_all(
        "els=>els.every(e=>e.getBoundingClientRect().width>=44 && e.getBoundingClientRect().height>=44)")
    assert page.locator(".i4b-cells").evaluate_all(
        "els=>els.length===2&&Math.abs(els[0].getBoundingClientRect().width-els[1].getBoundingClientRect().width)<1")
    capture(page, device, "04_construccion")
    snapshot = page.evaluate("JSON.stringify(current())")
    tap(page, "lang")
    page.reload()
    assert page.evaluate("JSON.stringify(current())") == snapshot
    tap(page, "lang")
    # Numeric input and keyboard controls are equivalent to touch.
    page.locator("#answer").fill("4")
    assert page.locator('.paintcell[aria-pressed="true"]').count() == 4
    page.locator('[data-act="adjust"][data-delta="1"]').click()
    expect(page.locator("#answer")).to_have_value("5")
    tap(page, "check")
    assert page.evaluate("current().ok && !record('part').auto.length")
    expect(page.locator(".feedback")).to_contain_text("Una representación posible")

    fixture(page, "meaning", "share", 3, 4)
    expect(page.locator("#visual .i4b-diagram")).to_be_visible()
    answer(page, "4/3")
    expect(page.locator("#i2c-feedback")).to_contain_text("invertido")
    answer(page, "3/4")
    expect(page.locator(".feedback .i4b-diagram")).to_be_visible()
    capture(page, device, "05_reparto")
    fixture(page, "meaning", "operator", 3, 4, 5)
    expect(page.locator("#visual .i4b-diagram")).to_have_count(0)
    answer(page, "5")
    expect(page.locator("#i2c-feedback")).to_contain_text("una parte")
    answer(page, "15")
    assert page.evaluate("current().ok")
    fixture(page, "meaning", "number", 5, 4)
    expect(page.locator("#visual .i4b-diagram")).to_be_visible()
    capture(page, device, "06_recta")
    answer(page, "5/4")
    assert page.evaluate("current().ok")

    fixture(page, "wholecheck", "reference", 6, 4, 12)
    answer(page, "3/2")
    expect(page.locator("#i2c-feedback")).to_contain_text("comparado con A")
    capture(page, device, "07_referencia")
    answer(page, "0.5")
    expect(page.locator("#i2c-feedback")).to_contain_text("Escríbelo como fracción")
    answer(page, "1/2")
    assert page.evaluate("current().ok")
    fixture(page, "wholecheck", "samefraction", 3, 4, 2)
    expect(page.locator("#visual .i4b-diagram")).to_be_visible()
    answer(page, "9")
    expect(page.locator("#i2c-feedback")).to_contain_text("unidad A")
    answer(page, "6")
    assert page.evaluate("current().ok")

    # A new challenge has one new question in each family, no hints.
    page.evaluate("start(4,'auto')")
    assert page.evaluate("state.work[state.active].items.map(x=>x.q.id).join()==='part,meaning,wholecheck'")
    for j in range(3):
        expect(page.locator('[data-act="hint"]')).to_have_count(0)
        assert page.evaluate("!current().seenBefore && !!i4bData(current().q)")
        draft = page.evaluate("current().q.type==='build'?String(current().q.answer[0]):current().q.answer.join('/')")
        answer(page, draft)
        assert page.evaluate("current().ok && current().attempts===1")
        assert page.evaluate("mastered(4)") == (j == 2)
        tap(page, "next")
    assert page.evaluate("mastered(4) && validState(state)")
    autos = page.evaluate("JSON.stringify(['part','meaning','wholecheck'].map(id=>record(id).auto))")

    # Guided investigation: two predictions, fixed visual scale, saved draft.
    page.evaluate("go('objective',4)")
    tap(page, "i4b-lab")
    expect(page.locator("#i4b-step")).to_have_text("Predice: cantidad fija")
    expect(page.locator('[data-act="i4b-unit1"]')).to_have_count(0)
    tap(page, "i4b-pred1", 0)
    tap(page, "i4b-check1")
    width = page.locator(".i4b-diagram rect").first.get_attribute("width")
    tap(page, "i4b-unit1", 1)
    assert page.locator(".i4b-diagram rect").first.get_attribute("width") == width
    expect(button(page, "i4b-next1")).to_be_disabled()
    tap(page, "i4b-unit1", 2)
    assert page.locator(".i4b-diagram rect").first.get_attribute("width") == width
    expect(page.locator("#i4b-status")).to_contain_text("Revisa tu predicción")
    capture(page, device, "08_cantidad_fija")
    tap(page, "i4b-next1")
    expect(page.locator("#i4b-step")).to_have_text("Predice: fracción fija")
    tap(page, "i4b-pred2", 2)
    tap(page, "i4b-check2")
    tap(page, "i4b-unit2", 1)
    expect(page.locator("#i4b-status")).to_contain_text("La fracción se conserva")
    capture(page, device, "09_fraccion_fija")
    tap(page, "i4b-next2")
    page.locator("#i4b-answer").fill("2.5")
    tap(page, "i4b-appcheck")
    assert page.evaluate("i4bLabData().step===4")
    expect(page.locator("#i4b-status")).to_contain_text("Escribe el resultado como fracción")
    page.locator("#i4b-answer").fill("5/")
    snapshot = page.evaluate("JSON.stringify(i4bLabData())")
    tap(page, "lang")
    page.reload()
    expect(page.locator("#i4b-step")).to_have_text("Apply: fixed amount")
    assert page.evaluate("state.screen==='unitlab' && state.lang==='en' && validState(state)")
    expect(page.locator("#app")).to_have_attribute("aria-label","Explore: change the whole")
    expect(page.locator("#i4b-answer")).to_have_value("5/")
    assert page.evaluate("JSON.stringify(i4bLabData())") == snapshot
    tap(page, "lang")
    page.locator("#i4b-answer").fill("5/2")
    page.locator("#i4b-answer").press("Enter")
    expect(page.locator("#i4b-step")).to_have_text("Aplica: fracción fija")
    page.locator("#i4b-answer").fill("12")
    tap(page, "i4b-appcheck")
    expect(page.locator("#i4b-step")).to_have_text("Investigación completada")
    assert page.evaluate("state.explored.includes(4) && studied(4) && mastered(4) && validState(state)")
    assert page.evaluate("JSON.stringify(['part','meaning','wholecheck'].map(id=>record(id).auto))") == autos
    capture(page, device, "10_cierre")
    tap(page, "i4b-new")
    assert page.evaluate("i4bLabData().sample===1 && i4bLabData().step===0 && state.explored.filter(i=>i===4).length===1 && validState(state)")
    print(f"PASS {device}: áreas, construcción, aplicación, referencia, dominio, investigación y guardado", flush=True)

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
