"""Desde la raíz: python auditoria/scripts/i1_navegador.py (Playwright y Chromium)."""
import json
import os
from pathlib import Path
import shutil
import subprocess
from playwright.sync_api import sync_playwright, expect

BASE = Path(__file__).resolve().parents[2]
URL = "http://levelup.test/racionalesMYP3.html"
KEY = "levelup-ration-myp3-v1"
REFERENCE = "9fea961d7888d5847e0cbf4569ccaf73e4516e56"
CURRENT = (BASE / "racionalesMYP3.html").read_bytes()
OLD = subprocess.check_output(["git", "show", REFERENCE + ":racionalesMYP3.html"], cwd=BASE)
V16 = (BASE / "referencias/level-up-racionales-2eso-v1.6.html").read_bytes()


def act(page, action):
    page.locator(f'[data-act="{action}"]:visible').first.click()


def download(page, action):
    with page.expect_download() as waiting:
        act(page, action)
    return Path(waiting.value.path()).read_bytes()


def upload(page, raw, decision, kind):
    dialogs = []
    def answer(dialog):
        dialogs.append(dialog.type)
        (dialog.accept if decision else dialog.dismiss)()
    page.once("dialog", answer)
    page.locator("#upload").set_input_files({"name": "ficticia.json", "mimeType": "application/json", "buffer": raw})
    page.wait_for_function("document.getElementById('upload').value === ''")
    assert dialogs == [kind], dialogs


def reset(page, decision):
    page.once("dialog", lambda dialog: (dialog.accept if decision else dialog.dismiss)())
    act(page, "reset")


def preferences(page):
    act(page, "favorites")  # I2a: explicit personalisation mode.
    page.locator('[data-act="toggleworld"][data-i="5"]').click()
    act(page, "finishworld")
    page.evaluate("start(5,'practice','uparea')")
    assert page.evaluate("current().q.world") == 5
    page.evaluate("go('worlds')")
    page.locator('[data-act="toggleworld"][data-i="5"]').click()
    page.locator('[data-act="toggleworld"][data-i="7"]').click()
    act(page, "finishworld")
    act(page, "resume")
    assert page.evaluate("current().q.world") == 7
    page.locator("#answer").fill("4")
    act(page, "hint")
    initial = page.evaluate("JSON.stringify(current())")
    page.evaluate("go('worlds')")
    act(page, "plain")
    act(page, "finishworld")
    act(page, "resume")
    expect(page.get_by_role("note")).to_contain_text("empezado")
    act(page, "lang")
    expect(page.get_by_role("note")).to_contain_text("already started")
    page.reload()
    assert page.evaluate("JSON.stringify(current())") == initial
    expect(page.locator("#answer")).to_have_value("4")
    page.evaluate("start(12,'practice','add')")
    assert page.evaluate("current().q.world") == -1
    page.locator("#answer").fill("1 /")
    act(page, "hint")
    before_lab = page.evaluate("JSON.stringify(current())")
    page.locator("details.i5e-resources > summary").click()
    act(page, "equivlab")
    act(page, "eqmultiply")
    act(page, "eqdivide")
    act(page, "eqback")
    assert page.evaluate("JSON.stringify(current())") == before_lab


def backups(page):
    act(page, "settings")
    page.locator("#artVisible").uncheck()
    page.locator("#artRemote").uncheck()
    original = download(page, "export")
    snapshot = json.loads(original)
    assert snapshot["visualPrefs"] == {"visible": False, "remote": False}
    for invalid in [{"explored": None}, {"rewardConfig": {}}, {"active": "absent", "screen": "exercise"}]:
        upload(page, json.dumps({**snapshot, **invalid}).encode(), True, "alert")
        assert json.loads(download(page, "export")) == snapshot
    reset(page, False)
    assert json.loads(download(page, "export")) == snapshot
    reset(page, True)
    act(page, "settings")
    reset_state = json.loads(download(page, "export"))
    assert not reset_state["work"]
    upload(page, original, False, "confirm")
    assert json.loads(download(page, "export")) == reset_state
    upload(page, original, True, "confirm")
    page.reload()
    assert json.loads(download(page, "export")) == snapshot
    assert not page.locator("#artVisible").is_checked()
    assert not page.locator("#artRemote").is_checked()
    previous = json.loads(download(page, "previous"))
    assert previous == reset_state
    page.evaluate("go('exercise','practice:family:add')")
    expect(page.locator("#answer")).to_have_value("1 /")


def parser_and_powers(page):
    # A generated reduction with an independently specified answer.
    page.evaluate("""() => {state.onboard=true;start(6,'auto');let s=state.work[state.active];
      s.index=s.items.findIndex(x=>x.q.id==='reduce');for(let i=0;i<10000;i++){let q=make('reduce',-1);
      if(q.mathData[0]===-5&&q.mathData[1]===10){s.items[s.index]=item(q);render();return}}throw Error('fixture')}""")
    for value, attempts in [("1 2", 0), ("-2 / 4", 1), ("−0,5", 2), ("1 / −2", 3)]:
        page.locator("#answer").fill(value)
        act(page, "check")
        assert page.evaluate("current().attempts") == attempts
    assert page.evaluate("current().ok && !record('reduce').auto.length")
    page.evaluate("""() => {start(19,'practice','sameexpdiv');
        const q={...lawQ(-1,'sameexpdiv'),id:'sameexpdiv'};q.signature=coreSig(q);
        if(!validQuestion(q))throw Error('historical positive base');
        state.work[state.active].items[0]=item(q);render()}""")
    expect(page.locator(".question")).to_contain_text("positiva")
    act(page, "lang")
    expect(page.locator(".question")).to_contain_text("positive")
    answer = page.evaluate("""() => {let [[a,b],[c,d]]=current().q.mathData;return (a*d)+'/'+(b*c)}""")
    page.locator("#answer").fill(answer)
    act(page, "check")
    assert page.evaluate("current().ok")


def failed_storage(page):
    page.evaluate("localStorage.setItem('levelup-ration-myp3-v1','{partida-truncada')")
    page.reload()
    expect(page.locator("#notice")).to_contain_text("ilegible")
    assert download(page, "original") == b"{partida-truncada"
    act(page, "settings")
    expect(page.locator("#notice")).to_contain_text("ilegible")
    reset(page, True)
    expect(page.locator("#notice")).to_be_empty()
    baseline = page.evaluate("localStorage.getItem(KEY)")
    page.evaluate("() => {Storage.prototype.setItem=function(){throw new DOMException('fixture','QuotaExceededError')}}")
    act(page, "settings")
    expect(page.locator("#notice")).to_contain_text("No se ha podido guardar")
    assert page.evaluate("localStorage.getItem(KEY)") == baseline
    assert json.loads(download(page, "export"))["screen"] == "settings"
    page.reload()
    page.evaluate("localStorage.setItem(KEY,'{unread')")
    page.add_init_script("Storage.prototype.getItem=function(){throw Error('blocked fixture')}")
    page.reload()
    expect(page.locator("#notice")).to_contain_text("No se puede leer")


def legacy(page, served, source):
    served[0] = source
    page.reload()
    page.evaluate("""() => {state.onboard=true;state.prefs=[5];start(5,'practice','uparea');
      current().draft='7';current().hints=1;state.globalDone=true;save()}""")
    raw = page.evaluate("localStorage.getItem(KEY)")
    served[0] = CURRENT
    page.reload()
    expect(page.locator("#answer")).to_have_value("7")
    assert page.evaluate("[state.version,current().hints,state.globalDone]") == [2, 1, True]
    act(page, "settings")
    assert download(page, "migrationCopy") == raw.encode()
    # Explicit import of the historical export also migrates before replacement.
    upload(page, raw.encode(), True, "confirm")
    expect(page.locator("#answer")).to_have_value("7")


def novelty_and_review(page):
    # Recreate two previously reserved routes with the same 3 by 2 grid.
    page.evaluate("""() => {
      state.onboard=true;start(3,'auto');let s=state.work['auto:3'];s.index=s.items.findIndex(x=>x.q.id==='routes');
      s.items[s.index]=item(countingQuestion('routes',3,[3,2]));
      const second=countingQuestion('routes',11,[3,2]);
      state.work['practice:family:routes']={mode:'practice',objective:3,created:1,items:[item(second)],index:0};
      go('exercise','practice:family:routes');
    }""")
    page.locator("#answer").fill("10")
    act(page, "check")
    page.evaluate("go('exercise','auto:3')")
    expect(page.get_by_text("Pregunta de repaso.", exact=False)).to_be_visible()
    page.locator("#answer").fill("10")
    act(page, "check")
    assert page.evaluate("[current().ok,record('routes').auto.length]") == [True, 0]
    # Seed prior independent evidence. Exercise the time threshold and the review UI.
    page.evaluate("""() => {
      state.plain=true;for(const [skill,id] of i5dSkills()){
        const q=i5dGenerate(-1,id,avoidFor(id),z=>z.skill===skill&&z.m===(skill==='undo'?'undo':skill==='zero'?'interpret':'calc'));
        const x=item(q);Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'auto');
      }go('reviews')
    }""")
    expect(page.locator('[data-act="spaced"]')).to_have_count(0)
    page.evaluate("for(let id of ['signadd','signsub'])record(id).first-=86400001;render()")
    act(page, "spaced")
    page.evaluate("""() => {const s=state.work.spaced;
        for(const [j,x] of s.items.entries()){
          const q=i5dQuestion(-1,x.q.id,'calc','ff',F(3,5),F(2,7));
          s.items[j]=item(q);if(s.items[j].seenBefore)throw Error('spaced fixture');
        }render()}""")
    page.locator("#answer").fill("1 /")
    act(page, "home")
    page.reload()
    act(page, "spaced")
    expect(page.locator("#answer")).to_have_value("1 /")
    answer = page.evaluate("""() => {let z=i5dData(current().q),[a,b]=z.a,[c,d]=z.b;return (a*d+(z.id==='signadd'?1:-1)*b*c)+'/'+(b*d)}""")
    page.locator("#answer").fill(answer)
    act(page, "check")
    assert page.evaluate("current().ok && record(current().q.id).consolidated")
    act(page, "next")
    page.locator("#answer").fill("9999")
    act(page, "check")
    act(page, "next")
    expect(page.get_by_role("heading", name="¡Repaso terminado!")).to_be_visible()
    assert page.evaluate("mastered(11) && Object.keys(state.errors).length>0")



def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"))
        print("Chromium", browser.version, flush=True)
        for label, device in [("iPad emulado", {**pw.devices["iPad (gen 7)"], "viewport": {"width": 820, "height": 1180}}),
                              ("Escritorio", {"viewport": {"width": 1280, "height": 800}})]:
            for name in ["preferencias y respaldo", "parser y potencias", "almacenamiento", "novedad y repaso", "v1.5", "v1.6"]:
                context = browser.new_context(**device)
                served = [CURRENT]
                context.route("**/*", lambda route: route.fulfill(body=served[0], content_type="text/html; charset=utf-8")
                              if route.request.url == URL else route.abort())
                page = context.new_page()
                page.set_default_timeout(5000)
                errors = []
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.add_init_script("let i1Seed=314159;Math.random=()=>((i1Seed=(Math.imul(i1Seed,1664525)+1013904223)>>>0)/4294967296)")
                page.goto(URL)
                if name == "preferencias y respaldo":
                    preferences(page)
                    backups(page)
                elif name == "parser y potencias":
                    parser_and_powers(page)
                elif name == "novedad y repaso":
                    novelty_and_review(page)
                elif name == "almacenamiento":
                    failed_storage(page)
                else:
                    page.evaluate("localStorage.clear()")
                    legacy(page, served, OLD if name == "v1.5" else V16)
                assert not errors, errors
                print(f"PASS {label} · {name}", flush=True)
                context.close()
        browser.close()


if __name__ == "__main__":
    main()
