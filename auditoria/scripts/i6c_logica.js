const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(html){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 let document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},storage=new Map(),localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},Math)
}




const cases=[
  [
    "Generadores, mundos, ES/EN y oráculo independiente",
    "(()=>{state=fresh();let coverage=new Set();for(let id of i6cIds)for(let w=-1;w<12;w++)for(let j=0;j<55;j++){state.plain=w<0;state.prefs=w<0?[]:[w];let q=make(id,w),z=i6cData(q);if(!z||!validQuestion(q)||q.world!==(id==='mixed'?-1:w))throw Error(JSON.stringify(q));let [a,b,c,d]=[z.a,z.b,z.c,z.d].map(x=>x[0]/x[1]),m=z.m,r=z.r[0]/z.r[1],v=id==='mixed'?({priority:a+b*c,brackets:(a+b)*c,left:a/b*c,leftadd:a-b+c,decimal:a-b*c,nested:a*(b-(c+d))})[m]:id==='fractionof'?a*b:id==='remain'?({left:(1-a)*(1-b),second:(1-a)*b,used:a+(1-a)*b})[m]:({'+':a+b,'−':a-b,'×':a*b,'÷':a/b})[m];if(Math.abs(r-v)>1e-8)return false;for(let l of ['es','en']){state.lang=l;if(/NaN|Infinity|>undefined</.test(workedHTML(q)+i6cPicture(q,true)))return false}coverage.add(id+':'+m)}return coverage.size===15})()"
  ],
  [
    "Jerarquía, orden de izquierda a derecha y paréntesis",
    "(()=>{state=fresh();let q=i6cQuestion(-1,'mixed','left','f',F(12),F(3),F(2)),p=i6cQuestion(-1,'mixed','priority','f',F(2),F(3,4),F(8)),b=i6cQuestion(-1,'mixed','brackets','f',F(2),F(3,4),F(8));return assess(q,{draft:'8'}).ok&&!assess(q,{draft:'2'}).ok&&i6cFeedback(q,{draft:'2'})[0].includes('izquierda')&&eq(p.answer,F(8))&&eq(b.answer,F(22))&&eq(i6cQuestion(-1,'mixed','nested','f',F(2),F(3),F(1,2),F(3,4)).answer,F(7,2))})()"
  ],
  [
    "Fracción de cantidad, unidad y cambio de referencia",
    "(()=>{state=fresh();let q=i6cQuestion(0,'fractionof','amount','f',F(24),F(3,8)),p=i6cQuestion(3,'fractionof','part','f',F(3,4),F(2,3)),a=i6cQuestion(2,'remain','left','f',F(1,3),F(1,2)),b=i6cQuestion(2,'remain','second','f',F(1,3),F(1,2)),c=i6cQuestion(2,'remain','used','f',F(1,3),F(1,2));return assess(q,{draft:'9 cm'}).ok&&assess(q,{draft:'9 m'}).invalid&&assess(p,{draft:'2/4'}).ok&&eq(a.answer,F(1,3))&&eq(b.answer,F(1,3))&&eq(c.answer,F(2,3))&&i6cPicture(a,true).includes('<svg')&&!i6cPicture(a,false)&&i6cPicture(a,false,true).includes('<svg')})()"
  ],
  [
    "Cuatro operaciones correctas y novedad entre elección y cálculo",
    "(()=>{state=fresh();for(let op of i6cOps){let a=F(6),b=F(3,4),q=i6cQuestion(1,'model',op,'f',a,b,F(1),F(1),1),r=i6cQuestion(1,'model',op,'f',a,b);if(!validQuestion(q)||q.choices.length!==4||!q.correct[0].includes(op)||!i6cSame('model',q.signature,r.signature))return false;record('model').practiced.push(q.signature);if(!seenInHistory(r)||!validState(state))return false}return true})()"
  ],
  [
    "Lecciones, ejemplos distintos, borrador e idioma",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let id of i6cIds){teaching(id);let l=state.lessons[id];if(!i6cData(l.example)||i6cSame(id,l.example.signature,l.item.q.signature)||!app.innerHTML.includes('Ahora tú'))return false;l.item.draft=l.item.q.type==='choice'?'1':'1/';let d=l.item.draft;state.lang='en';render();if(current().draft!==d||!app.innerHTML.includes('Your turn'))return false;state.lang='es';render()}return validState(state)})()"
  ],
  [
    "Dominio en dos rondas, tres y una, cierre de objetivo",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let round=0;round<2;round++){start(17,'auto');let s=state.work[state.active];if(s.items.length!==(round===0?3:1))return false;for(let j=0;j<s.items.length;j++){s.index=j;let x=current();x.draft=x.q.type==='choice'?String(x.q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(x.q.correct))):fs(x.q.answer);check();if(!x.ok||!validState(state))return false}s.index=s.items.length;render()}return mastered(17)&&validState(state)&&app.innerHTML.includes('Continuar al siguiente objetivo')&&app.innerHTML.includes('4/4 destrezas conseguidas')})()"
  ],
  [
    "Ayuda, repetición y partidas anteriores",
    "(()=>{state=fresh();let q=i6cQuestion(-1,'mixed','left','f',F(12),F(3),F(2)),x=item(q);Object.assign(x,{draft:'8',ok:true,attempts:1,hints:1,finished:true});evidence(x,'auto');let y=item(q);Object.assign(y,{draft:'8',ok:true,attempts:1,finished:true});evidence(y,'auto');if(record('mixed').auto.length||!y.seenBefore||mastered(17))return false;for(let id of i6cIds){let old={...family[id].gen(-1),id};old.signature=coreSig(old);if(!validQuestion(old)||pedagogyFor(old))return false;record(id).auto.push(old.signature);record(id).first=record(id).last=Date.now()}return mastered(17)&&validState(state)})()"
  ],
  [
    "Manipulación de respuesta y firma no válida",
    "(()=>{state=fresh();let q=i6cQuestion(-1,'mixed','left','f',F(12),F(3),F(2));return !validQuestion({...q,answer:F(99)})&&!validQuestion({...q,signature:q.signature+'x'})&&!i6cSpec('mixed','left','f',F(12),F(0),F(2),F(1),0)})()"
  ],
  [
    "Objetivo visible con cuatro destrezas",
    "(()=>{state=fresh();state.onboard=true;go('objective',17);return app.innerHTML.includes('0/4')&&app.innerHTML.includes('destrezas conseguidas')&&app.innerHTML.includes('Elegir la operación adecuada')})()"
  ]
];
cases.push(["Historial decimal válido y formato de signos", "(()=>{state=fresh();let q=i6cQuestion(-1,'mixed','decimal','d',F(25,10),F(4,10),F(-3));if(!validQuestion(q)||!assess(q,{draft:'3,7'}).ok)return false;record('mixed').practiced.push(q.signature);return i6cHistoryKey('mixed',q.signature)===q.signature&&seenInHistory(q)&&validState(state)})()"]);
cases.push(["I6c-R1 · Grabación completa y fragmentos, incluso en sesión guardada ES/EN","(()=>{state=fresh();let q=i6cQuestion(1,'model','÷','f',F(6),F(3,4),F(1),F(1),1),sig=q.signature;let old={...q,ask:B('Un fragmento de una canción dura 6 s. Cada fragmento dura 3/4 s.','A song clip lasts 6 s. Each clip lasts 3/4 s.')};if(!q.ask[0].startsWith('Una grabación musical dura 6 s.')||!q.ask[0].includes('Cada fragmento dura 3/4 s.')||!validQuestion(old)||displayAsk(old)!==q.ask[0])return false;state.lang='en';return q.ask[1].startsWith('A music recording lasts 6 s.')&&q.ask[1].includes('Each clip lasts 3/4 s.')&&displayAsk(old)===q.ask[1]&&q.signature===sig})()"]);
cases.push(["I6c-R2 · Cuatro etiquetas reales y estado de cada destreza ES/EN","(()=>{state=fresh();state.onboard=true;for(let lang of ['es','en']){state.lang=lang;go('objective',17);let list=app.innerHTML.match(/<ul class=\"small i5c-skills\">([\\s\\S]*?)<\\/ul>/)?.[1];if(!list||!i6cIds.every(id=>list.includes('○ '+tr(i6cNames[id]))))return false;}let q=i6cQuestion(-1,'mixed','left','f',F(12),F(3),F(2));record('mixed').auto.push(q.signature);go('objective',17);return app.innerHTML.includes('<li>✓ '+tr(i6cNames.mixed)+'</li>')&&app.innerHTML.includes('<li>○ '+tr(i6cNames.fractionof)+'</li>')})()"]);
cases.push(["I6c-R3 · Título general y título específico según la referencia ES/EN","(()=>{state=fresh();let a=i6cQuestion(0,'fractionof','amount','f',F(24),F(3,8)),b=i6cQuestion(3,'fractionof','part','f',F(3,4),F(2,3));if(titleOf('fractionof')!=='Fracción de una cantidad'||i6cTitle(a)!=='Fracción de una cantidad'||i6cTitle(b)!=='Fracción de una fracción')return false;state.lang='en';return i6cTitle(a)==='Fraction of an amount'&&i6cTitle(b)==='Fraction of a fraction'})()"]);
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
