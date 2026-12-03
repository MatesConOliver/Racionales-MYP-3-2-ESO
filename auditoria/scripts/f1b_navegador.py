"""Recorridos F1b y regresión F1a con la prioridad de Inicio aprobada para F1b."""
import argparse
from f1a_navegador import ROOT, audit, expect, sync_playwright, shutil, os
import f1a_navegador

captures = ROOT / 'auditoria' / 'capturas' / 'F1b'


def progress(page, _):
    audit.mode(page, 'plain')
    audit.objective(page, 12, 3)
    audit.click(page, 'start', i=12, mode='auto')
    page.evaluate("""() => {state.work[state.active].items=[
      item(i5eQuestion(-1,'add','+','calc',F(1,2),F(2,3))),
      item(i5eQuestion(-1,'sub','−','calc',F(5,6),F(1,3))),
      item(i5eGenerate(-1,'decadd',[],z=>z.skill==='decimalAdd'))];render()}""")
    for _ in range(3):
        audit.solve(page)
        audit.click(page, 'next')
    audit.objective(page, 12, 3)
    expect(page.locator('.i2-goal')).to_contain_text('3/6 destrezas')
    audit.click(page, 'space', i=3)
    row = page.locator('.objective').filter(has_text='Sumo y resto fracciones y decimales')
    expect(row).to_contain_text('3/6 destrezas')
    if page.viewport_size['width'] == 820:
        row.screenshot(path=captures / 'progreso.png')


def nova(page, _):
    audit.mode(page, 'plain')
    audit.objective(page, 5, 1)
    audit.click(page, 'explore', i=5)
    audit.click(page, 'i4c-lpred', i=0)
    page.locator('#home').click()
    audit.click(page, 'explore', i=5)
    audit.click(page, 'i4c-lcheck')
    page.locator('#i4c-lanswer').fill('2')
    snapshot = page.evaluate('state.upLab')
    page.locator('#home').click()
    page.reload()
    card = page.locator('.i2-next')
    expect(card).to_contain_text('Reconstruye una unidad')
    if page.viewport_size['width'] == 820:
        card.screenshot(path=captures / 'nova.png')
    audit.click(page, 'lang')
    audit.click(page, 'worlds')
    audit.mode(page, 'mix')
    page.locator('#settings').click()
    raw = audit.I1.download(page, 'export')
    audit.I1.reset(page, True)
    page.locator('#settings').click()
    audit.I1.upload(page, raw, True, 'confirm')
    page.reload()
    page.locator('#home').click()
    card.locator('[data-act="explore"]').click()
    expect(page.locator('#i4c-lanswer')).to_have_value('2')
    assert page.evaluate('state.upLab') == snapshot


def nine_routes(page, _):
    audit.mode(page, 'plain')
    for i in [3, 4, 5, 6, 7, 9, 11, 16, 20]:
        snapshot = page.evaluate("""i => {
          state=fresh();state.onboard=true;state.plain=true;
          const lab=investigationLabs[i];
          if(lab){
            if([5,7,9].includes(i))startExplore(i);
            const z=state[lab[0]]??=lab[2](0);
            z[i===4?'p1':'pred']=0;
          }else{
            startExplore(i);current().draft='0';
          }
          go('home');if(!validState(state))throw Error('invalid fixture '+i);
          return lab?state[lab[0]]:state.work['explore:'+i];
        }""", i)
        page.reload()
        button = page.locator('.i2-next button')
        expect(button).to_have_count(1)
        button.click()
        result = page.evaluate("""i=>{
          const screen={4:'unitlab',5:'uplab',6:'equivlab',7:'conversionlab',9:'densitylab'}[i]||'exercise';
          if(state.screen!==screen||!validState(state))throw Error('wrong route '+i);
          return investigationLabs[i]?state[investigationLabs[i][0]]:state.work[state.active];
        }""", i)
        assert result == snapshot, i


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--regresion-f1a', action='store_true')
    if parser.parse_args().regresion_f1a:
        f1a_navegador.main()
    else:
        captures.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium'))
            for name, options in [('iPad', pw.devices['iPad (gen 7)'] | {'viewport': {'width':820,'height':1180}}),
                                  ('PC', {'viewport': {'width':1280,'height':800}}),
                                  ('móvil', {'viewport': {'width':390,'height':844},'is_mobile':True,'has_touch':True})]:
                for case in [progress, nova, nine_routes]:
                    audit.run(browser, options, case)
                    print('PASS', name, case.__name__, flush=True)
