"""I2b · Prueba de navegador. .venv/bin/python auditoria/scripts/i2b_navegador.py"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i2b"
OUT.mkdir(parents=True, exist_ok=True)

def button(page, action):
    return page.locator(f'[data-act="{action}"]:visible').first

def tap(page, action):
    button(page, action).click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"{device}_{name}.png"), full_page=True)

def run(page, device):
    page.goto(URL)
    tap(page, "plain")
    tap(page, "finishworld")
    page.locator('[data-act="space"][data-i="1"]:visible').click()
    page.locator('[data-act="objective"][data-i="6"]:visible').click()
    tap(page, "learnfirst")
    # Fijar datos de prueba para que las comprobaciones sean reproducibles.
    page.evaluate("""() => {
      let l=state.lessons.equiv;
      l.item=item(explicitEquiv(3,5,4,true));
      l.example=explicitEquiv(2,3,2,true);
      l.retiredExamples=[];
      render();
    }""")
    expect(page.locator(".i2b-example")).to_be_visible()
    expect(page.locator(".i2b-example")).to_contain_text("Observa un ejemplo")
    assert page.evaluate("!sameEquivData(state.lessons.equiv.item.q,state.lessons.equiv.example)")
    expect(page.locator("#visual")).to_be_empty()
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    expect(page.locator('[data-mode="auto"]:visible')).to_have_count(0)
    capture(page, device, "01_microleccion")
    page.locator("#answer").fill("1 2")
    tap(page, "check")
    assert page.evaluate("current().attempts===0 && !current().finished")
    page.locator("#answer").fill("18")
    tap(page, "check")
    expect(page.locator(".feedback")).to_contain_text("sumado")
    expect(page.locator(".feedback")).to_contain_text("Todavía no es correcto.")
    assert page.evaluate("current().attempts===1 && !current().finished")
    tap(page, "hint")
    expect(page.locator(".i2b-hints")).to_contain_text("Recuerda la idea")
    assert page.evaluate("current().hints===1")
    expect(button(page, "hint")).to_contain_text("Otra pista")
    tap(page, "hint")
    expect(page.locator(".i2b-hints")).to_contain_text("Encuentra el paso intermedio")
    expect(page.locator(".i2b-hints")).to_contain_text("5 × □ = 20")
    assert page.evaluate("current().hints===2 && current().attempts===1")
    capture(page, device, "02_pistas")
    snap = page.evaluate("JSON.stringify(current())")
    tap(page, "lang")
    expect(page.locator(".i2b-hints")).to_contain_text("Find the intermediate step")
    assert page.evaluate("JSON.stringify(current())") == snap
    page.reload()
    expect(page.locator("#answer")).to_have_value("18")
    assert page.evaluate("JSON.stringify(current())") == snap
    tap(page, "lang")
    page.locator(".i2b-more summary").click()
    tap(page, "equivlab")
    tap(page, "eqmultiply")
    tap(page, "eqback")
    assert page.evaluate("JSON.stringify(current())") == snap
    tap(page, "hint")
    expect(page.locator(".feedback .i2b-worked")).to_be_visible()
    assert page.evaluate("current().finished && !current().ok && !state.lessons.equiv.done && !record('equiv').auto.length")
    expect(page.locator(".feedback.i2b-study")).to_be_visible()
    expect(page.locator(".feedback .i2b-picture")).to_be_visible()
    expect(button(page, "learnretry")).to_have_class("primary")
    expect(page.locator('.i2b-more [data-act="equivlab"]')).not_to_be_visible()
    capture(page, device, "03_solucion")
    old = page.evaluate("current().q.signature")
    tap(page, "learnretry")
    assert page.evaluate("current().q.signature") != old
    assert page.evaluate("current().hints===0 && !current().finished")
    assert page.evaluate("validState(state)")
    answer = page.evaluate("String(current().q.answer[0])")
    page.locator("#answer").fill(answer)
    tap(page, "check")
    assert page.evaluate("state.lessons.equiv.done && !record('equiv').auto.length")
    expect(button(page, "family")).to_be_visible()

    # Comprobar tres casos controlados en desafío, sin cambiar el criterio de dominio.
    page.evaluate("""() => {
      state.records.equiv.auto=[];
      start(6,'auto');
      let s=state.work[state.active];
      s.items=[item(explicitEquiv(1,6,4,true)),item(explicitEquiv(1,6,3,true)),item(explicitEquiv(1,6,2,true))];
      s.index=0;render();
    }""")
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    expect(page.locator("#visual")).to_be_empty()
    page.locator("#answer").fill("999")
    tap(page, "check")
    assert page.evaluate("current().finished && !current().ok")
    expect(page.locator(".feedback .i2b-worked")).to_be_visible()
    expect(page.locator("#visual")).to_be_empty()
    expect(page.locator(".feedback .i2b-picture")).to_be_visible()
    assert page.evaluate("""() => document.querySelector('.feedback .i2b-worked').getBoundingClientRect().bottom <= document.querySelector('.feedback .i2b-picture').getBoundingClientRect().top""")
    capture(page, device, "04_desafio_error")
    tap(page, "next")
    page.locator("#answer").fill("3")
    snap = page.evaluate("current().q.signature")
    tap(page, "assist")
    expect(page.locator("#answer")).to_have_value("3")
    assert page.evaluate("current().q.signature") == snap
    tap(page, "hint")
    tap(page, "check")
    assert page.evaluate("current().ok && current().assisted && !record('equiv').auto.length")
    tap(page, "next")
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    assert page.evaluate("!current().assisted")
    # Independent question: choose an unseen mathematical key, not a reserved lesson example.
    page.evaluate("""() => {
      let a=avoidFor('equiv');
      let q;
      outer: for(let d=2;d<=6;d++)for(let n=1;n<d;n++)for(let k=2;k<=4;k++){
        let t=explicitEquiv(n,d,k,true);
        if(!a.includes(t.signature)){q=t;break outer}
      }
      if(!q)throw Error('fixture exhausted');
      state.work[state.active].items[2]=item(q);render();
    }""")
    page.locator("#answer").fill(page.evaluate("String(current().q.answer[0])"))
    tap(page, "check")
    assert page.evaluate("current().ok && record('equiv').auto.length===1")
    tap(page, "next")
    expect(page.get_by_role("heading", name="¡Actividad terminada!")).to_be_visible()
    # Práctica: resolver tras mostrar la solución lleva a otra variante; no concede dominio.
    page.evaluate("start(6,'practice','equiv')")
    old = page.evaluate("current().q.signature")
    for _ in range(3):
        tap(page, "hint")
    tap(page, "reinforce")
    assert page.evaluate("current().q.signature") != old
    assert page.evaluate("!current().finished && record('equiv').auto.length===1 && validState(state)")
    print(f"PASS {device}: microlección, ayuda, idioma, borrador, solución, refuerzo y dominio", flush=True)

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        for label, opts in [
            ("ipad", {**p.devices["iPad (gen 7)"],"viewport":{"width":820,"height":1180}}),
            ("movil", {"viewport":{"width":390,"height":844},"has_touch":True,"is_mobile":True,"device_scale_factor":1}),
            ("pc", {"viewport":{"width":1280,"height":800}})
        ]:
            context = browser.new_context(**opts)
            context.route("**/*", lambda route: route.fulfill(body=HTML,content_type="text/html; charset=utf-8") if route.request.url==URL else route.abort())
            page=context.new_page()
            page.set_default_timeout(6000)
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            try:
                run(page,label)
                assert not errors, errors
            finally:
                context.close()
        browser.close()
    print("Capturas:", OUT)

if __name__ == "__main__":
    main()
