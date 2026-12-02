const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(html){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 let document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},storage=new Map(),localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},Math)
}


const cases=[
  [
    "Generadores: seis familias, 13 modos, exactitud y variedad",
    "(()=>{state=fresh();let coverage=new Set();for(let id of i5fIds)for(let w=-1;w<12;w++){state.plain=w<0;state.prefs=w<0?[]:[w];for(let j=0;j<35;j++){let q=make(id,w),z=i5fData(q);if(!z||!validQuestion(q)||q.world!==(['balance','missing'].includes(id)?w:-1))throw Error(JSON.stringify(q));let [a,b,c]=[z.a,z.b,z.c].map(v=>v[0]/v[1]),r=z.answer[0]/z.answer[1],n=id==='brackets'?[a-(b+c),a-(b-c),a+(b+c),a+(b-c),a-(b+(c-1)),a+(b-(c+1))][z.k]:id==='strategy'?a+b+c:id==='erroradd'?z.k===3?a-b:a+b:id==='balance'?a+b:id==='missing'?z.m==='initial'?a:b:z.k===1?a+b:a-b;if(Math.abs(r-n)>1e-10)throw Error('wrong arithmetic '+JSON.stringify(z));let draft=q.type==='choice'?String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct))):fs(q.answer);if(!assess(q,{draft}).ok)throw Error('wrong assessment');coverage.add(id+':'+z.m+':'+z.k);coverage.add(id+':'+z.fmt);if(['balance','missing'].includes(id)){coverage.add(id+':change:'+Math.sign(z.b[0]));coverage.add(id+':final:'+Math.sign(z.final[0]))}if(id==='strategy')coverage.add('pair:'+z.pair);if(id==='estimate'){coverage.add('ref:'+fs(z.c));coverage.add('cmp:'+z.compare)}for(let l of ['es','en']){state.lang=l;if(/undefined|NaN|Infinity/.test(q.ask.join(' ')+workedHTML(q)+i5fPicture(q,true)))throw Error('bad text')}}}let required=[...Array.from({length:6},(_,k)=>'brackets:calc:'+k),...Array.from({length:4},(_,k)=>'erroradd:detect:'+k),...Array.from({length:4},(_,k)=>'erroradd:correct:'+k),'strategy:pair:0','strategy:calc:0','pair:0','pair:1','pair:2','missing:initial:0','missing:change:0','estimate:compare:-1','estimate:compare:1','ref:0','ref:1/2','ref:1','cmp:-1','cmp:0','cmp:1','balance:change:-1','balance:change:0','balance:change:1','balance:final:-1','balance:final:0','balance:final:1','brackets:d','strategy:d','balance:d'];if(!required.every(k=>coverage.has(k)))throw Error('missing '+required.filter(k=>!coverage.has(k)));return true})()"
  ],
  [
    "Paréntesis: seis estructuras, enteros, negativos, decimal y anidación",
    "(()=>{state=fresh();let a=F(5),b=F(3),c=F(2),expect=[0,4,10,6,1,5];for(let k=0;k<6;k++){let q=i5fQuestion(-1,'brackets','calc','f',a,b,c,k);if(!eq(q.answer,F(expect[k]))||!workedHTML(q).includes('i2b-worked'))return false}let q=i5fQuestion(-1,'brackets','calc','d',F(23,10),F(-45,100),F(1,2),1);return eq(q.answer,F(325,100))&&assess(q,{draft:'3,25'}).ok&&assess(q,{draft:'13/4'}).ok})()"
  ],
  [
    "Estrategia: tres posiciones, cancelación, entero y resultado equivalente",
    "(()=>{state=fresh();let v=[F(3,8),F(2,3),F(5,8)],q=i5fQuestion(-1,'strategy','pair','f',...v),z=i5fData(q),p=i5fQuestion(-1,'strategy','calc','f',v[2],v[0],v[1]);return z.pair===1&&q.signature===p.signature&&eq(p.answer,F(5,3))&&assess(p,{draft:'10/6'}).ok&&i5fData(i5fQuestion(-1,'strategy','pair','f',F(1,3),F(-1,3),F(2,5))).pair===0})()"
  ],
  [
    "Diagnóstico: cuatro errores plausibles, forma original y corrección",
    "(()=>{state=fresh();for(let k=0;k<4;k++){let a=F(2,3),b=F(k>=2?-1:1,4),q=i5fQuestion(-1,'erroradd','detect','f',a,b,F(0),k),r=i5fQuestion(-1,'erroradd','correct','f',a,b,F(0),k),z=i5fData(q);if(!validQuestion(q)||!validQuestion(r)||q.signature!==r.signature||eq(z.wrong,z.answer)||!assess(r,{draft:fs(r.answer)}).ok||assess(r,{draft:fs(z.wrong)}).ok)return false}let q=i5fQuestion(-1,'erroradd','detect','f',F(1,2),F(1,4),F(0),0);return q.ask[0].includes('2/6')})()"
  ],
  [
    "Cambios: tres incógnitas, signos, unidad, esquema sin respuesta",
    "(()=>{state=fresh();let a=F(-2),b=F(5),f=i5fQuestion(8,'balance','final','f',a,b),i=i5fQuestion(8,'missing','initial','f',a,b),c=i5fQuestion(8,'missing','change','f',a,b);return eq(f.answer,F(3))&&eq(i.answer,a)&&eq(c.answer,b)&&assess(c,{draft:'5 °C'}).ok&&assess(c,{draft:'5 m'}).invalid&&i5fPicture(i,false).includes('?')&&!i5fPicture(i,false).includes('−2')&&i5fPicture(i,true).includes('−2')&&i5fPicture(c,true).includes('+5')&&eq(i5fQuestion(-1,'balance','final','f',F(-3),F(1)).answer,F(-2))&&eq(i5fQuestion(-1,'missing','change','f',F(0),F(0)).answer,F(0))})()"
  ],
  [
    "Estimación: referencias 0, mitad, unidad, tres opciones y resta",
    "(()=>{state=fresh();for(let ref of [F(0),F(1,2),F(1)])for(let k of [-1,1])for(let sign of [-1,0,1]){let a=F(1,4),b=mul(add(sub(ref,a),F(sign,8)),F(k)),q=i5fQuestion(-1,'estimate','compare','f',a,b,ref,k),z=i5fData(q);if(z.compare!==sign||q.choices.length!==3||!validQuestion(q))return false;if(k===-1&&!i5fHints(q)[1].text[0].includes('opuesto'))return false}return true})()"
  ],
  [
    "Novedad histórica: misma matemática en tema, formato y modalidad",
    "(()=>{state=fresh();let a=F(1,2),b=F(1,4),q=i5fQuestion(0,'balance','final','d',a,b),p=i5fQuestion(8,'balance','final','f',a,b),old=JSON.stringify(['math2','balance','num',[a,b]]);record('balance').practiced.push(old);let m=i5fQuestion(-1,'missing','change','f',a,b),legacy=JSON.stringify(['math2','missing','num',[a,add(a,b)]]);return q.signature===p.signature&&i5fHistoryKey('balance',old)===q.signature&&seenInHistory(q)&&i5fHistoryKey('missing',legacy)===m.signature&&i5fHistoryKey('brackets',JSON.stringify(['math2','brackets','num',[a,b,F(1)]]))===i5fQuestion(-1,'brackets','calc','f',a,b,F(1),0).signature})()"
  ],
  [
    "Desafío: tres destrezas por objetivo, solo pendientes y avance",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let i of [13,14]){start(i,'auto');let s=state.work[state.active];if(s.items.length!==3)return false;for(let j=0;j<3;j++){s.index=j;let x=current();x.draft=x.q.type==='choice'?String(x.q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(x.q.correct))):fs(x.q.answer);check();if(!x.ok||x.hints||i5fGoal(i).total!==j+1)return false}if(!mastered(i))return false;s.index=3;render();if(!app.innerHTML.includes('Continuar al siguiente objetivo'))return false}return validState(state)})()"
  ],
  [
    "Ayuda, error previo y repaso no conceden evidencia autónoma repetida",
    "(()=>{state=fresh();let q=i5fQuestion(-1,'brackets','calc','f',F(5),F(3),F(2),1),x=item(q);Object.assign(x,{draft:'4',ok:true,attempts:1,hints:1,finished:true});evidence(x,'auto');let y=item(q);Object.assign(y,{draft:'4',ok:true,attempts:1,finished:true});evidence(y,'auto');return !record('brackets').auto.length&&y.seenBefore&&!mastered(13)})()"
  ],
  [
    "Microlecciones breves, ejemplos distintos y borrador conservado",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let id of i5fIds){teaching(id);let l=state.lessons[id],q=l.item.q;if(!i5fData(l.example)||l.example.signature===q.signature||!app.innerHTML.includes('Ahora tú')||app.innerHTML.includes('La misma cantidad, más partes'))return false;l.item.draft=q.type==='choice'?'1':'1/';let d=l.item.draft;state.lang='en';render();if(current().draft!==d||!app.innerHTML.includes('Your turn'))return false;state.lang='es';render()}return validState(state)})()"
  ],
  [
    "Compatibilidad histórica y rechazo de datos alterados",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let id of i5fIds){let q={...family[id].gen(-1),id};q.signature=coreSig(q);if(!validQuestion(q)||pedagogyFor(q))return false;let r=record(id);r.auto.push(q.signature);r.first=r.last=Date.now()}if(!mastered(13)||!mastered(14)||!validState(state))return false;let q=i5fQuestion(-1,'missing','initial','f',F(-2),F(5));if(validQuestion({...q,answer:F(99)}))return false;let c=i5fQuestion(-1,'estimate','compare','f',F(1,2),F(1,2),F(1),1);if(validQuestion({...c,correct:c.choices.find(v=>JSON.stringify(v)!==JSON.stringify(c.correct))}))return false;start(14,'practice','missing');let x=current();x.draft='1/';let sig=x.q.signature;state=migrateSave(JSON.parse(JSON.stringify(state)));return current().draft==='1/'&&current().q.signature===sig&&validState(state)})()"
  ]
];
cases.push(...[
  [
    "Estimación con referencias sencillas y reflexión opcional plegada",
    "(()=>{state=fresh();let q=i5fQuestion(-1,'estimate','compare','f',F(7,8),F(5,6),F(1),1),x=item(q);x.finished=true;x.ok=true;x.draft=String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct)));return workedHTML(q).includes('Los dos sumandos son mayores')&&reasonHTML(x).includes('Explica tu estrategia')&&!reasonHTML(x).includes(' open')&&i5fWorked(i5fQuestion(-1,'balance','final','f',F(-3),F(1))).conclusion[0].includes('ha aumentado')})()"
  ],
  [
    "Oráculo entero independiente: productos cruzados de seis estructuras",
    "(()=>{state=fresh();for(let n=0;n<200;n++)for(let id of i5fIds){let q=make(id,-1),z=i5fData(q),d=z.a[1]*z.b[1]*z.c[1],a=z.a[0]*(d/z.a[1]),b=z.b[0]*(d/z.b[1]),c=z.c[0]*(d/z.c[1]);let expected=id==='brackets'?[a-b-c,a-b+c,a+b+c,a+b-c,a-b-c+d,a+b-c-d][z.k]:id==='strategy'?a+b+c:id==='erroradd'?z.k===3?a-b:a+b:id==='balance'?a+b:id==='missing'?z.m==='initial'?a:b:z.k===1?a+b:a-b;if(z.answer[0]*d!==expected*z.answer[1])return false;if(id==='estimate'&&Math.sign(expected-c)!==z.compare)return false}return true})()"
  ]
]);
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
