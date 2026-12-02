"""Recorridos F1. Ejecutar con Python, Playwright y Chromium desde cualquier directorio."""
import argparse
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
import math
import os
import re
from pathlib import Path
import shutil
import traceback

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[2]
i1_spec = spec_from_file_location("i1_navegador", ROOT / "auditoria/scripts/i1_navegador.py")
I1 = module_from_spec(i1_spec)
i1_spec.loader.exec_module(I1)
HTML = I1.CURRENT
URL = I1.URL


def control(page, action, **attrs):
    selector = f'[data-act="{action}"]' + ''.join(f'[data-{k}="{v}"]' for k, v in attrs.items())
    return page.locator(selector + ':visible').first


def click(page, action, **attrs):
    control(page, action, **attrs).click()


def mode(page, name, *worlds):
    click(page, name)
    for world in worlds:
        click(page, 'toggleworld', i=world)
    click(page, 'finishworld')


def objective(page, i, area):
    page.locator('#home').click()
    click(page, 'space', i=area)
    click(page, 'objective', i=i)


def answer_spec(page):
    return page.evaluate("""() => {
        const q=current().q;
        const text=(v)=>q.decimal ? String(val(v)) : fs(v);
        if(q.type==='choice'){
            return ['choice',q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct)),q.id];
        }
        if(q.type==='orderbuild') return ['order',i5bData(q).indices,q.id];
        if(i5aData(q)?.m==='place') return ['mark',i5aData(q).p,q.id];
        if(q.type==='list') return ['fill',q.list.join(', '),q.id];
        const z=i4cData(q);
        if(z?.transform&&!z.area&&q.answer[1]>1) return ['subdivision',q.answer,q.id];
        if(z?.area&&z.condition!=='area'){
            const n=q.answer[0], row=Array.from({length:48},(_,k)=>k), model=z.cells||[];
            const cells=z.condition==='continuous'?row.slice(0,n):z.condition==='inside'?model.slice(0,n):
                [...model,...row.filter(k=>!model.includes(k)).slice(0,n-model.length)];
            return ['cells',cells,q.id];
        }
        if(q.type==='between') return ['fill',fs(div(add(q.lo,q.hi),F(2))),q.id];
        return ['fill',text(q.answer),q.id];
    }""")


def select_answer(page, correct=True):
    kind, value, family = answer_spec(page)
    if kind == 'choice':
        count = page.locator('input[name="answer"]').count()
        page.locator(f'input[name="answer"][value="{value if correct else (value + 1) % count}"]').check()
    elif kind == 'order':
        order = value if correct else [*value[1:], value[0]]
        for i in order:
            click(page, 'i5b-add', i=i)
    elif kind == 'mark':
        click(page, 'i5a-mark', i=value if correct else (0 if value else 1))
    elif kind == 'subdivision':
        parts, denominator = value
        click(page, 'i4c-sub', i=denominator)
        page.locator('#answer').fill(str(parts if correct else parts - 1))
    elif kind == 'cells':
        for i in value if correct else value[:-1]:
            click(page, 'i4c-cell', i=i)
    else:
        wrong = page.evaluate("current().q.type==='build' ? (current().q.answer[0]===1?'2':'1') : '99991'")
        page.locator('#answer').fill(value if correct else wrong)
    return family


def solve(page, correct=True):
    family = select_answer(page, correct)
    click(page, 'check')
    assert page.evaluate('current().finished'), (family, page.locator('#app').inner_text()[:1000])
    assert page.evaluate('current().ok') is correct, family


def pending_and_backups(page):
    click(page, 'favorites')
    click(page, 'toggleworld', i=0)
    button_bottom = control(page, 'finishworld').evaluate('e=>Math.round(e.getBoundingClientRect().bottom+scrollY)')
    print(f"  Continuar con temas abiertos: y={button_bottom}, viewport={page.evaluate('innerHeight')}", flush=True)
    click(page, 'finishworld')
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='practice')
    click(page, 'hint')
    select_answer(page)
    before = page.evaluate('JSON.stringify(current())')
    click(page, 'lang')
    assert page.evaluate('document.documentElement.lang') == 'en'
    assert page.evaluate('JSON.stringify(current())') == before
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='auto')
    select_answer(page)
    objective(page, 20, 5)
    click(page, 'explore', i=20)
    select_answer(page)
    objective(page, 20, 5)
    page.locator('.i2-types summary').click()
    click(page, 'learn', id='root')
    page.locator('#answer').fill('99991')
    click(page, 'check')
    click(page, 'hint')
    page.locator('#answer').fill('1/')
    page.locator('#home').click()
    click(page, 'worlds')
    click(page, 'toggleworld', i=1)
    click(page, 'mix')
    click(page, 'favorites')
    click(page, 'finishworld')
    assert page.evaluate('state.prefs') == [0, 1]
    click(page, 'worlds')
    mode(page, 'mix')
    assert page.evaluate('[state.plain,state.prefs,preferredWorlds().length]') == [False, [], 12]
    click(page, 'worlds')
    mode(page, 'plain')
    assert page.evaluate('[state.plain,state.prefs]') == [True, []]
    assert control(page, 'resume', key='explore:20').is_visible()
    click(page, 'resume', key='explore:20')
    assert page.evaluate("state.work['explore:20'].items[0].draft!==''")
    active = page.evaluate("""()=>Object.fromEntries(['practice:20','auto:20','explore:20'].map(k=>[k,
        [state.work[k].items[0].q.signature,state.work[k].items[0].draft,state.work[k].items[0].hints]]))""")
    page.locator('#settings').click()
    page.locator('#artVisible').uncheck()
    page.locator('#artRemote').uncheck()
    raw = I1.download(page, 'export')
    snapshot = json.loads(raw)
    assert snapshot['visualPrefs'] == {'visible': False, 'remote': False}
    for faulty in [b'{', json.dumps({**snapshot, 'explored': None}).encode()]:
        I1.upload(page, faulty, True, 'alert')
    I1.upload(page, raw, False, 'confirm')
    assert json.loads(I1.download(page, 'export')) == snapshot
    I1.reset(page, True)
    page.locator('#settings').click()
    I1.upload(page, raw, True, 'confirm')
    page.reload()
    assert json.loads(I1.download(page, 'export')) == snapshot
    assert page.evaluate('validState(state)')
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='practice')
    assert page.evaluate('JSON.stringify(current())') == before
    expect(page.locator('html')).to_have_attribute('lang', 'en')
    assert page.evaluate("state.work['practice:20'].items.slice(1).every(x=>x.q.world===-1)")
    assert page.evaluate("""()=>Object.fromEntries(['practice:20','auto:20','explore:20'].map(k=>[k,
        [state.work[k].items[0].q.signature,state.work[k].items[0].draft,state.work[k].items[0].hints]]))""") == active
    url = page.url.split('#')[0]
    context = page.context
    second = context.new_page()
    page.close()
    second.goto(url)
    assert second.evaluate("state.lessons.root.item.draft==='1/' && state.lessons.root.item.hints===1")
    assert second.evaluate('validState(state)')
    print('  tres sesiones iniciadas, microlección, preferencias visuales y recarga', flush=True)


def storage_conflict(page):
    mode(page, 'plain')
    second = page.context.new_page()
    second.goto(URL)
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='auto')
    select_answer(page)
    raw = page.evaluate('localStorage.getItem(KEY)')
    second.locator('#settings').click()
    expect(second.locator('#notice')).to_contain_text('otra pestaña')
    assert second.evaluate('localStorage.getItem(KEY)') == raw
    assert json.loads(I1.download(second, 'export'))['screen'] == 'settings'
    second.reload()
    assert second.evaluate("state.active==='auto:20' && current().draft!==''")
    second.close()
    second = page.context.new_page()
    second.goto(URL)
    page.locator('#settings').click()
    raw = page.evaluate('localStorage.getItem(KEY)')
    page.evaluate("""() => {
        Storage.prototype.setItem=function(){throw new DOMException('fixture','QuotaExceededError')}
    }""")
    page.locator('#home').click()
    expect(page.locator('#notice')).to_contain_text('No se ha podido guardar')
    assert page.evaluate('localStorage.getItem(KEY)') == raw
    assert json.loads(I1.download(page, 'export'))['screen'] == 'home'
    page.reload()
    assert page.evaluate("state.screen==='settings'")
    second.close()


def novelty(page):
    mode(page, 'plain')
    objective(page, 20, 5)
    page.locator('.i2-types summary').click()
    click(page, 'family', id='root')
    # Dos formatos del mismo radicando en sesiones simultáneas. Las respuestas se introducen por la UI.
    page.evaluate("""() => {
        const p=state.work[state.active];
        p.items[0]=item(i7cQuestion(-1,'root','calc',F(3,5),2,'d'));
        state.work['auto:20']={mode:'auto',objective:20,
            items:[item(i7cQuestion(-1,'root','calc',F(3,5)))],index:0,created:Date.now()};
        render();
    }""")
    page.locator('#answer').fill('0,6')
    click(page, 'check')
    assert page.evaluate("current().ok && !record('root').auto.length")
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='auto')
    expect(page.get_by_text('Pregunta de repaso.', exact=False)).to_be_visible()
    page.locator('#answer').fill('3/5')
    click(page, 'check')
    assert page.evaluate("current().ok && current().seenBefore && !record('root').auto.length")
    click(page, 'next')
    click(page, 'repeat')
    solve(page, False)
    assert page.evaluate("!!state.errors[current().q.id] && i7cGoal().total === 0")
    family = page.evaluate('current().q.id')
    page.locator('#home').click()
    click(page, 'reviews')
    click(page, 'review', id=family)
    click(page, 'hint')
    solve(page)
    assert page.evaluate("current().hints===1 && i7cGoal().total===0")
    click(page, 'next')
    click(page, 'repeat')
    solve(page)
    assert page.evaluate("!state.errors[current().q.id] && state.reviewed.includes(current().q.id) && i7cGoal().total===1")


def i7c_navigation(page):
    mode(page, 'plain')
    objective(page, 20, 5)
    for count in (3, 2):
        click(page, 'start', i=20, mode='auto') if count == 3 else click(page, 'repeat')
        assert page.evaluate("state.work['auto:20'].items.length") == count
        for _ in range(count):
            assert not control(page, 'hint').count()
            solve(page)
            click(page, 'next')
    assert page.evaluate('mastered(20) && i7cGoal().total===5')
    click(page, 'space', i=5)
    assert page.evaluate("state.screen==='space' && state.active===5")
    expect(page.get_by_text('5/5 destrezas', exact=False)).to_be_visible()


def global_challenge(page):
    mode(page, 'plain')
    # Preparar las evidencias previas de 21 objetivos con rondas de la app y sin simular su resultado global.
    page.evaluate("""() => {
        for(const i of spaces.flatMap(s=>s[5])){
            for(let round=0;round<12&&!mastered(i);round++){
                start(i,'auto');
                const s=state.work[state.active];
                for(const x of s.items){
                    const q=x.q,z=i4cData(q);
                    x.draft=q.type==='choice'?String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct))):
                        q.type==='orderbuild'?i5bData(q).indices.join(','):
                        q.type==='list'?q.list.join(','):
                        i5aData(q)?.m==='place'?String(i5aData(q).p):q.decimal?String(val(q.answer)):fs(q.answer);
                    if(z&&!z.area&&q.answer[1]>1){
                        x.subdivision=q.answer[1];x.draft=String(q.answer[0]);
                    }
                    if(z?.area&&z.condition!=='area'){
                        const model=z.cells||[],want=q.answer[0];
                        if(z.condition==='inside')x.cells=model.slice(0,want);
                        if(z.condition==='continuous')x.cells=Array.from({length:want},(_,k)=>k);
                        if(z.condition==='include')
                            x.cells=[...model,...Array.from({length:48},(_,k)=>k).filter(k=>!model.includes(k)).slice(0,want-model.length)];
                    }
                    if(!assess(q,x).ok)throw Error('fixture: '+q.id+' '+q.ask[0]+' '+x.draft);
                    Object.assign(x,{finished:true,ok:true,attempts:1});evidence(x,'auto');
                }
                s.index=s.items.length;
            }
            if(!mastered(i))throw Error('fixture sin dominar: '+i);
        }
        go('home');
        if(!validState(state)||doneCount()!==21)throw Error('fixture inválido');
    }""")
    for area, i in enumerate((3, 7, 10, 14, 17, 20)):
        page.evaluate("""i=>{const key='auto:'+i,s=state.work[key];s.index=s.items.length-1;go('exercise',key)}""", i)
        click(page, 'next')
        if i in (14, 17):
            assert control(page, 'objective', i=i+1).is_visible()
        if i != 20:
            click(page, 'objective', i=i)
        click(page, 'space', i=area)
        assert page.evaluate('[state.screen,state.active]') == ['space', area]
    page.evaluate("""() => {
        const s=state.work['auto:18'];s.index=s.items.length-1;go('exercise','auto:18')
    }""")
    click(page, 'next')
    click(page, 'objective', i=19)
    assert page.evaluate("state.screen==='objective' && state.active===19")
    page.locator('#home').click()
    expect(page.locator('.i2-next')).to_contain_text('Desafío global')
    page.locator('.i2-next [data-act="global"]').click()
    # La sesión generada por el flujo real incluye los seis espacios y tres objetivos I7.
    counts = page.evaluate("""() => {
        const s=state.work.global;
        return spaces.map((_,g)=>s.items.filter(x=>spOf(owner(x.q.id))===g).length)
    }""")
    assert counts == [3] * 6
    assert page.evaluate("state.work.global.items.slice(-3).map(x=>owner(x.q.id)).sort().join(',')==='18,19,20'")
    assert page.evaluate("state.work.global.items.slice(-3).some(x=>i7cCredit(i7cData(x.q)))")
    # Marcar la primera como vista mediante una práctica real de la misma pregunta, con fixture.
    page.evaluate("""() => {
        const q=state.work.global.items[0].q, i=owner(q.id);
        const key='practice:family:'+q.id;
        state.work[key]={mode:'practice',objective:i,items:[item(q)],index:0,created:Date.now()};
        go('exercise',key);
    }""")
    solve(page)
    page.locator('#home').click()
    click(page, 'global')
    expect(page.get_by_text('Pregunta de repaso.', exact=False)).to_be_visible()
    previous = page.evaluate('record(current().q.id).auto.length')
    for index in range(18):
        assert not control(page, 'hint').count()
        try:
            if index == 2:
                click(page, 'assist')
                assert page.evaluate('current().assisted')
            solve(page, index not in (5, 8))
        except Exception as error:
            raise AssertionError((index, answer_spec(page), page.evaluate('current().q.ask'))) from error
        if index == 0:
            assert page.evaluate('current().seenBefore && record(current().q.id).auto.length') == previous
        click(page, 'next')
    expect(page.get_by_role('heading', name='¡Desafío global superado!')).to_be_visible()
    assert page.evaluate('state.globalBest.counts') == [2, 2, 2, 3, 3, 3]
    assert page.evaluate('state.globalDone && validState(state) && rewardEligible("global")')
    page.reload()
    expect(page.get_by_role('heading', name='¡Desafío global superado!')).to_be_visible()


def accessibility(page):
    page.keyboard.press('Tab')
    expect(page.locator('#i2c-skip')).to_be_focused()
    page.keyboard.press('Enter')
    expect(page.locator('#app h2').first).to_be_focused()
    mode(page, 'plain')
    objective(page, 8, 2)
    page.locator('.i2-types summary').click()
    click(page, 'family', id='place')
    mark = page.get_by_role('radio', name='Marca A')
    mark.focus()
    mark.press('Space')
    expect(mark).to_be_focused()
    expect(mark).to_be_checked()
    assert page.evaluate('current().draft!==""')
    expect(page.locator('#visual svg').first).to_have_attribute('aria-label', re.compile('P está en la marca A'))
    if page.evaluate('navigator.maxTouchPoints > 0'):
        page.locator('#visual [data-act="i5a-mark"][data-i="1"]').tap()
        expect(page.get_by_role('radio', name='Marca B')).to_be_checked()
    objective(page, 8, 2)
    page.locator('.i2-types summary').click()
    click(page, 'family', id='line')
    page.evaluate("""() => {
        state.work[state.active].items[0]=item(i5aGenerate(-1,'line',[], row=>row[0]==='read'));
        render();
    }""")
    expect(page.locator('#visual svg').first).to_have_attribute('aria-label', re.compile('P está en la marca [0-9]+'))
    objective(page, 20, 5)
    page.locator('.i2-types summary').click()
    click(page, 'learn', id='root')
    expect(page.locator('math msqrt').first).to_be_visible()
    assert page.evaluate("document.querySelector('math').namespaceURI") == 'http://www.w3.org/1998/Math/MathML'
    page.locator('#answer').fill('1/')
    page.locator('#answer').press('Enter')
    expect(page.locator('#i2c-feedback')).to_be_focused()
    assert page.evaluate('current().attempts===0')
    widths = page.evaluate("({window:innerWidth, document:document.documentElement.scrollWidth})")
    assert widths['document'] <= widths['window'] + 1
    ratios = page.evaluate(r"""() => {
        const lum = rgb => rgb.match(/\d+/g).slice(0,3).map(Number).map((u,i)=>{
            const s=u/255;return (s<=0.04045?s/12.92:((s+0.055)/1.055)**2.4)*[.2126,.7152,.0722][i];
        }).reduce((a,b)=>a+b);
        return ['#app .question','#settings','#app [data-act="check"]'].map(selector=>{
            const e=document.querySelector(selector),fg=lum(getComputedStyle(e).color);
            let bg='rgba(0, 0, 0, 0)';
            for(let at=e;at&&bg==='rgba(0, 0, 0, 0)';at=at.parentElement)bg=getComputedStyle(at).backgroundColor;
            const b=lum(bg);
            return (Math.max(fg,b)+.05)/(Math.min(fg,b)+.05);
        });
    }""")
    assert min(ratios)>=4.5, ratios
    print('  contrastes CSS de la muestra: '+', '.join(f'{r:.2f}:1' for r in ratios), flush=True)


def offline_and_tree(page, served):
    mode(page, 'favorites', 4)
    objective(page, 0, 0)
    click(page, 'learnfirst')
    expect(page.locator('.tree-scroll').first).to_be_visible()
    expect(page.locator('.tree-scroll').first).to_have_attribute('tabindex','0')
    metrics = page.locator('.tree-scroll').first.evaluate("""e=>[
        e.scrollHeight,e.clientHeight,e.scrollWidth,e.clientWidth,innerWidth,document.documentElement.scrollWidth
    ]""")
    assert metrics[0]<=metrics[1]+2 and metrics[5]<=metrics[4]+1, metrics
    assert page.get_by_text('Si no ves todo el árbol', exact=False).first.is_visible()
    expect(page.locator('#answer')).to_have_attribute('placeholder','')
    target = page.locator('.tree-scroll').first
    if metrics[2] > metrics[3]+2:
        target.focus()
        target.press('ArrowRight')
        page.wait_for_function("document.querySelector('.tree-scroll').scrollLeft>0")
    # La microlección de conteo usa su propio diseño. Para probar imágenes, buscar
    # una pregunta que la app genere con recursos externos en otro objetivo.
    failed = []
    page.on('requestfailed', lambda request: failed.append(request.url) if request.url.startswith('https:') else None)
    sample = page.evaluate("""() => {
        for(const id of ['part','compare','dist','add','unit','divcontext','power','root','effect','fractionof']){
            for(let i=0;i<35;i++){
                const q=make(id,4);
                if(!artKeys(q).length)continue;
                const j=owner(id),key='practice:family:'+id;
                state.work[key]={mode:'practice',objective:j,items:[item(q)],index:0,created:Date.now()};
                go('exercise',key);
                return {area:spOf(j),objective:j,id,key};
            }
        }
        throw Error('sin pregunta temática de muestra');
    }""")
    page.locator('.context-art-item').first.scroll_into_view_if_needed()
    expect(page.locator('.context-art-item').first).to_be_visible()
    expect(page.locator('.context-art-item img')).to_have_count(0)
    assert failed, sample
    assert page.locator('.art-fallback:visible').count() > 0
    page.locator('#settings').click()
    with page.expect_download() as waiting:
        page.locator('summary').filter(has_text='Preparar copia sin conexión').click()
        page.locator('#artExport').click()
    exported = Path(waiting.value.path()).read_bytes()
    assert b'id="remote-default" type="application/json">false' in exported
    assert b'function generateRewardCode' in exported
    requests = []
    page.on('request', lambda request: requests.append(request.url) if request.url.startswith('https:') else None)
    served[0] = exported
    page.reload()
    page.evaluate("key=>go('exercise',key)", sample['key'])
    assert page.evaluate('DEFAULT_REMOTE===false && !artRemote')
    assert page.locator('.art-image').count() == 0
    assert not requests, requests
    expect(page.locator('#i2c-question')).to_be_visible()
    assert control(page, 'check').is_visible()


def spaced_review(page):
    mode(page, 'plain')
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='auto')
    for count in (3, 2):
        for _ in range(count):
            solve(page)
            click(page, 'next')
        if count == 3:
            click(page, 'repeat')
    page.locator('#home').click()
    click(page, 'reviews')
    assert not control(page, 'spaced').count()
    page.evaluate("""() => {
        for(const id of i7cIds){const r=record(id);r.first-=86400001;r.last-=86400001}
        render();
    }""")
    click(page, 'spaced')
    select_answer(page)
    snap = page.evaluate('JSON.stringify(current())')
    page.locator('#home').click()
    page.reload()
    click(page, 'spaced')
    assert page.evaluate('JSON.stringify(current())') == snap
    for _ in range(3):
        solve(page)
        click(page, 'next')
    expect(page.get_by_role('heading', name='¡Repaso terminado!')).to_be_visible()
    assert page.evaluate('mastered(20) && state.reviewed.filter(id=>i7cIds.includes(id)).length===3')


def cross_objective_novelty(page):
    mode(page, 'plain')
    objective(page, 18, 5)
    click(page, 'start', i=18, mode='auto')
    # Elegir la misma potencia en dos rondas que ya existen. El cálculo y la evidencia pasan por la UI.
    page.evaluate("""() => {
        const s=state.work[state.active];
        s.items=[item(i7aQuestion(-1,'power','calc',F(2,3),4))];
        render();
    }""")
    expect(page.locator('#i2c-question')).to_contain_text('Calcula')
    page.locator('#answer').fill('16/81')
    click(page, 'check')
    assert page.evaluate("current().ok && i7aGoal().total===1")
    click(page, 'next')
    objective(page, 20, 5)
    click(page, 'start', i=20, mode='auto')
    page.evaluate("""() => {
        state.work[state.active].items=[item(i7cQuestion(-1,'pattern','term',F(2,3),4))];
        render();
    }""")
    expect(page.locator('#i2c-question')).to_contain_text('Calcula el término 4')
    assert not page.evaluate('current().seenBefore')
    page.locator('#answer').fill('16/81')
    click(page, 'check')
    assert page.evaluate("current().ok && !current().seenBefore && i7cGoal().total===1")
    print('  F1-02 reproducido: (2/3)^4 concede evidencia en I7a e I7c', flush=True)


def routes_bank(page):
    mode(page, 'plain')
    objective(page, 3, 0)
    page.locator('.i2-types summary').click()
    click(page, 'family', id='routes')
    seen = set()
    for _ in range(9):
        dims = tuple(sorted(page.evaluate('current().q.mathData')))
        assert dims not in seen, seen
        seen.add(dims)
        a, b = dims
        ways = math.comb(a + b, a)
        page.locator('#answer').fill(str(ways))
        click(page, 'check')
        assert page.evaluate("current().ok && !record('routes').auto.length")
        click(page, 'next')
        if len(seen) < 9:
            click(page, 'repeat')
    objective(page, 3, 0)
    click(page, 'start', i=3, mode='auto')
    assert page.evaluate("current().q.id==='routes'")
    expect(page.get_by_text('Pregunta de repaso.', exact=False)).to_be_visible()
    solve(page)
    assert page.evaluate("!record('routes').auto.length && !mastered(3)")
    for _ in range(2):
        click(page, 'next')
        solve(page)
    click(page, 'next')
    click(page, 'repeat')
    assert page.evaluate("current().q.id==='routes' && current().seenBefore && !mastered(3)")
    print(f'  F1-01 reproducido: {sorted(seen)} agotadas al practicar', flush=True)


def visible_progress(page):
    mode(page, 'plain')
    objective(page, 12, 3)
    click(page, 'start', i=12, mode='auto')
    # Evidencias válidas de tres familias, con una destreza por familia.
    page.evaluate("""() => {
        state.work[state.active].items=[
            item(i5eQuestion(-1,'add','+','calc',F(1,2),F(2,3))),
            item(i5eQuestion(-1,'sub','−','calc',F(5,6),F(1,3))),
            item(i5eGenerate(-1,'decadd',[],z=>z.m==='calc'&&z.skill==='decimalAdd')),
        ];render();
    }""")
    for _ in range(3):
        solve(page)
        click(page, 'next')
    d = page.evaluate('i5eGoal()')
    assert 0 < d['total'] < 6
    click(page, 'objective', i=12)
    expect(page.locator('.i2-goal')).to_contain_text(f"{d['total']}/6")
    click(page, 'space', i=3)
    row = page.locator('.objective').filter(has_text='Sumo y resto fracciones y decimales')
    expect(row).to_contain_text('Estoy aprendiendo · 3/3 tipos de ejercicios')
    print(f"  F1-03 reproducido: tarjeta 3/3 tipos; objetivo {d['total']}/6 destrezas", flush=True)


def pending_lab(page):
    mode(page, 'plain')
    objective(page, 5, 1)
    click(page, 'explore', i=5)
    click(page, 'i4c-lpred', i=0)
    click(page, 'i4c-lcheck')
    expect(page.locator('#i4c-lstep')).to_have_text('Encuentra una parte')
    page.locator('#i4c-lanswer').fill('2')
    page.locator('#home').click()
    page.reload()
    assert page.evaluate("state.upLab.step===1 && state.upLab.draft==='2'")
    expect(page.locator('.i2-next')).to_contain_text('Organizo las posibilidades')
    assert not page.locator('.i2-next [data-act="explore"]').count()
    objective(page, 5, 1)
    expect(control(page, 'explore', i=5)).to_contain_text('Continuar investigación')
    click(page, 'explore', i=5)
    expect(page.locator('#i4c-lanswer')).to_have_value('2')
    print('  F1-04 reproducido: Inicio recomienda otro objetivo; el borrador se retoma por el mapa', flush=True)


def fractions_resource(page):
    mode(page, 'plain')
    objective(page, 12, 3)
    page.locator('.i2-types summary').click()
    click(page, 'family', id='add')
    page.evaluate("""() => {
        state.work[state.active].items[0]=item(i5eQuestion(-1,'add','+','calc',F(2,3),F(1,4)));
        render();
    }""")
    page.locator('#answer').fill('1/')
    click(page, 'hint')
    before = page.evaluate('JSON.stringify(current())')
    page.locator('.i5e-resources summary').click()
    click(page, 'equivlab')
    click(page, 'eqmultiply')
    click(page, 'eqdivide')
    click(page, 'eqback')
    assert page.evaluate('JSON.stringify(current())') == before
    expect(page.locator('#answer')).to_have_value('1/')


def reward_bytes():
    def block(source):
        start = source.index(b'function pkmCrc8')
        return source[start:source.index(b'const mascot', start)]

    old, current = block(I1.OLD), block(HTML)
    assert old == current
    print(f'PKM · {len(current)} bytes · SHA-256 {hashlib.sha256(current).hexdigest()}', flush=True)


def configuration(page):
    mode(page, 'plain')
    assert page.evaluate('state.rewardConfig===null && state.publicId===""')
    page.evaluate("""() => {
        state.globalDone=true;
        state.rewardConfig={source:'F1TEST',ids:Object.fromEntries(rewardKeys.map((k,i)=>[k,'F1'+i]))};
        state.publicId='F1-PERFIL-FICTICIO';
        go('pkm');
    }""")
    assert page.locator('[data-act="reward"][data-key="global"]').count() == 1
    click(page, 'reward', key='global')
    first = page.locator('#rewardcode').text_content()
    click(page, 'reward', key='global')
    assert page.locator('#rewardcode').text_content() == first
    assert page.locator('#rewardcode').count() == 1
    page.reload()
    click(page, 'reward', key='global')
    assert page.locator('#rewardcode').text_content() == first
    assert page.evaluate("""() => {
        const codes=rewardKeys.map(k=>generateRewardCode(state.publicId,state.rewardConfig.source,state.rewardConfig.ids[k]));
        return new Set(codes).size===rewardKeys.length
    }""")


def run(browser, options, case):
    served = [HTML]
    context = browser.new_context(**options)
    context.route('**/*', lambda route: route.fulfill(body=served[0], content_type='text/html; charset=utf-8')
                  if route.request.url == URL else route.abort())
    page = context.new_page()
    page.set_default_timeout(5000)
    errors = []
    context.on('page', lambda new: new.on('pageerror', lambda error: errors.append(str(error))))
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.add_init_script("""let f1seed=90210; Math.random=()=>((f1seed=(Math.imul(f1seed,1664525)+1013904223)>>>0)/4294967296)""")
    try:
        page.goto(URL)
        case(page, served)
        assert not errors, errors
    finally:
        context.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--caso', action='append', help='Filtrar por nombre de caso.')
    parser.add_argument('--vista', action='append', choices=['ipad', 'pc', 'movil'])
    args = parser.parse_args()
    reward_bytes()
    cases = {
        'continuidad': lambda p, _: pending_and_backups(p),
        'pestanas-y-cuota': lambda p, _: storage_conflict(p),
        'novedad-y-repaso': lambda p, _: novelty(p),
        'cierres-i7c': lambda p, _: i7c_navigation(p),
        'pkm': lambda p, _: configuration(p),
        'global': lambda p, _: global_challenge(p),
        'accesibilidad': lambda p, _: accessibility(p),
        'sin-red-y-arbol': offline_and_tree,
        'repaso-espaciado': lambda p, _: spaced_review(p),
        'recurso-equivalencias': lambda p, _: fractions_resource(p),
        'agotamiento': lambda p, _: routes_bank(p),
        'novedad-entre-objetivos': lambda p, _: cross_objective_novelty(p),
        'progreso-visible': lambda p, _: visible_progress(p),
        'investigacion-pendiente': lambda p, _: pending_lab(p),
        'ilegible-y-lectura': lambda p, _: I1.failed_storage(p),
        'migracion-1.5': lambda p, s: I1.legacy(p, s, I1.OLD),
        'migracion-1.6': lambda p, s: I1.legacy(p, s, I1.V16),
    }
    failures = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium'))
        print(f'Chromium {browser.version} · HTML SHA-256 {hashlib.sha256(HTML).hexdigest()}', flush=True)
        for label, opts in (
            ('ipad', {**pw.devices['iPad (gen 7)'], 'viewport': {'width': 820, 'height': 1180}}),
            ('pc', {'viewport': {'width': 1280, 'height': 800}}),
            ('movil', {'viewport': {'width': 390, 'height': 844}, 'has_touch': True, 'is_mobile': True}),
        ):
            if args.vista and label not in args.vista:
                continue
            for name, case in cases.items():
                if args.caso and name not in args.caso:
                    continue
                try:
                    run(browser, opts, case)
                    print(f'PASS {label} · {name}', flush=True)
                except Exception:
                    failures += 1
                    print(f'FAIL {label} · {name}', flush=True)
                    traceback.print_exc()
        browser.close()
    if failures:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
