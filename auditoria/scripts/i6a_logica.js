const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(html){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 let document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},storage=new Map(),localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},Math)
}



const cases=[
  [
    "Generadores: tres familias, temas, cálculo por productos cruzados y traducción",
    "(()=>{state=fresh();let coverage=new Set();for(let id of i6aIds)for(let w=-1;w<12;w++)for(let j=0;j<60;j++){state.plain=w<0;state.prefs=w<0?[]:[w];let q=make(id,w),z=i6aData(q);if(!z||!validQuestion(q)||q.world!==(id==='effect'&&z.b[0]>=0?w:-1))throw Error(JSON.stringify(q));let N=z.factors.reduce((a,b)=>a*b[0],1),D=z.factors.reduce((a,b)=>a*b[1],1);if(N*z.answer[1]!==D*z.answer[0])throw Error('arithmetic');let cmp=id==='effect'?Math.sign(N*z.a[1]-D*z.a[0]):Math.sign(N);if(z.index!==cmp+1)throw Error('comparison');let draft=q.type==='choice'?String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct))):fs(q.answer);if(!assess(q,{draft}).ok)throw Error('assessment');for(let l of ['es','en']){state.lang=l;if(/undefined|NaN|Infinity/.test(q.ask.join(' ')+workedHTML(q)+i6aPicture(q,true)))throw Error('render')}coverage.add(id+':'+z.fmt+':'+z.k);coverage.add(id+':'+z.index);if(id==='effect')coverage.add('factor:'+fs(z.b));}return ['multiply:f:2','multiply:f:3','multiply:d:2','multiply:d:3','signmul:0','signmul:1','signmul:2','signmul:f:3','effect:0','effect:1','effect:2','factor:0','factor:1/2','factor:1','factor:3/2','factor:-1/2'].every(k=>coverage.has(k))})()"
  ],
  [
    "Simplificación cruzada y fracciones equivalentes",
    "(()=>{state=fresh();let q=i6aQuestion(-1,'multiply','f',F(6,7),F(14,9)),z=i6aData(q),x=i6aCross(z);return eq(z.answer,F(4,3))&&x.steps.length===2&&JSON.stringify(x.n)==='[2,2]'&&JSON.stringify(x.d)==='[1,3]'&&assess(q,{draft:'8/6'}).ok&&assess(q,{draft:'-4/-3'}).ok&&workedHTML(q).includes('numerador 6')&&!assess(q,{draft:'4/0'}).ok})()"
  ],
  [
    "Decimales: coma, punto, signo, ceros iniciales y fracciones",
    "(()=>{state=fresh();let q=i6aQuestion(-1,'multiply','d',F(12,10),F(35,100)),r=i6aQuestion(-1,'multiply','d',F(-5,100),F(2,10));return ['0,42','0.420','21/50'].every(draft=>assess(q,{draft}).ok)&&eq(r.answer,F(-1,100))&&workedHTML(q).includes('0,420')&&workedHTML(r).includes('−0,010')&&i6aFeedback(r,{draft:'-0,1'})[0].includes('coma')&&i6aFeedback(r,{draft:'0,01'})[0].includes('signo')})()"
  ],
  [
    "Efecto: cero, unidad, reducción, ampliación y factor negativo",
    "(()=>{state=fresh();for(let b of [F(0),F(1,2),F(1),F(3,2),F(-2)]){let q=i6aQuestion(0,'effect','f',F(8),b),z=i6aData(q);if(z.index!==i5bCmp(b,F(1))+1||!validQuestion(q)||i6aPicture(q,false)!==''||!!i6aPicture(q,true)!==(b[0]>=0)||q.world!==(b[0]>=0?0:-1))return false}return true})()"
  ],
  [
    "Signos: 27 ternas incluyendo el cero y las tres cantidades de negativos",
    "(()=>{state=fresh();for(let a of [-2,0,2])for(let b of [-3,0,3])for(let c of [-4,0,4]){let q=i6aQuestion(-1,'signmul','f',F(a),F(b),F(c),3),z=i6aData(q);if(z.index!==Math.sign(a*b*c)+1||!validQuestion(q))return false}return true})()"
  ],
  [
    "Novedad histórica, conmutatividad y cambio de tema/formato",
    "(()=>{state=fresh();let a=F(3,2),b=F(2,5),q=i6aQuestion(-1,'multiply','d',a,b),r=i6aQuestion(-1,'multiply','f',b,a),old=JSON.stringify(['math2','multiply','num',['×',b,a]]);record('multiply').practiced.push(old);let e=i6aQuestion(0,'effect','f',a,b),t=i6aQuestion(3,'effect','f',a,b);return q.signature===r.signature&&seenInHistory(q)&&e.signature===t.signature&&i6aHistoryKey('effect',JSON.stringify(['math2','effect','num',[a,b]]))===e.signature&&i6aReserved('effect').length===5&&seenInHistory(i6aQuestion(-1,'effect','f',F(6),F(1,2)))})()"
  ],
  [
    "Explorador: no revela antes de predecir, conserva elección y reinicia al cambiar factor",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;teaching('effect');let x=current(),before=x.q.signature;x.draft='1';if(i6aLabHTML().includes('Resultado:')||i6aLabHTML().includes('&lt;math'))return false;i6aLabAction('i6a-factor',3);i6aLabAction('i6a-guess',1);i6aLabAction('i6a-reveal',0);if(!state.productLab.reveal||!i6aLabHTML().includes('Resultado: 9 cm')||current().draft!=='1'||current().q.signature!==before)return false;state=migrateSave(JSON.parse(JSON.stringify(state)));if(!state.productLab.reveal||!validState(state))return false;i6aLabAction('i6a-factor',0);return !state.productLab.reveal&&state.productLab.guess===null&&!i6aLabHTML().includes('Resultado:')&&validState(state)})()"
  ],
  [
    "Dominio: ronda de tres, solo pendientes, avance y progreso anterior",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;start(15,'auto');let s=state.work[state.active];if(s.items.length!==3)return false;let x=current();x.draft=fs(x.q.answer);check();if(!x.ok||goalDetails(15).total!==1)return false;s.index=3;start(15,'auto');s=state.work[state.active];if(s.items.length!==2||s.items.some(x=>x.q.id==='multiply'))return false;for(let j=0;j<2;j++){s.index=j;let x=current();x.draft=String(x.q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(x.q.correct)));check();if(!x.ok)return false}s.index=2;render();return mastered(15)&&validState(state)&&app.innerHTML.includes('Continuar al siguiente objetivo')})()"
  ],
  [
    "Microlecciones independientes, guardado de borrador y traducción",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let id of i6aIds){teaching(id);let l=state.lessons[id];if(!i6aData(l.example)||l.example.signature===l.item.q.signature||!app.innerHTML.includes('Ahora tú'))return false;l.item.draft=l.item.q.type==='choice'?'1':'1/';let d=l.item.draft;state.lang='en';render();if(current().draft!==d||!app.innerHTML.includes('Your turn'))return false;state.lang='es';render()}return validState(state)})()"
  ],
  [
    "Partidas históricas válidas y rechazo de manipulación",
    "(()=>{state=fresh();for(let id of i6aIds){let q={...family[id].gen(-1),id};q.signature=coreSig(q);if(!validQuestion(q)||pedagogyFor(q))return false;record(id).auto.push(q.signature);record(id).first=record(id).last=Date.now()}if(!mastered(15)||!validState(state))return false;let q=i6aQuestion(-1,'multiply','f',F(6,7),F(14,9));if(validQuestion({...q,answer:F(99)}))return false;let z=i6aQuestion(-1,'signmul','f',F(0),F(-1));if(validQuestion({...z,correct:z.choices.find(v=>JSON.stringify(v)!==JSON.stringify(z.correct))}))return false;state.productLab={factor:9,guess:null,reveal:false};return !validState(state)})()"
  ],
  [
    "Ayuda, error anterior y pregunta repetida no dan dominio",
    "(()=>{state=fresh();let q=i6aQuestion(-1,'multiply','f',F(6,7),F(14,9)),x=item(q);Object.assign(x,{draft:'4/3',ok:true,attempts:1,hints:1,finished:true});evidence(x,'auto');let y=item(q);Object.assign(y,{draft:'4/3',ok:true,attempts:1,finished:true});evidence(y,'auto');return !record('multiply').auto.length&&y.seenBefore&&!mastered(15)})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
