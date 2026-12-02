"""Prueba focalizada de I2a. Desde la raíz: .venv/bin/python auditoria/scripts/i2a_navegador.py"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i2a"
OUT.mkdir(parents=True, exist_ok=True)

def action(page, name, i=None):
    selector = f'[data-act="{name}"]'
    if i is not None:
        selector += f'[data-i="{i}"]'
    return page.locator(selector + ":visible").first

def tap(page, name, i=None):
    action(page, name, i).click()

def layout(page, label):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"Desbordamiento horizontal: {label}"

def capture(page, device, name):
    layout(page, name)
    if device in ("ipad", "movil"):
        page.screenshot(path=str(OUT / f"{device}_{name}.png"), full_page=True)

def run(page, device):
    page.goto(URL)
    expect(action(page, "mix")).to_have_attribute("aria-pressed", "true")
    expect(action(page, "finishworld")).to_be_enabled()
    capture(page, device, "01_modos")
    tap(page, "favorites")
    expect(action(page, "finishworld")).to_be_disabled()
    tap(page, "toggleworld", 7)
    expect(action(page, "toggleworld", 7)).to_have_attribute("aria-pressed", "true")
    tap(page, "plain")
    tap(page, "favorites")
    expect(action(page, "toggleworld", 7)).to_have_attribute("aria-pressed", "true")
    tap(page, "lang")
    expect(action(page, "toggleworld", 7)).to_have_attribute("aria-pressed", "true")
    expect(action(page, "favorites")).to_contain_text("favourite")
    tap(page, "lang")
    expect(page.locator(".i2-worlds [role=status]")).to_contain_text("1 mundo seleccionado")
    assert page.locator(".worldgrid .world").count() == 12
    # Las últimas tarjetas deben estar realmente accesibles, sin quedar tapadas por Continuar.
    for i in (10, 11):
        tap(page, "toggleworld", i)
        expect(action(page, "toggleworld", i)).to_have_attribute("aria-pressed", "true")
        tap(page, "toggleworld", i)
    assert page.evaluate("""() => document.querySelector('.i2-world-continue').getBoundingClientRect().top >= document.querySelector('.worldgrid').getBoundingClientRect().bottom""")
    capture(page, device, "02_favoritos")
    tap(page, "finishworld")
    assert page.evaluate("JSON.stringify(state.prefs)") == "[7]"
    assert page.evaluate("state.plain") is False
    capture(page, device, "03_inicio")

    # Perfil ficticio: tres aciertos del mismo tipo no bastan para completar el objetivo.
    page.evaluate("""() => {
        let seen = [];
        for (let i=0;i<3;i++) {
            let q=make('equiv',-1,seen);
            seen.push(q.signature);
        }
        record('equiv').auto=seen;
        save();
        render();
    }""")
    tap(page, "space", 1)
    tap(page, "objective", 6)
    assert page.evaluate("!mastered(6) && goalDetails(6).remaining===2")
    expect(page.locator(".i2-goal")).to_contain_text("Te faltan 2 aciertos nuevos")
    expect(page.locator(".i2-goal")).to_contain_text("Simplificar fracciones")
    expect(page.locator(".i2-goal [role=progressbar]")).to_have_attribute("aria-valuenow", "1")
    expect(page.locator(".i2-goal [role=progressbar]")).to_have_attribute("aria-valuemax", "3")
    capture(page, device, "04_objetivo")

    # Atrás y adelante reales del navegador: una respuesta parcial debe sobrevivir.
    page.locator('.i2-types summary').click()
    page.locator('[data-act="family"][data-id="reduce"]:visible').click()
    page.locator("#answer").fill("7/")
    saved = page.evaluate("JSON.stringify(current())")
    page.go_back()
    page.wait_for_function("state.screen==='objective' && state.active===6")
    page.go_forward()
    page.wait_for_function("state.screen==='exercise'")
    expect(page.locator("#answer")).to_have_value("7/")
    assert page.evaluate("JSON.stringify(current())") == saved
    page.reload()
    expect(page.locator("#answer")).to_have_value("7/")
    tap(page, "home")
    expect(page.locator(".i2-next")).to_contain_text("Simplificar fracciones")
    capture(page, device, "05_continuar")
    print(f"PASS {device}: modos, objetivos, borrador, historial y diseño sin desbordamiento", flush=True)

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        devices = [
            ("ipad", {**p.devices["iPad (gen 7)"], "viewport": {"width":820,"height":1180}}),
            ("movil", {"viewport":{"width":390,"height":844},"has_touch":True,"is_mobile":True,"device_scale_factor":1}),
            ("pc", {"viewport":{"width":1280,"height":800}}),
        ]
        for label, opts in devices:
            context = browser.new_context(**opts)
            context.route("**/*", lambda route: route.fulfill(body=HTML, content_type="text/html; charset=utf-8") if route.request.url==URL else route.abort())
            page = context.new_page()
            page.set_default_timeout(5000)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            try:
                run(page,label)
                assert not errors, errors
            finally:
                context.close()
        browser.close()
    print("Capturas:", OUT)

if __name__ == "__main__":
    main()
