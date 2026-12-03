"""Aceptación F1a en Chromium. Ejecutar desde cualquier directorio de este clon."""
import hashlib
import math
import os
from pathlib import Path
import shutil
import subprocess
from types import ModuleType

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
BASE = '6d7f459958c2aee7f9f968bd27e1e44efa5ad07c'
F1 = 'e4ef42eeb651a1d77445ff1730d9b06396de7d95'
SCRIPT = 'auditoria/final/f1_navegador.py'


def at(commit, path):
    return subprocess.check_output(['git', 'show', commit + ':' + path], cwd=ROOT)


# Load the immutable F1 UI helpers and assertions, with this checkout as the app.
audit = ModuleType('f1')
audit.__file__ = str(ROOT / SCRIPT)
# Keep the original persistence checks and visit the investigation from its objective.
source = at(F1, SCRIPT).decode()
old = """    assert control(page, 'resume', key='explore:20').is_visible()
    click(page, 'resume', key='explore:20')"""
new = """    assert control(page, 'resume', key='auto:20').is_visible()
    objective(page, 20, 5)
    click(page, 'explore', i=20)"""
assert source.count(old) == 1
exec(compile(source.replace(old, new), audit.__file__, 'exec'), audit.__dict__)
old_html = at(BASE, 'racionalesMYP3.html')


def routes(page, served):
    # Bring a genuine unmodified F1 save forward, including its open challenge.
    served[0] = old_html
    page.reload()
    audit.routes_bank(page)
    before = page.evaluate('JSON.stringify(state.records)')
    served[0] = audit.HTML
    page.reload()
    assert page.evaluate('JSON.stringify(state.records)') == before
    while page.evaluate('state.work[state.active]?.index<state.work[state.active]?.items.length'):
        audit.solve(page)
        audit.click(page, 'next')
    # One failed fresh grid, then an independent success on a different one.
    seen = set()
    for attempt in range(5):
        if page.evaluate('mastered(3)'):
            break
        audit.click(page, 'repeat')
        for _ in range(page.evaluate('state.work[state.active].items.length')):
            if page.evaluate("current().q.id==='routes' && !current().seenBefore"):
                a, b = page.evaluate('current().q.mathData')
                dims = tuple(sorted((a, b)))
                assert dims not in seen
                seen.add(dims)
                correct = len(seen) > 1
                n = math.comb(a + b, a)
                page.locator('#answer').fill(str(n if correct else n+1))
                audit.click(page, 'check')
                assert page.evaluate('current().ok') == correct
            else:
                audit.solve(page)
            audit.click(page, 'next')
    assert len(seen) >= 2 and page.evaluate("mastered(3) && record('routes').auto.length>0 && validState(state)")


def powers(page, reverse):
    audit.mode(page, 'plain')
    order = [(18, "i7aQuestion(-1,'power','calc',F(2,3),4)"),
             (20, "i7cQuestion(-1,'pattern','term',F(2,3),4)")]
    if reverse:
        order.reverse()
    for index, (objective, question) in enumerate(order):
        audit.objective(page, objective, 5)
        audit.click(page, 'start', i=objective, mode='auto')
        page.evaluate("state.work[state.active].items=[item(" + question + ")]; render()")
        if index:
            expect(page.get_by_text('Pregunta de repaso.', exact=False)).to_be_visible()
        page.locator('#answer').fill('16/81')
        audit.click(page, 'check')
        assert page.evaluate('current().ok && validState(state)')
        assert page.evaluate('record(current().q.id).auto.length') == 1-index
        audit.click(page, 'next')


def route_notes(page, _):
    audit.mode(page, 'plain')
    audit.objective(page, 3, 0)
    audit.click(page, 'start', i=3, mode='practice')
    # An imported guided grid can have the largest new width.
    page.evaluate("""() => {
        const s=state.work[state.active];
        s.items=[item(countingQuestion('routes',-1,[8,3]))];
        render();
    }""")
    page.locator('details').filter(has=page.locator('.i3d-notes')).locator('summary').click()
    crossing = page.locator('[data-route-note]').first
    crossing.fill('2')
    assert crossing.bounding_box()['height'] >= 44
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
    before = page.evaluate('JSON.stringify([current().routeNotes,goalDetails(3).missing])')
    audit.click(page, 'lang')
    assert page.evaluate('JSON.stringify([current().routeNotes,goalDetails(3).missing])') == before
    page.locator('#home').click()
    audit.click(page, 'worlds')
    audit.mode(page, 'favorites', 4)
    audit.objective(page, 3, 0)
    audit.click(page, 'start', i=3, mode='practice')
    assert page.evaluate('JSON.stringify([current().routeNotes,goalDetails(3).missing])') == before
    assert page.evaluate('validState(state)')


def main():
    audit.reward_bytes()
    cases = dict(caminos=routes, anotaciones=route_notes, ida=lambda p, _: powers(p, False),
                 vuelta=lambda p, _: powers(p, True),
                 continuidad=lambda p, _: audit.pending_and_backups(p),
                 global_18=lambda p, _: audit.global_challenge(p),
                 errores=lambda p, _: audit.novelty(p),
                 espaciado=lambda p, _: audit.spaced_review(p),
                 historica_15=lambda p, s: audit.I1.legacy(p, s, audit.I1.OLD),
                 historica_16=lambda p, s: audit.I1.legacy(p, s, audit.I1.V16))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium'))
        print(browser.version, hashlib.sha256(audit.HTML).hexdigest(), flush=True)
        for label, options in [
            ('iPad', {**pw.devices['iPad (gen 7)'], 'viewport': {'width': 820, 'height': 1180}}),
            ('PC', {'viewport': {'width': 1280, 'height': 800}}),
            ('móvil', {'viewport': {'width': 390, 'height': 844}, 'is_mobile': True, 'has_touch': True}),
        ]:
            for name, run in cases.items():
                audit.run(browser, options, run)
                print('PASS', label, name, flush=True)
        browser.close()


if __name__ == '__main__':
    main()
