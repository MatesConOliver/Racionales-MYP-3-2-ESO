"""I3a · Conteo: árboles, restricciones y elección de estrategia.
Desde la raíz: .venv/bin/python auditoria/scripts/i3a_navegador.py
"""
from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "racionalesMYP3.html").read_bytes()
URL = "http://levelup.test/racionalesMYP3.html"
OUT = ROOT / "auditoria" / "capturas" / "i3a"
OUT.mkdir(parents=True, exist_ok=True)

def button(page, action):
    return page.locator(f'[data-act="{action}"]:visible').first

def tap(page, action):
    button(page, action).click()

def capture(page, device, name):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), name
    if device == "ipad":
        page.screenshot(path=str(OUT / f"ipad_{name}.png"), full_page=True)

def set_question(page, id, a, b, c, blocked=0):
    page.evaluate("""([id,a,b,c,blocked]) => {
        let q=countTreeQ(-1,blocked>0,a,b,c,blocked);q.id=id;q.signature=coreSig(q);
        if(state.screen==='learn')state.lessons[id].item=item(q);
        else state.work[state.active].items[state.work[state.active].index]=item(q);
        render();
    }""", [id,a,b,c,blocked])

def run(page, device):
    page.goto(URL)
    tap(page, "plain")
    tap(page, "finishworld")
    page.locator('[data-act="space"][data-i="0"]:visible').click()
    page.locator('[data-act="objective"][data-i="0"]:visible').click()
    tap(page, "learnfirst")
    set_question(page, "tree", 3,2,2)
    assert page.evaluate("state.lessons.tree.example.signature!==current().q.signature")
    expect(page.locator(".i2b-example .choice-tree")).to_be_visible()
    expect(page.locator(".i3-example")).to_have_attribute("open","")
    expect(page.locator("#visual [data-gap-node]")).to_have_count(2)
    expect(page.locator("#i3-data .i3-categories section")).to_have_count(3)
    expect(page.locator("#answer")).to_have_attribute("placeholder","")
    capture(page, device, "01_microleccion")

    # Incomplete branches are actual decisions, not only a decorative image.
    page.locator("#answer").fill("12")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("Completa las ramas")
    expect(page.locator(".i2b-example .choice-tree")).not_to_be_visible()
    page.locator(".i3-example summary").click()
    expect(page.locator(".i2b-example .choice-tree")).to_be_visible()
    page.locator(".i3-example summary").click()
    assert page.evaluate("current().attempts===0 && !current().finished")
    page.locator("#i3gap-0").select_option("0")
    page.locator("#i3gap-1").select_option("1")
    expect(page.locator("#visual [data-gap-node='0']")).to_have_text(page.evaluate("tr(current().q.visual.names[1][0])"))
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("Revisa las ramas")
    assert page.evaluate("current().attempts===1 && !current().ok")
    page.locator("#i3gap-0").select_option("1")
    page.locator(".i3-organizer summary").click()
    page.locator("#count-notes").fill("3 × 2 × 2")
    snapshot=page.evaluate("JSON.stringify(current())")
    tap(page,"lang")
    expect(page.locator(".i3-gap-controls")).to_contain_text("Complete the missing branches")
    expect(page.locator("#i3gap-0")).to_have_value("1")
    expect(page.locator("#count-notes")).to_have_value("3 × 2 × 2")
    page.reload()
    assert page.evaluate("JSON.stringify(current())")==snapshot
    tap(page,"lang")
    tap(page,"check")
    assert page.evaluate("current().ok && state.lessons.tree.done && !record('tree').auto.length")

    # Two incompatible first/second combinations. Incorrect sum and product diagnostics.
    page.evaluate("start(0,'practice','restrict')")
    set_question(page,"restrict",3,2,2,2)
    expect(page.locator("#visual .invalid-node")).to_have_count(2)
    expect(page.locator("#visual [data-gap-node]")).to_have_count(2)
    expect(page.locator("#i3-data .i3-restrictions")).to_be_visible()
    capture(page, device, "02_restricciones")
    for i in range(2):
        page.locator(f"#i3gap-{i}").select_option("1")
    page.locator("#answer").fill("12")
    tap(page,"check")
    expect(page.locator("#i2c-feedback")).to_contain_text("incompatibles")
    tap(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("Multiplica")
    tap(page,"hint")
    expect(page.locator(".i2b-hints")).to_contain_text("Encuentra el paso intermedio")
    page.locator("#answer").fill("8")
    tap(page,"check")
    assert page.evaluate("current().ok && current().hints===2 && !record('restrict').auto.length")
    expect(page.locator(".feedback .i2b-worked")).to_be_visible()
    page.get_by_text("Ver el árbol completo",exact=True).click()
    expect(page.locator(".feedback .valid-leaf")).to_have_count(8)
    capture(page, device, "03_solucion")

    # Challenge does not expose the answer in a completed tree.
    page.evaluate("start(0,'auto')")
    # Choose a genuinely new challenge, not a random earlier worked example.
    # A retired example still reserves its mathematical identity.
    challenge=page.evaluate("""() => {
        for(let [a,b,c] of [[4,3,3],[4,3,4],[4,2,4],[3,3,4],[3,3,3]]){
            let q=countTreeQ(-1,false,a,b,c,0);q.id='tree';q.signature=coreSig(q);
            if(!seenInHistory(q)){
                let w=state.work[state.active];w.items[w.index]=item(q);render();
                if(current().seenBefore)throw Error('Fixture is not new');
                return [a,b,c];
            }
        }
        throw Error('No unused challenge fixture');
    }""")
    a,b,c=challenge
    expect(page.locator("#visual")).to_be_empty()
    expect(page.locator(".i3-gap-controls")).to_have_count(0)
    expect(page.locator('[data-act="hint"]')).to_have_count(0)
    page.locator(".i3-organizer summary").click()
    page.locator("#count-notes").fill(f"{a} × {b} × {c}")
    page.locator("#answer").fill(str(a*b*c))
    capture(page, device, "04_desafio")
    snap=page.evaluate("JSON.stringify(current())")
    tap(page,"home")
    page.evaluate("go('exercise','auto:0')")
    assert page.evaluate("JSON.stringify(current())")==snap
    tap(page,"check")
    assert page.evaluate("current().ok && current().attempts===1 && current().hints===0 && record('tree').auto.length===1")

    # Choice of strategy requires both method and reason. Example uses contrast.
    page.evaluate("""() => {
      teaching('method');
      let q=methodQ(-1,2,3,4,2);q.id='method';q.signature=coreSig(q);
      state.lessons.method.item=item(q);
      let e=methodQ(-1,0,2,3,2);e.id='method';e.signature=coreSig(e);
      state.lessons.method.example=e;render();
    }""")
    assert page.evaluate("countData(state.lessons.method.example).k!==countData(current().q).k")
    expect(page.locator(".choices input")).to_have_count(3)
    expect(page.locator(".i3-method-table td")).to_have_count(6)
    expect(page.locator(".i3-method-table")).to_be_visible()
    expect(page.locator(".question").last).to_contain_text("único recuerdo")
    capture(page, device, "05_metodo")
    correct=page.evaluate("current().q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(current().q.correct))")
    page.locator(f'.choices input[value="{correct}"]').check()
    tap(page,"check")
    assert page.evaluate("current().ok && validState(state)")
    expect(page.locator(".feedback")).to_contain_text("3 + 4")
    expect(page.locator(".i3-method-table")).not_to_be_visible()
    print(f"PASS {device}: microlección, ramas, restricciones, novedad, organización, método y guardado", flush=True)

def main():
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        for device, opts in [
            ("ipad",{**p.devices["iPad (gen 7)"],"viewport":{"width":820,"height":1180}}),
            ("movil",{"viewport":{"width":390,"height":844},"has_touch":True,"is_mobile":True,"device_scale_factor":1}),
            ("pc",{"viewport":{"width":1280,"height":800}})
        ]:
            context=browser.new_context(**opts)
            context.route("**/*",lambda route:route.fulfill(body=HTML,content_type="text/html; charset=utf-8") if route.request.url==URL else route.abort())
            page=context.new_page()
            page.set_default_timeout(6000)
            errors=[]
            page.on("pageerror",lambda err:errors.append(str(err)))
            try:
                run(page,device)
                assert not errors,errors
            finally:
                context.close()
        browser.close()
    print("Capturas:",OUT)

if __name__=="__main__":
    main()
