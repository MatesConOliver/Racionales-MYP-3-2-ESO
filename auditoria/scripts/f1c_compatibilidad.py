"""Verificación de transporte real y selección de compatibilidad para iPad."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import shutil
import traceback
from threading import Thread

from f1a_navegador import ROOT, audit, expect, sync_playwright
from f1b_navegador import nine_routes


def offline(context, url):
    context.add_init_script("let seed=90210; Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)")
    page = context.new_page()
    errors, blocked = [], []
    page.on('pageerror', lambda error: errors.append(str(error)))
    def route(request):
        if request.request.url == url:
            request.continue_()
        else:
            blocked.append(request.request.url)
            request.abort()
    context.route('**/*', route)
    page.goto(url)
    audit.mode(page, 'favorites', 4)
    audit.objective(page, 0, 0)
    audit.click(page, 'learnfirst')
    expect(page.locator('.tree-scroll').first).to_be_visible()
    page.evaluate("teaching('root')")
    expect(page.locator('math msqrt').first).to_be_visible()
    # Use a generated theme whose illustration normally requires HTTPS.
    page.evaluate("""() => {
      for(const id of ['part','dist','power','root'])for(let n=0;n<40;n++){
        const q=make(id,4);if(!artKeys(q).length)continue;
        const key='practice:family:'+id;
        state.work[key]={mode:'practice',objective:owner(id),items:[item(q)],index:0,created:1};
        go('exercise',key);return;
      }throw Error('missing illustrated exercise');
    }""")
    page.locator('.context-art-item').first.scroll_into_view_if_needed()
    expect(page.locator('.art-fallback').first).to_be_visible()
    assert any(u.startswith('https://') for u in blocked)
    expect(page.locator('#i2c-question')).to_be_visible()
    audit.click(page,'hint')
    audit.solve(page)
    assert page.evaluate('current().ok && current().hints===1')
    audit.objective(page,18,5)
    audit.click(page,'start',i=18,mode='auto')
    audit.solve(page)
    assert page.evaluate('record(current().q.id).auto.includes(current().q.signature)')
    audit.objective(page,5,1)
    audit.click(page,'explore',i=5)
    audit.click(page,'i4c-lpred',i=0)
    audit.click(page,'i4c-lcheck')
    page.locator('#i4c-lanswer').fill('2')
    page.locator('#home').click()
    audit.click(page,'lang')
    audit.click(page,'worlds')
    audit.mode(page,'plain')
    page.reload()
    assert page.evaluate("state.lang==='en' && state.plain && state.upLab.draft==='2'")
    page.locator('#settings').click()
    raw=audit.I1.download(page,'export')
    audit.I1.reset(page,True)
    page.locator('#settings').click()
    audit.I1.upload(page,raw,True,'confirm')
    assert json.loads(audit.I1.download(page,'export'))==json.loads(raw)
    assert not errors,errors


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('engine',choices=['chromium','webkit'])
    parser.add_argument('--origen',choices=['http','file','ambos'],default='ambos')
    parser.add_argument('--solo-interfaz',action='store_true',help='Selección adicional de WebKit')
    args=parser.parse_args()
    if args.solo_interfaz and args.engine!='webkit':
        parser.error('--solo-interfaz requiere webkit')
    engine=args.engine
    handler=partial(SimpleHTTPRequestHandler,directory=str(ROOT))
    with ThreadingHTTPServer(('127.0.0.1',0),handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever,daemon=True).start()
        path=ROOT/'racionalesMYP3.html'
        exe=os.getenv('CHROMIUM') or shutil.which('chromium')
        browser=getattr(pw,engine).launch(**({'executable_path':exe} if engine=='chromium' and exe else {}))
        opts={**pw.devices['iPad (gen 7)'],'viewport':{'width':820,'height':1180}}
        try:
            for url in [path.as_uri(),f'http://127.0.0.1:{server.server_port}/{path.name}']:
                if args.solo_interfaz or args.origen not in ('ambos',url.split(':')[0]):continue
                with browser.new_context(**opts) as context:
                    offline(context,url)
                print('PASS',engine,url.split(':')[0],browser.version,flush=True)
            if engine=='webkit' and args.solo_interfaz:
                from f1a_navegador import route_notes
                failures=[]
                for fn in [audit.accessibility,audit.novelty,audit.global_challenge,nine_routes,route_notes]:
                    try:
                        case=fn if fn in (nine_routes,route_notes) else lambda p,_:fn(p)
                        audit.run(browser,opts,case)
                        print('PASS webkit',fn.__name__,flush=True)
                    except Exception:
                        failures.append(fn.__name__)
                        traceback.print_exc()
                if failures:raise RuntimeError(', '.join(failures))
        finally:
            browser.close()
            server.shutdown()

if __name__=='__main__':
    main()
