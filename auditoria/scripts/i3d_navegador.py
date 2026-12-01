"""I3d: rutas y descubrimiento de saludos.
Desde la raíz: .venv/bin/python auditoria/scripts/i3d_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[2]
HTML=(ROOT/"racionalesMYP3.html").read_bytes()
URL="http://levelup.test/racionalesMYP3.html"
OUT=ROOT/"auditoria"/"capturas"/"i3d"
OUT.mkdir(parents=True,exist_ok=True)

def tap(page,action):
    page.locator(f'[data-act="{action}"]:visible').first.click()

def capture(page,device,name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), name
    if device=="ipad":
        page.screenshot(path=str(OUT/f"ipad_{name}.png"),full_page=True)

def run(page,device):
    page.goto(URL)
    tap(page,"plain")
    tap(page,"finishworld")
    page.locator('[data-act="space"][data-i="0"]:visible').click()
    page.locator('[data-act="objective"][data-i="3"]:visible').click()
    tap(page,"learnfirst")
    page.evaluate("""() => {
        let q=routesQ(-1,3,2);q.id='routes';q.signature=coreSig(q);
        state.lessons.routes.item=item(q);render();
    }""")
    expect(page.locator(".i3-example .i3d-route-grid")).to_be_visible()
    expect(page.locator("#visual .i3d-route-grid")).to_be_visible()
    assert page.evaluate("state.lessons.routes.example.signature!==current().q.signature")
    page.locator("#visual details summary").click()
    page.locator('[data-route-note="5"]').fill("2")
    expect(page.locator('[data-route-note="5"]')).to_be_focused()
    page.locator('[data-route-note="6"]').fill("3")
    page.locator('[data-route-note="7"]').fill("4")
    page.locator('[data-route-note="9"]').fill("3")
    page.locator('[data-route-note="10"]').fill("6")
    expect(page.locator("#i3d-route-map svg text").filter(has_text="6")).to_be_visible()
    assert page.locator("#visual .i3d-endpoint-text").count()==2
    for el in page.locator("#visual .i3d-endpoint-text").all():
        assert el.evaluate("e=>getComputedStyle(e).fill")=="rgb(255, 255, 255)"
    capture(page,device,"01_rutas")
    snap=page.evaluate("JSON.stringify(current())")
    tap(page,"lang")
    expect(page.locator('[data-route-note="10"]')).to_have_value("6")
    expect(page.locator("#i3d-route-map svg")).to_have_attribute("aria-label","Grid of 3 steps right and 2 up. A at bottom left; B at top right.")
    page.reload()
    assert page.evaluate("JSON.stringify(current())")==snap
    tap(page,"lang")
    page.locator("#answer").fill("5")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("pasos de un camino")
    tap(page,"hint")
    tap(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("1 + 1")
    page.locator("#answer").fill("10")
    tap(page,"check")
    assert page.evaluate("current().ok && !record('routes').auto.length")
    expect(page.locator(".feedback .i3d-route-grid")).to_be_visible()
    expect(page.locator(".feedback .i3d-route-grid")).to_have_attribute("aria-label","Cuadrícula de 3 pasos a la derecha y 2 hacia arriba. A abajo a la izquierda; B arriba a la derecha. Llegadas por filas desde abajo: 1, 1, 1, 1; 1, 2, 3, 4; 1, 3, 6, 10")
    capture(page,device,"02_solucion_rutas")

    # Challenge has neither computed arrivals nor a guided note grid.
    page.evaluate("""() => {
        start(3,'auto');let w=state.work[state.active];
        for(let [x,y] of [[4,3],[4,2],[3,2],[4,4],[3,3]]){
            if(x===y)continue;
            let a=routesQ(-1,x,y),b=routesQ(-1,y,x);
            for(let q of [a,b]){q.id='routes';q.signature=coreSig(q)}
            if(seenInHistory(a)||seenInHistory(b))continue;
            w.items=[item(a),item(b)];w.index=0;render();
            return;
        }
        throw Error('No unused challenge fixture');
    }""")
    assert page.evaluate("!current().seenBefore")
    total=page.evaluate("val(current().q.answer)")
    expect(page.locator("#visual .i3d-route-grid")).to_be_visible()
    expect(page.locator("[data-route-note]")).to_have_count(0)
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    assert page.locator("#visual svg text").all_text_contents()==["A","B"] or set(page.locator("#visual svg text").all_text_contents())=={"A","B",""}
    page.locator("#answer").fill(str(total))
    tap(page,"check")
    assert page.evaluate("current().ok && record('routes').auto.length===1")
    tap(page,"next")
    page.locator("#answer").fill(str(total))
    tap(page,"check")
    assert page.evaluate("current().ok && current().seenBefore && record('routes').auto.length===1 && validState(state)")

    # Actual exploration navigation; no general rule shown before the fourth phase.
    page.evaluate("go('objective',3)")
    tap(page,"explore")
    expect(page.locator(".exercise h2")).to_have_text("Experimenta: 3 personas")
    assert page.evaluate("state.work['explore:3'].items.length===5")
    for n,total in [(3,3),(4,6),(5,10)]:
        expect(page.locator(".exercise h2")).to_have_text(f"Experimenta: {n} personas")
        assert "n × (n − 1)" not in page.locator(".exercise").inner_text()
        expect(page.locator("[data-greet-mark]")).to_have_count(total)
        page.locator('[data-greet-mark="0"]').check()
        expect(page.locator("#i3d-greet-graph svg")).to_have_attribute("aria-label",f"{n} personas. Parejas marcadas: A–B")
        if n==3:
            page.locator('[data-greet-mark="0"]').uncheck()
            expect(page.locator("#i3d-greet-graph svg")).to_have_attribute("aria-label","3 personas. Parejas marcadas: ninguna")
            page.locator('[data-greet-mark="0"]').check()
            before=page.evaluate("JSON.stringify(current())")
            tap(page,"lang")
            expect(page.locator('[data-greet-mark="0"]')).to_be_checked()
            page.reload()
            assert page.evaluate("JSON.stringify(current())")==before
            tap(page,"lang")
        for k in range(total):
            page.locator(f'[data-greet-mark="{k}"]').check()
        if n==5:
            assert page.locator(".i3d-greet-pairs label").evaluate_all("els=>els.every(e=>getComputedStyle(e).whiteSpace==='nowrap' && e.scrollWidth<=e.clientWidth+1)")
            capture(page,device,"03_experimenta")
        page.locator("#answer").fill(str(total))
        tap(page,"check")
        assert page.evaluate("current().ok && !record('pairrule').auto.length")
        assert "n × (n − 1)" not in page.locator(".exercise").inner_text()
        tap(page,"next")
    expect(page.locator(".exercise h2")).to_have_text("Descubre la regla")
    expect(page.locator("table caption")).to_have_text("Resultados de la investigación")
    capture(page,device,"04_generaliza")
    correct=page.evaluate("current().q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(current().q.correct))")
    page.locator(f'.choices input[value="{correct}"]').check()
    tap(page,"check")
    assert page.evaluate("current().ok")
    tap(page,"next")
    expect(page.locator(".exercise h2")).to_have_text("Aplica la regla")
    page.locator("#answer").fill("66")
    tap(page,"check")
    assert page.evaluate("current().ok && !record('pairrule').auto.length")
    capture(page,device,"05_aplica")
    tap(page,"next")
    expect(page.get_by_text("¡Has completado la investigación! Ya puedes aplicar la regla en otros grupos.",exact=True)).to_be_visible()
    assert page.evaluate("state.explored.includes(3)&&validState(state)")
    page.reload()
    assert page.evaluate("state.explored.includes(3)&&validState(state)")
    print(f"PASS {device}: rutas, anotaciones, desafío, cinco fases, idioma y guardado",flush=True)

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
