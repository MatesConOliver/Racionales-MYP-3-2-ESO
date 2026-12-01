"""I4a · equivalencias, dominio, investigación y guardado.
Desde la raíz: .venv/bin/python auditoria/scripts/i4a_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i4a"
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

def run(page, device):
    page.goto(URL)
    tap(page, "plain")
    tap(page, "finishworld")
    tap(page, "space", 1)
    tap(page, "objective", 6)
    tap(page, "learnfirst")
    page.evaluate("""() => {
        let l=state.lessons.equiv;
        l.item=item(explicitEquiv(4,5,3,true));
        l.example=explicitEquiv(2,3,2,true);
        render();
    }""")
    expect(page.locator('.i2b-example .i2b-picture')).to_be_visible()
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    page.locator("#answer").fill("12/15")
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("fracción completa")
    assert page.evaluate("current().attempts===0 && !current().finished")
    snap = page.evaluate("JSON.stringify(current())")
    tap(page, "lang")
    expect(page.locator("#i2c-feedback")).to_contain_text("complete fraction")
    page.reload()
    assert page.evaluate("JSON.stringify(current())") == snap
    tap(page, "lang")
    page.locator("#answer").fill("12")
    tap(page, "check")
    assert page.evaluate("current().ok && current().attempts===1 && !record('equiv').auto.length")
    capture(page, device, "01_amplificar")

    # Negative numerator: sign key available and aligned number lines in feedback.
    page.evaluate("""() => {
        let l=state.lessons.equiv;
        l.item=item(explicitEquiv(-2,3,2,true));l.done=false;render();
    }""")
    expect(page.get_by_role("button", name="Signo menos")).to_be_visible()
    page.locator("#answer").fill("-4")
    tap(page, "check")
    expect(page.locator(".feedback .i2b-picture svg").first).to_have_attribute(
        "aria-label", "Recta de −1 a 0; 3 partes por unidad; punto a 2 marcas a la izquierda de cero.")
    assert page.evaluate("current().ok")
    capture(page, device, "02_negativos")

    # Fully simplifying a negative value: equivalent sign convention is valid.
    page.evaluate("""() => {
        teaching('reduce');
        let q=Q('Simplifica completamente -5/10.','Fully simplify -5/10.',
            F(-5,10),'-5/10 = -1/2.','-5/10 = -1/2.','Divide ambos.','Divide both.',
            {mathData:[-5,10],irreducible:true,world:-1});
        q.id='reduce';q.signature=coreSig(q);
        state.lessons.reduce.item=item(q);render();
    }""")
    expect(page.locator(".i2b-example .i2b-worked")).to_be_visible()
    page.locator("#answer").fill("-2/4")
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("aún se puede simplificar")
    assert page.evaluate("current().attempts===1 && !current().finished")
    tap(page, "hint")
    tap(page, "hint")
    expect(page.locator(".i2b-hints")).to_contain_text("entre 5")
    page.locator("#answer").fill("1/-2")
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("denominador sea positivo")
    assert page.evaluate("current().ok && !record('reduce').auto.length")
    capture(page, device, "03_simplificar")

    # Construct six ninths: touching arbitrary cells and entering a count agree.
    page.evaluate("""() => {
        start(6,'practice');
        let w=state.work[state.active];
        w.index=2;w.items[2]=item(i4aConceptQuestion(-1,'construct',2,3,3));
        render();
    }""")
    expect(page.locator(".paintcell")).to_have_count(9)
    for i in [0,2,3,5,7,8]:
        tap(page, "paint", i)
    assert page.evaluate("current().draft==='6' && current().cells.length===6")
    assert page.locator('.paintcell[aria-pressed="true"]').count() == 6
    assert page.locator(".paintcell").evaluate_all(
        "els=>els.every(e=>e.getBoundingClientRect().width>=44 && e.getBoundingClientRect().height>=44)")
    assert page.locator(".i4a-build .paintcell").evaluate_all("els=>els.every(e=>Math.abs(e.getBoundingClientRect().height-44)<1)")
    expect(page.locator(".i4a-build")).to_contain_text("Tu barra")
    assert page.locator(".i4a-build .paintcell.painted").first.evaluate("e=>getComputedStyle(e).color") == "rgb(48, 35, 76)"
    capture(page, device, "04_construccion")
    snapshot = page.evaluate("JSON.stringify(current())")
    tap(page, "lang")
    page.reload()
    assert page.evaluate("JSON.stringify(current())") == snapshot
    tap(page, "lang")
    page.locator("#answer").fill("5")
    assert page.locator('.paintcell[aria-pressed="true"]').count() == 5
    tap(page, "check")
    expect(page.locator("#i2c-feedback")).to_contain_text("menos longitud")
    page.locator("#answer").fill("6")
    tap(page, "check")
    assert page.evaluate("current().ok && !record('equiv').auto.length")
    capture(page, device, "05_construccion_solucion")

    # Actual new challenge: three fresh skills, no hints and no premature mastery.
    page.evaluate("start(6,'auto')")
    assert page.evaluate("""state.work[state.active].items.length===3 &&
        state.work[state.active].items[0].q.id==='equiv' &&
        state.work[state.active].items[1].q.id==='reduce' &&
        !!i4aConceptData(state.work[state.active].items[2].q)""")
    for j in range(3):
        expect(page.locator('[data-act="hint"]')).to_have_count(0)
        assert page.evaluate("!current().seenBefore")
        q_type = page.evaluate("current().q.type")
        if q_type == "choice":
            idx = page.evaluate("current().q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(current().q.correct))")
            page.locator(f'.choices input[value="{idx}"]').check()
        else:
            page.locator("#answer").fill(page.evaluate("fs(current().q.answer)"))
        tap(page, "check")
        assert page.evaluate("current().ok && current().attempts===1")
        assert page.evaluate("mastered(6)") == (j == 2)
        tap(page, "next")
    assert page.evaluate("mastered(6) && validState(state)")

    # Guided investigation: prediction is kept, not marked as mastery.
    page.evaluate("go('objective',6)")
    tap(page, "eqguided")
    expect(page.locator("#i4a-step")).to_have_text("Predice")
    expect(page.locator('[data-act="family"]')).to_have_count(0)
    expect(page.locator('[data-act="i4a-mul"]')).to_have_count(0)
    tap(page, "i4a-pred", 0)
    tap(page, "i4a-predcheck")
    expect(page.locator(".equiv-picture svg")).to_have_count(2)
    tap(page, "i4a-mul", 2)
    expect(button(page, "i4a-mul", 2)).to_have_attribute("aria-pressed", "true")
    expect(page.locator("#i4a-status")).to_contain_text("Compara con tu predicción")
    capture(page, device, "06_comprueba")
    tap(page, "i4a-mulnext")
    tap(page, "i4a-div", 2)
    tap(page, "i4a-div", 2)
    assert page.evaluate("i4aInvestData().n===2 && i4aInvestData().d===3")
    capture(page, device, "07_simplifica")
    tap(page, "i4a-divnext")
    expect(page.locator(".equiv-invariant")).to_have_count(0)
    tap(page, "i4a-rule", 0)
    tap(page, "i4a-rulecheck")
    expect(page.locator("#i4a-status")).to_contain_text("compara qué cambia")
    tap(page, "i4a-rule", 1)
    tap(page, "i4a-rulecheck")
    page.locator("#i4a-app").fill("99")
    tap(page, "i4a-appcheck")
    assert page.evaluate("i4aInvestData().step===4")
    page.locator("#i4a-app").fill("6")
    snapshot = page.evaluate("JSON.stringify(i4aInvestData())")
    tap(page, "lang")
    expect(page.locator("#i4a-step")).to_have_text("Apply the idea")
    page.reload()
    assert page.evaluate("JSON.stringify(i4aInvestData())") == snapshot
    tap(page, "lang")
    tap(page, "i4a-appcheck")
    expect(page.locator("#i4a-step")).to_have_text("Investigación completada")
    assert page.evaluate("i4aInvestData().step===5 && record('equiv').auto.length===2 && validState(state)")
    expect(page.locator('[data-act="family"]')).to_have_count(0)
    expect(page.locator('[data-act="start"][data-mode="practice"]')).to_have_count(1)
    capture(page, device, "08_cierre")

    # Independent free explorer with negative, improper and whole references.
    snapshot = page.evaluate("JSON.stringify(i4aInvestData())")
    tap(page, "i4a-mode", 0)
    page.locator("#i4a-reference").select_option("8")
    tap(page, "eqmultiply", 2)
    assert page.evaluate("labData().n===-4 && labData().d===6 && eqSamples[8].join()==='-2,3'")
    expect(page.locator(".equiv-picture svg")).to_have_count(2)
    capture(page, device, "09_explorador_negativo")
    page.locator("#i4a-reference").select_option("6")
    tap(page, "eqmultiply", 2)
    assert page.evaluate("labData().n===10 && labData().d===6")
    assert page.locator(".equiv-picture .i4a-whole-mark").all_text_contents() == ["0","1","2","0","1","2"]
    capture(page, device, "10_explorador_impropias")
    tap(page, "i4a-mode", 1)
    assert page.evaluate("JSON.stringify(i4aInvestData())") == snapshot
    page.reload()
    assert page.evaluate("JSON.stringify(i4aInvestData())") == snapshot
    assert page.evaluate("validState(state) && mastered(6)")
    print(f"PASS {device}: formato, signos, simplificación, construcción, dominio, investigación y guardado", flush=True)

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
