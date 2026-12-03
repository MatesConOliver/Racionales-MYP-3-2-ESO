"""Aceptación F2a. Las partidas F2 se producen con el HTML original servido por el arnés de navegador."""
import argparse
import hashlib
import json
import os
import shutil

from playwright.sync_api import expect, sync_playwright
from f1a_navegador import ROOT, at, audit

OLD = at('95671d1d8ea8cdaae2619712e6553e219cb896c9', 'racionalesMYP3.html')
assert hashlib.sha256(OLD).hexdigest() == '3d74db42e9f9a0d1edf5198f3820492c5a929a125bfbbd3f5016e395d5d47580'
OUT = ROOT / 'auditoria/capturas/F2a'
click = audit.click


def capture(page, name, locator=None):
    if page.viewport_size['width'] == 820:
        (locator or page).screenshot(path=str(OUT / (name + '.png')))


def snapshot(page):
    return json.loads(page.evaluate('localStorage.getItem(KEY)'))


def settings(page):
    page.locator('#settings').click()


def open_progress(page):
    page.locator('#home').click()
    click(page, 'progress')


def historical_practice(page, served):
    served[0] = OLD
    page.reload()
    audit.mode(page, 'plain')
    for _ in range(40):
        audit.objective(page, 16, 4)
        page.locator('.i2-types summary').click()
        click(page, 'family', id='diverror')
        if page.evaluate("['invert','both'].includes(current().q.mathData[1])"):
            break
        audit.solve(page)
        click(page, 'next')
    else:
        raise AssertionError('No se generó una pregunta histórica de inversión')

    raw = {'empty': snapshot(page)}
    page.get_by_role('radio', name='Ha invertido el dividendo', exact=True).check()
    raw['ambiguous'] = snapshot(page)
    page.get_by_role('radio', name='Ha invertido las dos fracciones', exact=True).check()
    raw['selected'] = snapshot(page)
    page.get_by_role('radio', name='El procedimiento es correcto', exact=True).check()
    click(page, 'check')
    assert page.evaluate('current().checked && !current().finished && current().attempts===1')
    raw['retry'] = snapshot(page)
    audit.solve(page)
    raw['finished'] = snapshot(page)
    key = raw['empty']['active']
    settings(page)
    old_export = audit.I1.download(page, 'export')
    assert json.loads(old_export)['work'][key] == raw['finished']['work'][key]

    served[0] = audit.HTML
    page.reload()
    for stage, original in raw.items():
        settings(page)
        audit.I1.upload(page, json.dumps(original).encode(), True, 'confirm')
        page.reload()
        old_item = original['work'][key]['items'][0]
        new_item = page.evaluate('current()')
        assert page.evaluate('validState(state) && validItem(current())')
        assert new_item['q']['signature'] == old_item['q']['signature']
        for field in ('attempts','hints','recorded','seenBefore','finished','ok','assisted'):
            assert new_item.get(field) == old_item.get(field), (stage, field)
        for field in ('records','errors','reviewed','globalBest','globalDone','reflections','prefs','explored'):
            assert page.evaluate('key=>state[key]', field) == original[field], (stage,field)
        if stage == 'finished':
            assert old_item == new_item
        else:
            expect(page.locator('#app')).to_contain_text('¿Qué fracciones ha invertido')
            if stage == 'selected':
                expect(page.get_by_role('radio', name='Las dos fracciones')).to_be_checked()
            else:
                assert new_item['draft'] == '' and not new_item['checked']
                assert page.locator('input[name="answer"]:checked').count() == 0
            if stage == 'ambiguous':
                expect(page.locator('#division-reselect')).to_be_visible()
                page.locator('#home').click()
                click(page,'resume',key=key)
                capture(page, 'division')

        click(page, 'lang')
        assert page.evaluate('current()') == new_item
        if stage == 'selected':
            expect(page.get_by_role('radio', name='Both fractions')).to_be_checked()
        if stage == 'retry':
            audit.solve(page)
            assert page.evaluate('current().attempts===2 && current().ok && !current().divisionReselect && validState(state)')
    settings(page)
    audit.I1.upload(page, old_export, True, 'confirm')
    assert page.evaluate('key=>state.work[key]', key) == json.loads(old_export)['work'][key]
    print('  F2 original: cinco estados de práctica y exportación original conservados', flush=True)


def historical_rounds(page, served):
    served[0] = OLD
    page.reload()
    for mode in ('auto', 'global'):
        for attempt in range(80):
            if attempt or mode == 'global':
                settings(page)
                audit.I1.reset(page, True)
            audit.mode(page, 'plain')
            if mode == 'global':
                click(page, 'global')
            else:
                audit.objective(page, 16, 4)
                click(page, 'start', i=16, mode='auto')
                for _ in range(3):
                    audit.solve(page)
                    click(page, 'next')
                click(page, 'repeat')
            positions = page.evaluate("""state.work[state.active].items.flatMap((x,i)=>
               x.q.id==='diverror' && ['both','invert'].includes(x.q.mathData[1])?[i]:[])""")
            if positions:
                break
        else:
            raise AssertionError('No se generó la variante en '+mode)
        # Keep the actual round, its other exercises and the original index.
        old = snapshot(page)
        session_key = old['active']
        target = positions[0]
        served[0] = audit.HTML
        page.reload()
        fresh = page.evaluate('state.work[state.active]')
        original = old['work'][session_key]
        assert fresh['index'] == original['index']
        for i, (after,before) in enumerate(zip(fresh['items'], original['items'], strict=True)):
            if i in positions:
                assert after['q']['signature'] == before['q']['signature']
                assert '¿Qué fracciones' in after['q']['ask'][0]
            else:
                assert after == before
        assert page.evaluate('state.records') == old['records']
        assert page.evaluate('validState(state)')
        settings(page)
        export = audit.I1.download(page, 'export')
        audit.I1.reset(page, True)
        settings(page)
        audit.I1.upload(page, export, True, 'confirm')
        page.reload()
        assert page.evaluate('key=>state.work[key]', session_key) == fresh
        print(f'  F2 original: {mode}, pregunta {target+1}/{len(fresh["items"])}; ronda completa conservada', flush=True)
        served[0] = OLD
        # The next original run starts with an empty profile.
        if mode == 'auto':
            settings(page)
            audit.I1.reset(page, True)
            page.reload()


def complete_equivalents(page):
    audit.objective(page, 6, 1)
    click(page,'eqguided')
    for action, i in [('i4a-pred',1),('i4a-predcheck',None),('i4a-mul',2),('i4a-mulnext',None),
                      ('i4a-div',4),('i4a-divnext',None),('i4a-rule',1),('i4a-rulecheck',None)]:
        click(page,action,**({} if i is None else {'i':i}))
    page.locator('#i4a-app').fill('6')
    click(page,'i4a-appcheck')
    expect(page.locator('#i4a-step')).to_have_text('Investigación completada')


def equivalents(page, served):
    # First obtain a genuine export of a completed investigation on the old HTML.
    served[0] = OLD
    page.reload()
    audit.mode(page,'plain')
    complete_equivalents(page)
    settings(page)
    backup = audit.I1.download(page,'export')
    assert 'equivInvestigationCompleted' not in json.loads(backup)
    served[0] = audit.HTML
    page.reload()
    assert page.evaluate('state.equivInvestigationCompleted===true')
    audit.I1.upload(page,backup,True,'confirm')
    assert page.evaluate('visiblyStudied(6) && !studied(6) && !mastered(6)')
    audit.I1.reset(page,True)
    audit.mode(page,'plain')
    reward_state = """JSON.stringify([achievements.map(a=>a[5]()), rewardKeys.map(rewardEligible),
                                      record('equiv').auto,record('reduce').auto,dueSkills()])"""
    before = page.evaluate(reward_state)
    complete_equivalents(page)
    click(page,'i4a-new')
    click(page,'lang')
    page.reload()
    assert page.evaluate('state.equivInvestigation.step===0 && visiblyStudied(6) && !mastered(6)')
    settings(page)
    backup = audit.I1.download(page,'export')
    audit.I1.reset(page,True)
    settings(page)
    audit.I1.upload(page,backup,True,'confirm')
    page.reload()
    open_progress(page)
    expect(page.get_by_role('heading',name='🌱 Objectives I’ve worked on 1/21')).to_be_visible()
    expect(page.locator('#app')).to_contain_text('This includes objectives you’ve already completed.')
    click(page,'lang')
    expect(page.locator('#app')).to_contain_text('Incluye también los objetivos que ya has conseguido')
    expect(page.get_by_role('heading',name='🎯 ¡Ya sé hacerlo! 0/21')).to_be_visible()
    capture(page,'objetivos-trabajados')
    assert page.evaluate(reward_state) == before
    audit.objective(page,6,1)
    click(page,'start',i=6,mode='auto')
    for _ in range(3):
        audit.solve(page)
        click(page,'next')
    assert page.evaluate('mastered(6) && validState(state)')


def density(page, _):
    audit.mode(page,'plain')
    audit.objective(page,9,2)
    click(page,'explore',i=9)
    click(page,'i5b-lpred',i=1)
    click(page,'i5b-lnext')
    page.locator('#i5b-draft1').fill('0,45')
    click(page,'i5b-lcheck')
    click(page,'i5b-lsub',i=1)
    click(page,'i5b-lnext')
    page.locator('#i5b-draft2').fill('0,42')
    click(page,'i5b-lcheck')
    click(page,'i5b-lrule',i=0)
    box, number = page.locator('#i5b-self'), page.locator('#i5b-transfer')
    page.locator('#i5b-reflection').fill('Puedo volver a dividir.')
    number.fill('-0,25')
    check = audit.control(page,'i5b-lcheck')
    expect(check).to_be_disabled()
    note=page.locator('#i5b-self-note')
    expect(note).to_have_text('Marca la casilla para poder comprobar tu respuesta.')
    assert number.bounding_box()['y'] < box.bounding_box()['y'] < check.bounding_box()['y']
    check.scroll_into_view_if_needed()
    capture(page,'densidad')
    box.check()
    expect(note).to_be_hidden()
    click(page,'lang')
    page.reload()
    audit.objective(page,9,2)
    click(page,'explore',i=9)
    expect(box).to_be_checked()
    expect(number).to_have_value('-0,25')
    expect(page.locator('#i5b-reflection')).to_have_value('Puedo volver a dividir.')
    box.uncheck()
    expect(note).to_have_text('Tick the box to check your answer.')
    expect(check).to_be_disabled()
    page.locator('#i5b-reflection').fill('')
    box.check()
    check.click()
    expect(page.locator('#i5b-step')).to_have_text('Investigation complete')


def presentation(page, _):
    audit.mode(page,'plain')
    for lang in ('es','en'):
        for i in range(6):
            page.locator('#home').click()
            click(page,'space',i=i)
            title=page.get_by_role('heading',level=2).inner_text()
            icon, name=title.split(' ',1)
            label=f"{icon} {'Espacio' if lang=='es' else 'Area'} {i+1} · {name}"
            region=page.get_by_role('region',name=label,exact=True)
            assert label in region.aria_snapshot()
            assert region.locator(".tag").inner_text().casefold() == label.split(" · ")[0].split(" ",1)[1].casefold()
            cards=page.locator('.objective')
            for card in cards.all():
                assert len(card.get_by_role('button').all())==1
                assert not any(t in card.inner_text() for t in ['Tipos pendientes','Types still needed','a la primera','first try'])
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
            if i==1 and lang=='es':
                capture(page,'objetivos',page.locator('.panel').last)
        open_progress(page)
        page.get_by_text('🎫 Pokemáticos', exact=True).click()
        click(page,'pkm')
        message=('Tu profesor aún no ha activado esta conexión. Tus logros se guardan igualmente.'
                 if lang=='es' else 'Your teacher hasn’t activated this connection yet. Your achievements are still saved.')
        expect(page.get_by_text(message,exact=True)).to_be_visible()
        assert 'Activity ID' not in page.locator('#app').inner_text()
        page.locator('details summary').click()
        expect(page.locator('details')).to_contain_text('Activity ID')
        click(page,'lang')


def variants(page, _):
    # Deterministic fixtures select the exact variants; all hints and checks use the UI.
    audit.mode(page,'plain')
    for skill in ('signadd','signsub'):
        for n in (-5,0,5):
            page.evaluate("""([id,n])=>{start(11,'practice',id);state.work[state.active].items=[
              item(i5dQuestion(-1,id,'direction','ff',F(2),F(n)))];render()}""",[skill,n])
            click(page,'hint')
            hints=page.locator('.i2b-hints')
            expect(hints).to_contain_text('sumando' if skill=='signadd' else 'opuesto')
            expect(hints.locator('svg')).to_have_count(0)
            click(page,'hint')
            expect(hints.locator('svg')).to_have_count(1)
            expect(hints).to_contain_text('Otro ejemplo')
            click(page,'lang')
            expect(hints).to_contain_text('Another example')
            click(page,'lang')
            audit.solve(page)
            assert page.evaluate('current().hints===2 && !record(current().q.id).auto.length')
    for family,goal,area,es,en in [('zero',18,5,'Casos especiales de las potencias','Special cases of powers'),
        ('powererror',19,5,'Elijo y compruebo propiedades','Choosing and checking power rules')]:
        audit.objective(page,goal,area)
        page.locator('.i2-types summary').click()
        click(page,'family',id=family)
        expect(page.get_by_role('heading',level=2)).to_have_text(es)
        click(page,'lang')
        expect(page.get_by_role('heading',level=2)).to_have_text(en)
        click(page,'lang')
    page.locator('#home').click()
    click(page,'worlds')
    audit.mode(page,'favorites',9)
    page.evaluate("""()=>{start(5,'practice','uptriangle');state.work[state.active].items=[
      item(i4cQuestion(9,'uptriangle',3,8,18,'tri6','continuous'))];render()}""")
    expect(page.locator('#app')).to_contain_text('En el diseño de un sensor,')
    click(page,'lang')
    expect(page.locator('#app')).to_contain_text('In a sensor design,')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--motor',choices=['chromium','webkit'],default='chromium')
    parser.add_argument('--caso',action='append')
    parser.add_argument('--vista',choices=['ipad','pc','movil'],action='append')
    args=parser.parse_args()
    if args.motor != 'chromium':
        OUT = OUT / args.motor
    OUT.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=(pw.webkit.launch() if args.motor=='webkit' else
                 pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium')))
        for device,options in [('ipad',pw.devices['iPad (gen 7)'] | {'viewport':{'width':820,'height':1180}}),
                               ('pc',{'viewport':{'width':1280,'height':800}}),
                               ('movil',{'viewport':{'width':390,'height':844},'is_mobile':True,'has_touch':True})]:
            if args.vista and device not in args.vista:
                continue
            cases=[density,presentation,variants]
            if device=='ipad':
                cases=[historical_practice,historical_rounds,equivalents,*cases]
            for case in cases:
                if args.caso and case.__name__ not in args.caso:
                    continue
                audit.run(browser,options,case)
                print('PASS',device,case.__name__,flush=True)
        browser.close()
