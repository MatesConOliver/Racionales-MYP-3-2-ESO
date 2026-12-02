/* Desde la raíz: node --test auditoria/scripts/i1_logica.js */
'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const {execFileSync}=require('node:child_process');
const {createHash}=require('node:crypto');
const reference='9fea961d7888d5847e0cbf4569ccaf73e4516e56';
const original=execFileSync('git',['show',reference+':racionalesMYP3.html'],{encoding:'utf8'});
const v16=fs.readFileSync('referencias/level-up-racionales-2eso-v1.6.html','utf8');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
const key='levelup-ration-myp3-v1';
function boot(source=html,storage=new Map(),fail={}){
  const nodes=new Map();
  function node(id){
    if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',
      classList:{toggle(){}},addEventListener(){},focus(){},insertAdjacentHTML(_,s){this.innerHTML+=s}});
    return nodes.get(id);
  }
  const context=vm.createContext({document:{getElementById:node,addEventListener(){},documentElement:{},body:node('body')},
    localStorage:{getItem(k){if(fail.read)throw Error('read');return storage.get(k)??null},
      setItem(k,v){if(fail.write)throw Error('quota');storage.set(k,v)}},window:{scrollTo(){}},console});
  const evaluate=code=>vm.runInContext(code,context,{timeout:15000});
  evaluate('let rngSeed=314159;Math.random=()=>((rngSeed=(Math.imul(rngSeed,1664525)+1013904223)>>>0)/4294967296)');
  evaluate(source.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]);
  return {run:code=>JSON.parse(JSON.stringify(evaluate(code))??'null'),storage,node};
}
test('Base auditada y generador PKM byte por byte',()=>{
  assert.equal(createHash('sha256').update(original).digest('hex'),'6f5103dcb2e8d87d55d2bcc244a559db21ff3dd691aeaa5ae9c40d60885df9e2');
  const code=s=>s.slice(s.indexOf('function pkmCrc8'),s.indexOf('const mascot'));
  assert.equal(code(html),code(original));
  assert.equal(boot().run('generateRewardCode("TEST-LOCAL","TEST","ACT01")'),boot(original).run('generateRewardCode("TEST-LOCAL","TEST","ACT01")'));
  assert.equal(boot().run('state.rewardConfig'),null);
});
for(const [version,source] of [['1.5',original],['1.6',v16]])test('Migrar perfil ficticio '+version+' y recargar',()=>{
  const old=boot(source);old.run(`state.onboard=true;state.prefs=[5];start(5,'practice','uparea');current().draft='7';current().hints=1;
    teaching('add');current().draft='1 /';state.globalDone=true;state.rewardConfig={source:'TEST',ids:Object.fromEntries(rewardKeys.map((k,i)=>[k,'T'+i]))};
    state.publicId='TEST-LOCAL';let r=record('routes'),route=make('routes',-1);r.auto.push(route.signature);r.practiced.push(route.signature);r.last=12345;delete r.first;save()`);
  const raw=old.storage.get(key),app=boot(html,old.storage);
  assert.equal(app.storage.get(key+'-original'),raw);
  for(const instance of [app,boot(html,old.storage)]){
    assert.deepEqual(instance.run(`[state.version,loadIssue,state.globalDone,state.lessons.add.item.draft,state.work['practice:family:uparea'].items[0].draft,
      state.work['practice:family:uparea'].items[0].hints,record('routes').auto.length,record('routes').legacySeen.length,record('routes').first,
      state.rewardConfig.source,state.publicId,validState(state)]`),[2,'',true,'1 /','7',1,1,1,12345,'TEST','TEST-LOCAL',true]);
  }
});
test('Bloqueo de lectura, JSON corrupto, cuota y conflicto entre pestañas',()=>{
  for(const raw of ['{corrupt','null','false','{}']){
    const storage=new Map([[key,raw]]),app=boot(html,storage);
    assert.deepEqual(app.run("go('settings');[loadIssue,lastRaw]"),['invalid',raw]);
    assert.equal(storage.get(key),raw);
  }
  const store=new Map(),fail={},app=boot(html,store,fail),raw=store.get(key);
  fail.write=true;assert.equal(app.run("state.large=true;save();writeIssue"),true);assert.equal(store.get(key),raw);
  fail.write=false;assert.equal(app.run('save();writeIssue'),false);assert.equal(JSON.parse(store.get(key)).large,true);
  fail.read=true;assert.equal(boot(html,store,fail).run('loadIssue'),'read');
  fail.read=false;store.set(key,'changed');assert.equal(app.run('save();loadIssue'),'changed');assert.equal(store.get(key),'changed');
});
test('Validación anidada antes de sustituir',()=>{
  const app=boot();app.run("state.onboard=true;teaching('method');start(0,'practice','tree');labData();record('tree')");
  for(const invalid of ['s.explored=null','s.rewardConfig={}','s.work[key].index=9','s.work[key].items[0].q.answer=[1,0]',
    's.work[key].items[0].q.visual.a=-1','s.work[key].items[0].q.type="other"','s.active="missing"',
    's.lessons.method.example.choices=[]','s.lessons.method.item.q.correct=null','s.records.tree.auto=["x","x"]',
    's.records.tree.last=-1','s.equivLab.d=0','s.visualPrefs.remote=null','s.work[key].items[0].q.visual.names=[]',
    's.prefs=[-1]','s.errors.invalid={sig:"a"}','s.version=100']){
    assert.equal(app.run(`(()=>{let s=JSON.parse(JSON.stringify(state)),key=state.active;${invalid};try{migrateSave(s);return false}catch{return true}})()`),true,invalid);
  }
});
test('67 familias × 13 mundos × 3 muestras y seis exploraciones: identidad y esquema',()=>{
  const app=boot();
  const result=app.run(`(()=>{let count=0;for(let id of Object.keys(family))for(let w=-1;w<12;w++)for(let n=0;n<3;n++){
    let q=make(id,w);if(!Array.isArray(q.mathData)||!validQuestion(JSON.parse(JSON.stringify(q))))throw Error(id+' / '+JSON.stringify(q));
    let before=q.signature;q.ask=['Texto 999','Changed 888'];q.world=-1;q.artKeys=[];if(coreSig(q)!==before)throw Error(id);
    count++}for(let i of Object.keys(exploreMeta).map(Number))for(let x of exploreItems(i))if(!validItem(x)||!x.q.mathData)throw Error('explore '+i);
    return [Object.keys(family).length,count,Object.keys(exploreMeta).length]})()`);
  assert.deepEqual(result,[67,2613,6]);
});
test('Rutas 3×2 y 3×3, reservas y desafío practicado entre medias',()=>{
 const app=boot();assert.deepEqual(app.run(`(()=>{
   state.onboard=true;Math.random=()=>0.3;let a=make('routes',3),b=make('routes',11);Math.random=()=>0.4;let c=make('routes',11);
   state.plain=true;start(3,'auto');let s=state.work['auto:3'];s.index=s.items.findIndex(x=>x.q.id==='routes');s.items[s.index]=item(a);
   let pending=s.items[s.index];pending.draft='1';go('home');start(3,'practice','routes');let separate=current().q.signature!==a.signature;
   // A saved queue may legitimately predate reservation checks.
   state.work[state.active].items[0]=item(b);current().draft='10';check();go('exercise','auto:3');let draft=current().draft;
   current().draft='10';check();return [a.signature===b.signature,a.signature!==c.signature,a.answer,c.answer,separate,draft,current().ok,current().seenBefore,record('routes').auto.length]
 })()`),[true,true,[10,1],[20,1],true,'1',true,true,0]);
});
test('Parser y condiciones de forma con oráculos racionales',()=>{
 const app=boot();for(const raw of ['1 2','1 3/5','1/0','- 1 2/5','2 .5','25 %'])assert.equal(app.run('parseNum('+JSON.stringify(raw)+')'),null,raw);
 for(const [raw,value] of [[' 1 / 2 ',[1,2]],['1 / − 2',[-1,2]],['− 0,5',[-1,2]],['.25',[1,4]]])assert.deepEqual(app.run('parseNum('+JSON.stringify(raw)+').v'),value);
 const assess=(q,draft)=>app.run('assess('+JSON.stringify(q)+','+JSON.stringify({draft})+')');
 const q={id:'reduce',answer:[-1,2],type:'num',irreducible:true};
 for(const raw of ['-1/2','1/−2'])assert.deepEqual(assess(q,raw),{ok:true});
 assert.deepEqual(assess(q,'-2/4'),{format:true,reason:'simplify'});assert.deepEqual(assess(q,'-0,5'),{format:true,reason:'fraction'});
 assert.deepEqual(assess(q,'1/2'),{ok:false});
 assert.deepEqual(assess({...q,answer:[2,1]},'2'),{ok:true});
 assert.deepEqual(assess({...q,id:'decimal',answer:[2,1]},'2'),{format:true,reason:'fraction'});
 assert.deepEqual(assess({...q,id:'decimal',answer:[2,1]},'2/1'),{ok:true});
 assert.deepEqual(assess({id:'part',answer:[1,2],type:'num'},'0.5'),{format:true,reason:'fractionForm'});
 const unit={id:'unit',answer:[3,5],type:'num'};
 assert.deepEqual(assess(unit,'0.6'),{format:true,reason:'fractionForm'});assert.deepEqual(assess(unit,'36 / 60'),{ok:true});
 const pct={id:'percent',answer:[25,1],type:'num',percentPoints:true};
 assert.deepEqual(assess(pct,'25 %'),{ok:true});assert.deepEqual(assess(pct,'0,25'),{ok:false});
 assert.deepEqual(assess({...pct,percentPoints:false},'25 %'),{invalid:true});
});
test('Potencias, exponentes y base positiva o con signo explícito en ambos idiomas',()=>{
 const app=boot();assert.deepEqual(app.run(`(()=>{let ones=0,even=0,signed=0;
 for(let i=0;i<150;i++){for(let id of ['samebase','samebasediv','powerpower']){
 let q=i7bGenerate(-1,id,[],'direct'),{a,n,k:m}=i7bData(q);if([0,1,-1].includes(val(a))||q.answer[0]!==({samebase:n+m,samebasediv:n-m,powerpower:n*m})[id])throw Error(id)}
 for(let id of ['sameexp','sameexpdiv']){let q=i7bGenerate(-1,id,[],'direct'),{a:[a,b],b:[c,d],n}=i7bData(q);
 let num=id==='sameexp'?a*c:a*d,den=id==='sameexp'?b*d:b*c;if(q.answer[0]*den!==num*q.answer[1])throw Error(id);
 if(n%2===0)even++;if(a<0||c<0){signed++;if(!q.ask[0].includes('signos')||!q.ask[1].includes('signed'))throw Error(id)}else if(!q.ask[0].includes('positiva')||!q.ask[1].includes('positive'))throw Error(id)}
 let q=i7aGenerate(-1,'zero',[],'special'),z=i7aData(q);if(z&&eq(z.a,F(1))&&eq(z.result,F(1)))ones++}return [even>0,ones>0,signed>0]})()`),[true,true,true]);
});
test('Dominio, recuperación, asistencia, global y repaso a las 24 horas',()=>{
 const app=boot();assert.deepEqual(app.run(`(()=>{state.onboard=true;state.plain=true;
 function finish(id,mode,extra={}){let x=item(make(id,-1,avoidFor(id)));Object.assign(x,{ok:true,attempts:1,finished:true},extra);evidence(x,mode);return x}
 for(let round=0;round<2;round++){for(let x of i5dRound('auto')){Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'auto')}if(round===0&&i5dGoal().complete)throw Error('Premature signs mastery')};if(!i5dGoal().complete)throw Error('Signs mastery not reached');let first=record('signadd').first,subCount=record('signsub').auto.length;
 finish('signadd','auto',{ok:false});let kept=mastered(11);finish('signadd','practice');let recovered=state.reviewed.includes('signadd')&&!state.errors.signadd;
 finish('signsub','auto',{assisted:true});let assisted=record('signsub').auto.length===subCount;
 let before=dueSkills(first+86400000-1);for(let id of objectives[11][2])record(id).first=first;
 let at=dueSkills(first+86400000);for(let id of at)record(id).first-=86400001;
 startSpaced();let s=state.work.spaced,saved=JSON.stringify(s);go('home');startSpaced();let same=JSON.stringify(s)===saved;
 let x=current();Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'spaced');let cons=record(x.q.id).consolidated;
 startGlobal();s=state.work.global;for(let x of s.items){record(x.q.id).practiced.push(x.q.signature);Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'global')}
 s.index=18;summary(s,'global');return [kept,recovered,assisted,before,at,same,cons,s.items.length,s.items.every(x=>x.seenBefore),state.globalDone,state.globalBest.counts]
 })()`),[true,true,true,[],['signadd','signsub'],true,true,18,true,true,[3,3,3,3,3,3]]);
});

test('Preferencias de cada modo, lección, ejemplo retirado y exploración enlazada',()=>{
 const app=boot();assert.deepEqual(app.run(`(()=>{
  for(let mode of ['practice','auto','review','global','spaced']){
    state=fresh();state.onboard=true;state.prefs=[5];let key=mode;
    let a=item(make('uparea',5)),b=item(make('uparea',5));a.draft='7';a.hints=1;
    let s={mode,objective:mode==='global'||mode==='spaced'?-1:5,index:0,created:1,items:[a,b]};
    state.work[key]=s;state.prefs=[7];go('exercise',key);
    if(s.items[0]!==a||a.q.world!==5||a.hints!==1||s.items[1].q.world!==7||!preservedThemeNote(a.q,a))throw Error(mode);
    state.plain=true;render();if(s.items[1].q.world!==-1)throw Error(mode+' plain')
  }
  state=fresh();state.onboard=true;state.prefs=[5];teaching('uparea');let l=state.lessons.uparea;
  let old=l.example.signature,oldItem=l.item.q.signature;state.prefs=[7];render();
  if(l.item.q.world!==7||l.example.world!==7||![old,oldItem].every(k=>lessonSignatures('uparea').includes(k)))throw Error('lesson');
  l.item.draft='4';l.item.hints=1;state.plain=true;render();if(l.item.q.world!==7||l.item.hints!==1||l.example.world!==-1)throw Error('started lesson');
  // I4c replaces NEW objective-5 explorations with the independent uplab.
  // Keep the original regression for saved, three-question historical explorations.
  state.plain=false;state.prefs=[5];
  state.work['explore:5']={mode:'explore',objective:5,items:exploreItems(5),index:0,created:Date.now()};
  startExplore(5);let e=state.work['explore:5'];e.items[0].draft='2';
  if(state.screen!=='exercise'||state.active!=='explore:5')throw Error('historical exploration not resumed');
  let sigs=e.items.map(x=>x.q.signature);state.prefs=[7];render();
  if(e.items[0].q.world!==5||e.items[1].q.world!==-1||e.items[2].q.world!==-1||e.items.some((x,i)=>x.q.signature!==sigs[i]))throw Error('linked');
  state.work['explore:5']={mode:'explore',objective:5,items:exploreItems(5),index:0,created:Date.now()};
  startExplore(5);state.prefs=[5];render();
  if(state.work['explore:5'].items.some(x=>x.q.world!==5))throw Error('unstarted exploration');
  delete state.work['explore:5'];startExplore(5);
  if(state.screen!=='uplab'||state.active!==null||state.work['explore:5']||!validState(state))throw Error('new exploration');
  i4cLabAction('i4c-lpred',2);i4cLabAction('i4c-lcheck');state.upLab.draft='1';
  let lab=JSON.stringify(state.upLab),reserved=JSON.stringify(state.upLabSeen);
  state.prefs=[7];render();state.plain=true;render();state.lang='en';render();
  if(state.screen!=='uplab'||JSON.stringify(state.upLab)!==lab||JSON.stringify(state.upLabSeen)!==reserved||!validState(state))throw Error('I4c linked case');
  state.plain=false;state.lang='es';
  state.prefs=[];return [preferredWorlds().length,allowedWorld(-1),validState(JSON.parse(JSON.stringify(state)))]
 })()`),[12,true,true]);
});
test('Novedad de ejemplos, banco agotado y límites del logro global',()=>{
 const app=boot();
 assert.deepEqual(app.run(`(()=>{state.onboard=true;state.plain=true;teaching('tree');let q=state.lessons.tree.example;
 let x=item(q);Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'global');let credited=record('tree').auto.length;
 for(let a of [2,3,4])for(let b of [2,3])for(let c of [2,3,4])record('tree').practiced.push(JSON.stringify(['math2','tree','num',[a,b,c,false]]));
 start(0,'practice','tree');let review=current().seenBefore&&app.innerHTML.includes('Pregunta de repaso');
 function globalCase(counts){state=fresh();state.onboard=true;startGlobal();let s=state.work.global,seen=Array(6).fill(0);
 for(let x of s.items){let i=spOf(owner(x.q.id));x.finished=true;x.ok=true;x.attempts=(seen[i]++<counts[i]?1:2)}
 s.index=18;summary(s,'global');return state.globalDone}
 return [credited,review,globalCase([3,3,3,2,2,2]),globalCase([3,3,3,3,2,1]),globalCase([3,3,2,2,2,2])]
 })()`),[0,true,true,false,false]);
});
test('Firmas históricas equivalentes conservan ambos créditos y bloquean otro',()=>{
 const old=boot(original);old.run(`state.onboard=true;Math.random=()=>0.3;let r=record('routes');
 for(let w of [3,11]){let x=item(make('routes',w));Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'auto')}save()`);
 assert.equal(old.run("record('routes').auto.length"),2);
 const app=boot(html,old.storage);
 assert.deepEqual(app.run(`Math.random=()=>0.3;let x=item(make('routes',3));Object.assign(x,{ok:true,attempts:1,finished:true});evidence(x,'auto');
 [record('routes').auto.length,record('routes').legacySeen.length,x.seenBefore]`),[2,1,true]);
});
test('Reemplazo que falla conserva la última copia legible y la sesión en memoria',()=>{
 const storage=new Map(),fail={},app=boot(html,storage,fail);
 const prior=storage.get(key);app.run("let next=fresh();next.lang='en'");
 fail.write=true;app.run("replaceSave(next)");
 assert.equal(storage.get(key),prior);assert.equal(app.run("state.lang"),'es');
 storage.set(key+'-previous',prior);storage.set(key,'{dañada');
 const damaged=boot(html,storage);damaged.run("replaceSave(fresh())");
 assert.equal(storage.get(key+'-previous'),prior);assert.equal(storage.get(key+'-unreadable'),'{dañada');
});

test('Operandos con igual resultado, operaciones conmutativas y representación',()=>{
 const app=boot();assert.deepEqual(app.run(`(()=>{
  const key=(id,data)=>coreSig({id,type:'num',mathData:data});
  return [key('add',['+',F(1),F(2)])===key('add',['+',F(2),F(1)]),
    key('add',['+',F(1),F(2)])!==key('add',['+',F(0),F(3)]),
    key('sub',['−',F(1),F(2)])!==key('sub',['−',F(2),F(1)]),
    key('reduce',[2,4])!==key('reduce',[3,6]),key('equiv',[1,3,2,true])!==key('equiv',[1,3,2,false])]
 })()`),[true,true,true,true,true]);
});
test('Borrador histórico de potencia con base 1 y exponente par abierto',()=>{
 const old=boot(original);old.run(`state.plain=true;state.onboard=true;start(19,'auto');
 for(let id of ['samebase','sameexp']){let s=state.work['auto:19'];let idx=s.items.findIndex(x=>x.q.id===id);
 let q;do{q=make(id,-1)}while(id==='samebase'?!q.ask[0].includes('potencia de base 1.'):!q.ask[0].includes('exponente 2.'));
 s.items[idx]=item(q);s.items[idx].draft='2/'}save()`);
 const app=boot(html,old.storage);assert.deepEqual(app.run(`(()=>{
 let items=state.work['auto:19'].items,a=items.find(x=>x.q.id==='samebase'),b=items.find(x=>x.q.id==='sameexp');
 let es=[displayAsk(a.q).includes('Suma los exponentes'),displayAsk(b.q).includes('base positiva')];state.lang='en';
 return [a.draft,b.draft,...es,displayAsk(a.q).includes('Add the exponents'),displayAsk(b.q).includes('positive base')]
 })()`),['2/','2/',true,true,true,true]);
});
