"""I4d: conversions, representations, two challenge rounds and linked investigation.
Run from repository root: .venv/bin/python auditoria/scripts/i4d_navegador.py
"""
from pathlib import Path
import json
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i4d"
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

def fixture(page, family, mode, n, d, k=0, p=0, w=-1):
    page.evaluate("""([id,m,n,d,k,p,w]) => {
        start(7,'practice',id);
        let s=state.work[state.active];
        s.index=0;s.items=[item(i4dQuestion(w,id,m,n,d,k,p))];render();
    }""", [family, mode, n, d, k, p, w])

def answer(page, value):
    page.locator("#answer").fill(str(value))
    tap(page, "check")

def choose(page, correct):
    i = page.evaluate("""correct=>current().q.choices.findIndex(c=>
        (JSON.stringify(c)===JSON.stringify(current().q.correct))===correct)""", correct)
    page.locator(f'input[name="answer"][value="{i}"]').check()
    tap(page, "check")

def run(page, device):
    page.goto(URL)
    tap(page, "plain")
    tap(page, "finishworld")
    tap(page, "space", 1)
    tap(page, "objective", 7)
    assert page.evaluate("i4dGoal().remaining===6 && activeSkills(7).length===4")
    expect(page.locator(".i2-goal")).to_contain_text("Unidad grande → pequeña")
    capture(page, device, "00_objetivo")

    # Independent example, equivalent value in the wrong form, then simplification.
    tap(page, "learnfirst")
    page.evaluate("""() => {
        let l=state.lessons.decimal;
        l.example=i4dQuestion(-1,'decimal','df',6,10);
        l.item=item(i4dQuestion(-1,'decimal','df',45,100));render();
    }""")
    expect(page.locator(".i2b-example .i2b-picture svg")).to_have_count(2)
    expect(page.locator(".i2b-example")).to_contain_text("6 ÷ 2 = 3")
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    capture(page, device, "01_microleccion")
    answer(page, "0,45")
    expect(page.locator("#i2c-feedback")).to_contain_text("El valor es correcto")
    assert page.evaluate("current().attempts===1 && current().format")
    answer(page, "45/100")
    expect(page.locator("#i2c-feedback")).to_contain_text("simplificar")
    answer(page, "9/20")
    assert page.evaluate("current().ok && state.lessons.decimal.done && !record('decimal').auto.length")

    fixture(page, "decimal", "read", -47, 100)
    expect(page.locator("#visual svg")).to_have_attribute("aria-label", __import__("re").compile("1/100"))
    capture(page, device, "02_recta_negativa")
    answer(page, "−0,47")
    assert page.evaluate("current().ok")
    fixture(page, "decimal", "read", 135, 100)
    expect(page.locator("#visual svg")).to_have_attribute("aria-label", __import__("re").compile("2 unidades"))
    capture(page, device, "03_dos_unidades")
    answer(page, "1.35")
    assert page.evaluate("current().ok")

    # Native range, numeric alternative, stepper, no automatic correct answer.
    fixture(page, "decimal", "build", 63, 100)
    slider = page.locator("#buildrange")
    slider.focus()
    slider.press("ArrowRight")
    expect(slider).to_be_focused()
    expect(page.locator("#answer")).to_have_value("1")
    page.locator("#answer").fill("62")
    expect(slider).to_have_value("62")
    tap(page, "check")
    assert page.evaluate("!current().ok && !current().finished")
    page.get_by_role("button", name="Añadir una parte", exact=True).click()
    expect(slider).to_have_value("63")
    expect(page.locator("#answer")).to_have_value("63")
    capture(page, device, "04_construccion")
    tap(page, "check")
    assert page.evaluate("current().ok && !record('decimal').auto.length")

    # Both conversion directions; actual unit relation without revealing the result.
    fixture(page, "unit", "small", 36, 1, 0)
    expect(page.locator("#visual svg")).to_have_attribute("aria-label", __import__("re").compile("1 min = 60 s"))
    answer(page, "2160")
    expect(page.locator("#i2c-feedback")).to_contain_text("operación contraria")
    capture(page, device, "05_conversion_error")
    answer(page, "0,6")
    expect(page.locator("#i2c-feedback")).to_contain_text("Escríbelo como fracción")
    answer(page, "36/60")
    assert page.evaluate("current().ok")
    fixture(page, "unit", "large", 3, 8, 4)
    answer(page, "375/1")
    expect(page.locator("#i2c-feedback")).to_contain_text("forma decimal")
    answer(page, "375")
    capture(page, device, "06_conversion_inversa")
    assert page.evaluate("current().ok")

    # Contextualized proportion, percentage symbol and a second representation.
    page.evaluate("state.plain=false;state.prefs=[3]")
    fixture(page, "percent", "ratio", 150, 200, w=3)
    expect(page.locator(".question")).to_contain_text("Minecraft")
    page.locator("#answer").fill("75")
    page.get_by_role("button", name="Porcentaje", exact=True).click()
    expect(page.locator("#answer")).to_have_value("75%")
    tap(page, "check")
    assert page.evaluate("current().ok")
    capture(page, device, "07_porcentaje_contexto")
    page.evaluate("state.plain=true;state.prefs=[]")
    fixture(page, "percent", "fp", 1, 200)
    answer(page, "0,5 %")
    expect(page.locator(".feedback svg")).to_have_attribute("aria-label", __import__("re").compile("0,5 partes"))
    expect(page.locator(".feedback")).to_contain_text("Cada casilla representa el 1 %")
    capture(page, device, "08_medio_por_ciento")

    # Finite exact decimal and rounded value; the explanation shows actual remainders.
    fixture(page, "recurring", "compare", 5, 6, 833, 3)
    choose(page, False)
    expect(page.locator("#i2c-feedback")).to_contain_text("producto exacto")
    choose(page, True)
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback .i4d-remainders")).to_be_visible()
    expect(page.locator(".feedback")).to_contain_text("4,998")
    expect(page.locator(".feedback")).to_contain_text("0,833…")
    expect(page.locator(".feedback")).to_contain_text("Se repite el bloque de cifras 3")
    capture(page, device, "09_periodico_aproximado")
    fixture(page, "recurring", "compare", 3, 8, 375, 3)
    choose(page, True)
    assert page.evaluate("current().ok")
    expect(page.locator(".feedback")).to_contain_text("resto cero")
    capture(page, device, "10_decimal_exacto")

    # Real generator, two short rounds, all six skills; no help or solved diagram.
    page.evaluate("start(7,'auto')")
    completed = []
    for r in range(2):
        assert page.evaluate("state.work[state.active].items.length") == 3
        for j in range(3):
            expect(page.locator('[data-act="hint"]')).to_have_count(0)
            q = page.evaluate("""() => {
                let x=current(),q=x.q,z=i4dData(q);
                return {skill:z.skill,choice:q.type==='choice',seen:x.seenBefore,
                    answer:q.type==='choice'?null:q.irreducible?q.answer.join('/'):
                    q.decimal||q.percentPoints?i4dDec(q.answer):q.answer.join('/')};
            }""")
            assert not q["seen"] and q["skill"] not in completed
            if q["choice"]:
                choose(page, True)
            else:
                answer(page, q["answer"])
            completed.append(q["skill"])
            assert page.evaluate("current().ok && current().attempts===1 && validState(state)")
            assert page.evaluate("mastered(7)") == (len(completed) == 6)
            tap(page, "next")
        if r == 0:
            expect(button(page, "repeat")).to_have_text("Siguiente ronda")
            expect(page.locator(".panel")).to_contain_text("Unidad grande → pequeña")
            expect(page.locator(".panel")).to_contain_text("3/6 destrezas conseguidas")
            capture(page, device, "11_primera_ronda")
            tap(page, "repeat")
    assert len(set(completed)) == 6
    expect(page.locator(".panel")).to_contain_text("¡Objetivo conseguido!")
    autos = page.evaluate("JSON.stringify(activeSkills(7).map(id=>record(id).auto))")

    # Four-step investigation, input/range sync, partition, reload and language.
    page.evaluate("go('objective',7)")
    tap(page, "explore", 7)
    expect(page.locator("#i4d-step")).to_have_text("Predice")
    tap(page, "i4d-pred", 0)
    tap(page, "i4d-check")
    expect(page.locator("#i4d-step")).to_have_text("Construye y compara")
    page.locator("#i4d-lanswer").fill("74")
    expect(page.locator("#i4d-lrange")).to_have_value("74")
    tap(page, "i4d-check")
    expect(page.locator("#i4d-status")).to_be_visible()
    tap(page, "i4d-adjust", 1)
    expect(page.locator("#i4d-lrange")).to_have_value("75")
    tap(page, "i4d-check")
    expect(button(page, "i4d-next")).to_be_disabled()
    svg = page.locator("#i4d-lpreview svg")
    expect(svg).to_have_attribute("viewBox", "0 0 360 176")
    box_before = svg.bounding_box()
    capture(page, device, "12a_particion_100")
    tap(page, "i4d-part", 4)
    expect(svg).to_have_attribute("viewBox", "0 0 360 176")
    box_after = svg.bounding_box()
    assert abs(box_after["width"] - box_before["width"]) <= 1
    assert abs(box_after["height"] - box_before["height"]) <= 1
    assert page.evaluate("state.conversionLab.draft==='3' && state.conversionLab.verified")
    capture(page, device, "12_particion")
    tap(page, "i4d-next")
    expect(page.locator("#i4d-step")).to_have_text("Cambia la unidad")
    page.locator("#i4d-lchange").fill("75%")
    tap(page, "i4d-check")
    expect(page.locator("#i4d-status")).to_be_visible()
    page.locator("#i4d-lchange").fill("15")
    snap = page.evaluate("JSON.stringify(state.conversionLab)")
    tap(page, "lang")
    page.reload()
    expect(page.locator("#i4d-step")).to_have_text("Change the whole")
    expect(page.locator("#app")).to_have_attribute("aria-label","Explore: one amount, three languages")
    expect(page.locator("#i4d-lchange")).to_have_value("15")
    assert page.evaluate("JSON.stringify(state.conversionLab)") == snap
    tap(page, "lang")
    page.locator("#i4d-lchange").fill("150")
    page.get_by_role("button", name="Porcentaje", exact=True).click()
    expect(page.locator("#i4d-lchange")).to_have_value("150%")
    capture(page, device, "13_cambio_unidad")
    page.locator("#i4d-lchange").press("Enter")
    expect(page.locator("#i4d-step")).to_have_text("Aplica lo aprendido")
    page.locator("#i4d-ltransfer").fill("5/4")
    tap(page, "i4d-rule", 2)
    tap(page, "i4d-check")
    expect(page.locator("#i4d-status")).to_be_visible()
    tap(page, "i4d-rule", 0)
    tap(page, "i4d-check")
    expect(page.locator("#i4d-step")).to_have_text("Investigación completada")
    assert page.evaluate("state.explored.includes(7) && studied(7) && mastered(7) && validState(state)")
    assert page.evaluate("JSON.stringify(activeSkills(7).map(id=>record(id).auto))") == autos
    capture(page, device, "14_cierre")

    # Real export and re-import (no personal data); verify completed and partial states.
    tap(page, "i4d-new")
    tap(page, "i4d-pred", 3)
    tap(page, "i4d-check")
    page.locator("#i4d-lanswer").fill("59")
    tap(page, "settings")
    with page.expect_download() as waiting:
        tap(page, "export")
    raw = Path(waiting.value.path()).read_bytes()
    exported = json.loads(raw)
    assert exported["conversionLab"]["draft"] == "59"
    page.evaluate("state.conversionLab.draft='1';save()")
    dialogs = []
    def on_dialog(dialog):
        dialogs.append(dialog.type)
        dialog.accept()
    page.on("dialog", on_dialog)
    try:
        page.locator("#upload").set_input_files({"name":"i4d-ficticia.json","mimeType":"application/json","buffer":raw})
        page.wait_for_function("document.getElementById('upload').value === ''")
        page.wait_for_function("state.conversionLab.draft === '59'")
    finally:
        page.remove_listener("dialog", on_dialog)
    assert "confirm" in dialogs
    assert page.evaluate("JSON.stringify(state.conversionLab)") == json.dumps(exported["conversionLab"], ensure_ascii=False, separators=(",",":"))
    assert page.evaluate("JSON.stringify(activeSkills(7).map(id=>record(id).auto))") == autos
    assert page.evaluate("validState(state)")
    page.evaluate("startExplore(7)")
    expect(page.locator("#i4d-lanswer")).to_have_value("59")
    print(f"PASS {device}: representaciones, unidades, porcentajes, exactitud, seis destrezas, investigación y respaldo", flush=True)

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
