// node --test auditoria/scripts/i4b_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 const seeded=Object.create(Math);let seed=271828;seeded.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 return new Function("document","localStorage","window","console","Math",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},seeded);
}
const cases=[
  [
    "Geometría: 167 estructuras × 13 mundos; igualdad de áreas, construcción y regiones desiguales",
    "(()=>{\n let count=0,keys=new Set();\n const test=(mode,n,d,k=0)=>{for(let w=-1;w<12;w++){let q=i4bQuestion(w,'part',mode,n,d,k),z=i4bData(q),s=i4bPicture(q,true);\n  if(!validQuestion(q)||!z||q.world!==w||q.answer[0]*(mode==='build'?1:d)!==n*q.answer[1])throw Error(JSON.stringify(q));\n  if(!assess(q,{draft:mode==='build'?String(n):n+'/'+d}).ok||s.includes('NaN'))throw Error('answer '+mode);\n  let shaded=(s.match(/fill=\"#a990dc\"/g)||[]).length;\n  if(mode==='area'&&shaded!==4*n||['bar','triangle','circle','build'].includes(mode)&&shaded!==n||mode==='unequal'&&shaded!==1)throw Error('shade '+mode+' '+shaded+' '+n);\n  if(mode==='unequal'){let rects=[...s.matchAll(/<rect x=\"[^\"]+\" y=\"[^\"]+\" width=\"([^\"]+)\" height=\"[^\"]+\" fill=\"([^\"]+)\"/g)];let total=rects.reduce((a,m)=>a+Number(m[1]),0),filled=rects.filter(m=>m[2]==='#a990dc').reduce((a,m)=>a+Number(m[1]),0);if(rects.length!==4||Math.abs(total-320)>1e-8||Math.abs(filled/total-n/d)>1e-8)throw Error('area')}\n  if(mode==='build'&&((i4bBuildInput(q,item(q)).match(/data-act=\"paint\"/g)||[]).length!==2*d||i4bPicture(q,false)!==''))throw Error('build count');\n  keys.add(q.signature);count++;\n }};\n for(let d=2;d<=8;d++){for(let n=0;n<=2*d;n++)test('bar',n,d);for(let n=1;n<d;n++)test('circle',n,d);}\n for(let n=1;n<=3;n++){test('triangle',n,4);for(let k=0;k<2;k++)test('area',n,4,k);}\n for(let n=2;n<=8;n++)test('unequal',n,n+4);\n for(let d of [2,3,4,6,8])for(let n=1;n<=2*d;n++)test('build',n,d);\n return count===keys.size*13&&keys.size===167;\n})()"
  ],
  [
    "Aplicación y referencia: oráculo independiente, resultados propios, impropios y enteros, 13 mundos",
    "(()=>{\n let seen=new Set(),c=0;\n for(let w=-1;w<12;w++){\n let cases=[];for(let d=2;d<=8;d++){for(let n=1;n<=9;n++)cases.push(['meaning','share',n,d,0,n,d]);for(let n of [1,d-1,d,d+1,2*d])for(let k of [2,5,8]){cases.push(['meaning','operator',n,d,k,n*k,1],['wholecheck','samefraction',n,d,k,n*k,1])}for(let n=1;n<2*d;n++)if(n!==d)cases.push(['meaning','number',n,d,0,n,d]);}\n for(let d of [2,4,7,12])for(let n of [1,3,8,24])cases.push(['meaning','measure',n,d,0,n,d]);\n for(let n of [2,6,12,24])for(let d of [3,4,8,16])for(let k of [2,6,12,24])if(d!==n&&k!==d)cases.push(['wholecheck','reference',n,d,k,n,k]);\n for(let [id,m,n,d,k,p,r] of cases){let q=i4bQuestion(w,id,m,n,d,k);if(!validQuestion(q)||q.world!==w||q.answer[0]*r!==q.answer[1]*p||!pedagogyFor(q)||!assess(q,{draft:p+'/'+r}).ok)throw Error(JSON.stringify(q));for(let lang of ['es','en']){state.lang=lang;let picture=i4bPicture(q,true),worked=i4bWorked(q);if(picture.includes('NaN')||!worked.steps.every(s=>s.length===2&&s[0]&&s[1])||!worked.formula||i4bHints(q).length!==2)throw Error('render '+m);}\n seen.add(m);c++}\n }\n return seen.size===6&&c>4000;\n})()"
  ],
  [
    "Generador real: 3 familias × 13 mundos × 80 muestras, banco nuevo y fuentes históricas minoritarias",
    "(()=>{\n let modes=new Set(),fresh=0,old=0;\n for(let id of ['part','meaning','wholecheck'])for(let w=-1;w<12;w++)for(let i=0;i<80;i++){\n let q=make(id,w),z=i4bData(q);if(!validQuestion(q)||q.world!==w)throw Error(JSON.stringify(q));\n if(z){fresh++;modes.add(z.mode);let f=q.answer.join('/'),draft=q.type==='build'?String(q.answer[0]):f;if(!assess(q,{draft}).ok||!pedagogyFor(q))throw Error('new '+JSON.stringify(q));}\n else{old++;if(id!=='part'||!q.src)throw Error('Obsolete generator: '+JSON.stringify(q));}\n }\n return fresh+old===3120&&fresh>2900&&modes.size===12&&old>0;\n})()"
  ],
  [
    "Feedback: inversión, partes sin colorear, un solo término, falsa unidad, equivalentes y forma",
    "(()=>{\n let q=i4bQuestion(-1,'part','bar',3,4),errs=['4/3','3/1','3','4'].map(draft=>i4bFeedback(q,{draft,ok:false})[0]);\n if(new Set(errs).size!==4||!errs[0].includes('intercambiado')||!errs[1].includes('no coloreadas')||!errs[2].includes('partes tomadas')||!errs[3].includes('partes de una unidad'))return false;\n if(!assess(q,{draft:'6/8'}).ok||assess(q,{draft:'0,75'}).reason!=='fractionForm')return false;\n q=i4bQuestion(-1,'part','bar',7,4);if(!i4bFeedback(q,{draft:'7/8'})[0].includes('dos unidades'))return false;\n q=i4bQuestion(-1,'part','unequal',4,8);if(!i4bFeedback(q,{draft:'1/4'})[0].includes('áreas'))return false;\n q=i4bQuestion(-1,'part','bar',4,4);return assess(q,{draft:'1'}).ok&&assess(q,{draft:'4/4'}).ok;\n})()"
  ],
  [
    "Aplicación: distinguir reparto invertido, unidad A/B, diferencia y parte unitaria",
    "(()=>{\n let q=i4bQuestion(-1,'meaning','share',3,4);if(!i4bFeedback(q,{draft:'4/3'})[0].includes('invertido'))return false;\n q=i4bQuestion(-1,'wholecheck','reference',6,4,12);\n if(!i4bFeedback(q,{draft:'3/2'})[0].includes('comparado con A')||!i4bFeedback(q,{draft:'2'})[0].includes('invertido')||!assess(q,{draft:'1/2'}).ok||assess(q,{draft:'0.5'}).reason!=='fractionForm')return false;\n q=i4bQuestion(-1,'wholecheck','samefraction',3,4,2);\n if(!i4bFeedback(q,{draft:'9'})[0].includes('unidad A')||!i4bFeedback(q,{draft:'2'})[0].includes('una parte')||!assess(q,{draft:'6'}).ok)return false;\n q=i4bQuestion(-1,'meaning','measure',10,4);return i4bFeedback(q,{draft:'6'})[0].includes('diferencia')&&assess(q,{draft:'10/4'}).ok;\n})()"
  ],
  [
    "Construcción: 5/4 en dos unidades, posiciones arbitrarias, entrada equivalente y rechazo de incoherencias",
    "(()=>{\n let q=i4bQuestion(-1,'part','build',5,4),x=item(q);x.draft='5';x.cells=[0,2,4,6,7];\n if(!validItem(x)||!assess(q,x).ok||!i4bBuildInput(q,x).includes('Unidad 2'))return false;\n if(!assess(q,{draft:'5.5'}).invalid||!assess(q,{draft:'9'}).invalid||assess(q,{draft:'4'}).ok)return false;\n x.cells=[0,1];if(validItem(x))return false;x.cells=[];if(!validItem(x)||!assess(q,x).ok)return false;\n x.cells=[0,1,2,3,8];return !validItem(x);\n})()"
  ],
  [
    "Microlecciones: ejemplos independientes del mismo tipo, ayudas y reintentos sin dominio",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;\n for(let id of ['part','meaning','wholecheck']){\n teaching(id);let x=current(),l=state.lessons[id],q=x.q;\n if(!i4bData(q)||!i4bData(l.example)||q.signature===l.example.signature||i4bData(q).mode!==i4bData(l.example).mode||!app.innerHTML.includes('i2b-worked')||app.innerHTML.includes('data-act=\"hint\"'))throw Error('lesson '+id);\n x.draft=id==='part'?'99/1':'99';check();giveHint();giveHint();giveHint();\n if(!x.finished||x.ok||!app.innerHTML.includes('i2b-worked')||record(id).auto.length)throw Error('help '+id);\n let sig=q.signature;retryLesson();if(current().finished||current().q.signature===sig||!validState(state))throw Error('retry '+id);\n }\n let used=[];for(let n=1;n<=3;n++)for(let k=0;k<2;k++)used.push(i4bQuestion(-1,'part','area',n,4,k).signature);\n return i4bData(i4bLessonQuestion('part',used,'area',-1,true)).mode!=='area'&&validState(state);\n})()"
  ],
  [
    "Desafío: tres destrezas, sin ayuda, error no concede dominio, ronda autónoma sí",
    "(()=>{\n for(let round=0;round<12;round++){state=fresh();state.onboard=true;state.plain=true;start(4,'auto');let s=state.work[state.active];\n if(s.items.map(x=>x.q.id).join()!=='part,meaning,wholecheck')return false;\n for(let j=0;j<3;j++){s.index=j;render();let x=current(),q=x.q,z=i4bData(q);\n if(!z||!validState(state)||app.innerHTML.includes('data-act=\"hint\"')||x.seenBefore)return false;\n x.draft=round===0&&j===1?'9999':q.type==='build'?String(q.answer[0]):q.answer.join('/');check();\n if(round===0&&j===1){if(x.ok||!x.finished||record('meaning').auto.length)return false;}else if(!x.ok||!x.finished)return false;\n if(j<2&&mastered(4)||!validState(state))return false;\n }\n if(mastered(4)!==(round!==0))return false;\n }\n return true;\n})()"
  ],
  [
    "Dominio prospectivo: migrar partidas completas, conservar aciertos parciales y exigir aplicación nueva",
    "(()=>{\n state=fresh();record('part').auto=['old-part'];record('meaning').auto=['old-label'];record('wholecheck').auto=['old-whole'];\n if(mastered(4)||goalDetails(4).missing.join()!=='meaning'||goalDetails(4).remaining!==1)return false;\n let old=JSON.parse(JSON.stringify(state));delete old.meaningMasteryV;delete old.meaningLegacyMastered;\n let partial=JSON.parse(JSON.stringify(old));partial.records.wholecheck.auto=[];\n state=migrateSave(partial);if(mastered(4)||state.meaningLegacyMastered||goalDetails(4).missing.join()!=='meaning,wholecheck')return false;\n record('wholecheck').auto.push('old-whole');if(mastered(4))return false;\n record('meaning').auto.push(i4bQuestion(-1,'meaning','share',3,4).signature);if(!mastered(4)||!validState(state))return false;\n state=migrateSave(old);return mastered(4)&&state.meaningLegacyMastered&&record('meaning').auto.join()==='old-label'&&validState(state);\n})()"
  ],
  [
    "Temas, identidad matemática, borrador histórico y novedad sin reiniciar",
    "(()=>{\n state=fresh();state.onboard=true;state.prefs=[7];\n let a=i4bQuestion(7,'part','area',2,4,0),b=i4bQuestion(5,'part','area',2,4,0);if(a.signature!==b.signature)return false;\n record('part').practiced.push(a.signature);if(!item(b).seenBefore)return false;\n let old=C('¿Qué uso de la fracción destaca?','Which meaning is emphasised?','Reparto','Sharing',[B('Medida','Measurement'),B('Operador','Operator')],'Reparto','Sharing','Piensa','Think',{mathData:[1,3,4],world:7});old.id='meaning';old.signature=coreSig(old);\n state.work['practice:family:meaning']={mode:'practice',objective:4,index:0,created:Date.now(),items:[item(old)]};go('exercise','practice:family:meaning');current().draft='0';let snap=JSON.stringify(current());state.prefs=[5];state.lang='en';render();\n if(JSON.stringify(current())!==snap||!validState(state))return false;\n state=fresh();state.onboard=true;state.prefs=[7];let q=make('part',7);if(q.world!==7)return false;\n start(4,'practice','part');let x=current();x.draft='2';let saved=JSON.stringify(x);state.prefs=[5];state.lang='en';render();return JSON.stringify(current())===saved&&validState(state);\n})()"
  ],
  [
    "Investigación: tres casos completos, manipulación, predicciones incorrectas, aplicación y retorno",
    "(()=>{\n for(let j=0;j<i4bLabSamples().length;j++){state=fresh();state.onboard=true;state.unitLab=newI4bLab(j);go('unitlab');let z=i4bLabData(),a=i4bLabSamples()[j];\n if(!validState(state)||app.innerHTML.includes('i4b-unit1'))return false;\n i4bLabAction('i4b-pred1',1);i4bLabAction('i4b-check1');if(i4bLabAction('i4b-next1'))return false;\n for(let u=0;u<3;u++){i4bLabAction('i4b-unit1',u);if(!validState(state))return false;}\n i4bLabAction('i4b-unit1',a.to);i4bLabAction('i4b-next1');i4bLabAction('i4b-pred2',1);i4bLabAction('i4b-check2');for(let u=0;u<3;u++)i4bLabAction('i4b-unit2',u);i4bLabAction('i4b-unit2',a.to2);i4bLabAction('i4b-next2');\n z.draft1='99';i4bLabAction('i4b-appcheck');if(z.step!==4)return false;\n z.draft1=String(a.app[0]/a.app[1]);i4bLabAction('i4b-appcheck');if(z.step!==4)return false;\n z.draft1=a.app[0]+'/'+a.app[1];i4bLabAction('i4b-appcheck');if(z.step!==5||!validState(state))return false;\n z.draft2=String(a.app[2]*a.app[3]+1);i4bLabAction('i4b-appcheck');if(z.step!==5)return false;\n z.draft2=fs(F(a.app[2]*a.app[3],a.app[4]));i4bLabAction('i4b-appcheck');\n if(z.step!==6||!validState(state)||mastered(4)||!studied(4)||state.explored.join()!=='4')return false;\n let snap=JSON.stringify(z);state.lang='en';go('home');go('unitlab');if(JSON.stringify(i4bLabData())!==snap||!app.innerHTML.includes('Investigation complete'))return false;\n i4bLabAction('i4b-new');if(!validState(state)||!studied(4)||state.explored.join()!=='4')return false;\n }\n return true;\n})()"
  ],
  [
    "Escala de barras, independencia de la investigación de I4a y del borrador de práctica",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;start(4,'practice','wholecheck');let key=state.active;current().draft='7/';let snap=JSON.stringify(current());\n state.equivInvestigation=newI4aInvest(0);let eqSnap=JSON.stringify(state.equivInvestigation);\n go('unitlab');i4bLabAction('i4b-pred1',0);i4bLabAction('i4b-check1');\n let widths=[];for(let u=0;u<3;u++){i4bLabAction('i4b-unit1',u);let m=app.innerHTML.match(/<rect x=\"20\" y=\"25\" width=\"([^\"]+)\"/);if(!m)return false;widths.push(m[1]);}\n if(new Set(widths).size!==1)return false;let lab=JSON.stringify(i4bLabData());go('exercise',key);\n return JSON.stringify(current())===snap&&JSON.stringify(state.equivInvestigation)===eqSnap&&JSON.stringify(i4bLabData())===lab&&validState(state);\n})()"
  ],
  [
    "Guardado: rechazo de preguntas, selecciones, dominio y fases manipuladas",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;start(4,'practice','part');let key=state.active;state.work[key].items[0]=item(i4bQuestion(-1,'part','build',5,4));let x=current();x.draft='5';x.cells=[0,1,2,4,7];go('unitlab');let snap=JSON.stringify(state);\n for(let code of ['s.unitLab.step=6','s.unitLab.sample=99','s.unitLab.u1=2','s.unitLab.p1=9','s.meaningLegacyMastered=true','delete s.meaningMasteryV','s.work[key].items[0].q.answer=[4,1]','s.work[key].items[0].q.mathData[2]=99','s.work[key].items[0].cells=[0,1]']){\n let s=JSON.parse(snap);eval(code);try{migrateSave(s);return false}catch{}\n }\n return JSON.stringify(state)===snap&&validState(state);\n})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));

test('Restauración real al arrancar: investigación I4b, idioma, fase y borrador',()=>{
 const store=new Map(), first=boot(html,store);
 first(`(()=>{state=fresh();state.onboard=true;go('unitlab');i4bLabAction('i4b-pred1',0);i4bLabAction('i4b-check1');i4bLabAction('i4b-unit1',2);i4bLabAction('i4b-next1');i4bLabAction('i4b-pred2',2);i4bLabAction('i4b-check2');i4bLabAction('i4b-unit2',1);i4bLabAction('i4b-next2');state.unitLab.draft1='5/';state.lang='en';render();return validState(state)})()`);
 const before=first("JSON.stringify(state.unitLab)"), restarted=boot(html,store);
 assert.equal(restarted("state.screen"),"unitlab");
 assert.equal(restarted("state.lang"),"en");
 assert.equal(restarted("JSON.stringify(state.unitLab)"),before);
 assert.equal(restarted("app.innerHTML.includes('Apply: fixed amount') && screenName()==='Explore: change the whole' && validState(state)"),true);
});
test('Textos de representación: una parte en singular y unidad explícita',()=>{
 const r=boot(html);
 assert.equal(r("i4bWorked(i4bQuestion(-1,'part','area',1,4,0)).steps[1][0]"),"Hay una parte coloreada.");
 assert.equal(r("i4bQuestion(-1,'part','bar',7,4).ask[0].includes('tramo de 0 a 1')"),true);
});
