from playwright.sync_api import sync_playwright
import pathlib,json
u='file://'+str(pathlib.Path('racionalesMYP3.html').resolve())
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':820,'height':1180},has_touch=True,locale='es-ES'); pg=c.new_page(); pg.goto(u)
    r=pg.evaluate("""()=>{const out={};const ids=['multiply','effect','signmul','inverse','divzero','divide','divcontext','diverror','mixed','fractionof','remain','model','power','powerneg','zero','samebase','samebasediv','sameexp','sameexpdiv','powerpower','powererror','pattern','root','rootmeaning'];
    for(const id of ids){let n=300,err=0,base1=0,badAns=0,ex=null;for(let i=0;i<n;i++){try{const q=family[id].gen(3);const t=(q.ask&&q.ask[0])||'';if(/\\(1\\)\\^|\\(1\\)/.test(t))base1++;if(q.type==='num'&&q.answer&&(!q.answer[1]||!isFinite(q.answer[0]/q.answer[1])))badAns++;ex=ex||t}catch(e){err++}}out[id]={err,base1,badAns,ex}}return out}""")
    for k,v in r.items(): print(k,{a:b for a,b in v.items() if a!='ex'},(v['ex'] or '')[:90])
    b.close()
