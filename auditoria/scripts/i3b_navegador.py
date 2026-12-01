"""I3b · Códigos, parejas y análisis de errores.
Desde la raíz: .venv/bin/python auditoria/scripts/i3b_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i3b"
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
    }""",[expression,id])

def run(page, device):
    page.goto(URL)
    tap(page,"plain")
    tap(page,"finishworld")
    page.locator('[data-act="space"][data-i="0"]:visible').click()
    page.locator('[data-act="objective"][data-i="1"]:visible').click()
    tap(page,"learnfirst")
    fixture(page,"codeQ(-1,10,3,false,true)","code")
    assert page.evaluate("state.lessons.code.example.signature!==current().q.signature")
    expect(page.locator(".i3-example .i3b-slot")).to_have_count(2)
    expect(page.locator("#visual .i3b-slot")).to_have_count(3)
    expect(page.locator("#i3-data")).to_contain_text("Puede empezar por 0")
    expect(page.locator(".question").last).to_contain_text("correcto fuera el último")
    expect(page.locator("#answer")).to_have_attribute("inputmode","numeric")
    capture(page,device,"01_codigos")
    page.locator("#answer").fill("1000")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("repetidas")
    tap(page,"hint")
    tap(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("No puedes volver a usarla")
    page.locator(".i3-organizer summary").click()
    page.locator("#count-notes").fill("10 × 9 × 8")
    snap=page.evaluate("JSON.stringify(current())")
    tap(page,"lang")
    expect(page.locator("#i3-data")).to_contain_text("It may start with 0")
    page.reload()
    assert page.evaluate("JSON.stringify(current())")==snap
    expect(page.locator("#count-notes")).to_have_value("10 × 9 × 8")
    tap(page,"lang")
    page.locator("#answer").fill("719")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("peor caso")
    page.locator("#answer").fill("720")
    tap(page,"check")
    assert page.evaluate("current().ok && !record('code').auto.length")
    expect(page.locator(".feedback .i3b-slot")).to_have_count(3)
    capture(page,device,"02_peor_caso")

    page.evaluate("start(1,'practice','code')")
    fixture(page,"codeQ(-1,4,3,true,false)","code")
    page.locator("#answer").fill("24")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("sí se pueden repetir")
    page.locator("#answer").fill("64")
    tap(page,"check")
    assert page.evaluate("current().ok && current().attempts===2")

    page.evaluate("teaching('pairs')")
    fixture(page,"pairQ(-1,false,8,false)","pairs")
    example_n=page.evaluate("sequencePairData(state.lessons.pairs.example).n")
    expect(page.locator(".i3-example .i3b-pair-table .i3b-included")).to_have_count(example_n*(example_n-1)//2)
    expect(page.locator("#visual .i3b-pair-table .i3b-excluded")).to_have_count(8)
    expect(page.locator("#visual .i3b-pair-table .i3b-included")).to_have_count(0)
    capture(page,device,"03_parejas")
    page.locator("#answer").fill("56")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("dos veces")
    page.locator("#answer").fill("28")
    tap(page,"check")
    assert page.evaluate("current().ok && state.lessons.pairs.done")
    expect(page.locator(".feedback .i3b-included")).to_have_count(28)

    # Challenge: diagnosis and numeric answer with the same data must not earn two credits.
    page.evaluate("""() => {
       start(1,'auto');
       let a=pairQ(-1,true,6,true),b=pairQ(-1,true,6,false);
       for(let q of [a,b]){q.id='double';q.signature=coreSig(q)}
       let s=state.work[state.active];s.items=[item(a),item(b)];s.index=0;render();
    }""")
    expect(page.locator("#visual")).to_be_empty()
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    expect(page.locator(".choices input")).to_have_count(3)
    capture(page,device,"04_analisis_error")
    correct=page.evaluate("current().q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(current().q.correct))")
    page.locator(f'.choices input[value="{correct}"]').check()
    tap(page,"check")
    assert page.evaluate("current().ok && record('double').auto.length===1")
    expect(page.locator(".feedback .i3b-included")).to_have_count(30)
    expect(page.locator(".feedback .i3b-excluded")).to_have_count(6)
    capture(page,device,"05_solucion_ida_vuelta")
    tap(page,"next")
    expect(page.get_by_text("Pregunta de repaso. Puedes resolverla sin sumar otra evidencia.",exact=True)).to_be_visible()
    page.locator("#answer").fill("30")
    tap(page,"check")
    assert page.evaluate("current().ok && current().seenBefore && record('double').auto.length===1 && validState(state)")

    # New numbers: actual error after unaided challenge, followed by practice with a different variant.
    page.evaluate("""() => {
       let q=pairQ(-1,true,7,false);q.id='double';q.signature=coreSig(q);
       state.work[state.active].items.push(item(q));state.work[state.active].index=2;render();
    }""")
    page.locator("#answer").fill("49")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("consigo mismo")
    assert page.evaluate("current().finished && !current().ok")
    previous=page.evaluate("current().q.signature")
    tap(page,"reinforce")
    assert page.evaluate("current().q.signature")!=previous
    assert page.evaluate("state.active==='practice:family:double' && validState(state)")
    print(f"PASS {device}: códigos, peor caso, parejas, diagnóstico, ayudas y novedad",flush=True)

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
