const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(html){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 let document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},storage=new Map(),localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},Math)
}
const cases=[
  [
    "fresh",
    "state=fresh();validState(state)"
  ],
  [
    "math",
    "(()=>{state=fresh();let q=i5dQuestion(-1,'signsub','calc','ff',F(-1,2),F(-3,4));return validQuestion(q)&&eq(q.answer,F(1,4))&&assess(q,{draft:'0,25'}).ok&&workedHTML(q).includes('i2b-worked')})()"
  ],
  [
    "all modes",
    "(()=>{state=fresh();for(let id of ['signadd','signsub'])for(let m of ['calc','direction','rewrite','interpret','diagnose',...(id==='signsub'?['undo']:[])])for(let w=-1;w<12;w++){let q=i5dQuestion(w,id,m,'ff',F(-2),F(3));let n=q.type==='choice'?q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct)):-1;if(!validQuestion(q)||!pedagogyFor(q)||!assess(q,{draft:q.type==='choice'?String(n):fs(q.answer)}).ok)return false;for(let lang of ['es','en']){state.lang=lang;if(/undefined|NaN/.test(workedHTML(q)+i5dPicture(q,true)))return false}}return true})()"
  ],
  [
    "rounds",
    "(()=>{state=fresh();state.onboard=true;for(let t=0;t<2;t++){start(11,'auto');let s=state.work[state.active];if(s.items.length!==3)return false;for(let j=0;j<3;j++){s.index=j;let x=current();x.draft=x.q.type==='choice'?String(x.q.choices.findIndex(c=>c[0]===x.q.correct[0])):fs(x.q.answer);check();if(!x.ok)return false}s.index=3}return i5dGoal().total===6&&mastered(11)&&validState(state)})()"
  ],
  [
    "explore",
    "(()=>{state=fresh();state.onboard=true;startExplore(11);let s=state.work[state.active];return s.items.length===5&&validState(state)&&s.items.every(x=>validQuestion(x.q))})()"
  ],
  [
    "lesson",
    "(()=>{state=fresh();state.onboard=true;teaching('signadd');return validState(state)&&app.innerHTML.includes('i5d-lab')&&app.innerHTML.includes('Ahora tú')})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));

const extra=[
  [
    "Oráculo independiente para el banco completo",
    "(()=>{state=fresh();let sizes=[],coverage=new Set();for(let id of ['signadd','signsub']){let rows=i5dBank(id);sizes.push(rows.length);for(let z of rows){let q=i5dQuestion(-1,id,z.m,z.fmt,z.a,z.b),[a,b]=[z.a,z.b],plus=id==='signadd',n=a[0]*b[1]+(plus?1:-1)*b[0]*a[1],d=a[1]*b[1];if(!validQuestion(q)||!validItem(item(q)))throw Error(JSON.stringify(z));if(q.type==='num'){let answer=z.m==='rewrite'?[-b[0],b[1]]:[n,d];if(q.answer[0]*answer[1]!==answer[0]*q.answer[1])throw Error('oracle '+JSON.stringify(z));if(!assess(q,{draft:fs(q.answer)}).ok)throw Error('assess')}else if(z.m==='direction'&&q.correct[0]!==['Izquierda','Sin cambio','Derecha'][1+Math.sign((plus?1:-1)*b[0])])return false;else if(z.m==='interpret'&&q.correct[0]!==['Negativa','Cero','Positiva'][1+Math.sign(n)])return false;coverage.add(id+':'+Math.sign(b[0]));coverage.add('result:'+Math.sign(n));coverage.add('fmt:'+z.fmt)}}return sizes.every(n=>n>5000)&&coverage.size>=12})()"
  ],
  [
    "Identidad por datos exactos: idioma, tema, notación y modalidades",
    "(()=>{state=fresh();let a=i5dQuestion(-1,'signadd','calc','ff',F(-3,2),F(1,2)),b=i5dQuestion(4,'signadd','calc','dd',F(-3,2),F(1,2)),c=i5dQuestion(2,'signadd','direction','ff',F(-3,2),F(1,2));record('signadd').practiced.push(a.signature);return a.signature===b.signature&&seenInHistory(b)&&seenInHistory(c)&&i5dSame('signadd',a.signature,c.signature)&&i5dHistoryKey('signadd',JSON.stringify(['math2','signadd','num',['+',F(-3,2),F(1,2)]]))===a.signature})()"
  ],
  [
    "Cuatro reglas, cero y equivalencia no tautológica",
    "(()=>{state=fresh();for(let id of ['signadd','signsub'])for(let b of [-3,0,3]){let q=i5dQuestion(-1,id,'calc','ff',F(-2),F(b));if(!eq(q.answer,F(-2+(id==='signadd'?b:-b))))return false;let r=i5dQuestion(-1,id,'rewrite','ff',F(-2),F(b));if(!eq(r.answer,F(-b)))return false}return true})()"
  ],
  [
    "Formato y unidades: no consumir intento matemático",
    "(()=>{state=fresh();state.onboard=true;start(11,'practice','signsub');let s=state.work[state.active];let q=i5dQuestion(0,'signsub','calc','dd',F(-1,2),F(-3,4));s.items=[item(q)];let x=current();x.draft='0,25 m';check();if(x.attempts!==0||!x.format)return false;x.draft='1/4 cm';check();return x.ok&&x.attempts===1&&validState(state)})()"
  ],
  [
    "Laboratorio: seis combinaciones, predicción, reinicio y borrador",
    "(()=>{state=fresh();state.onboard=true;teaching('signadd');let x=current(),key=x.q.signature;x.draft='1/';for(let op=0;op<2;op++)for(let b=0;b<3;b++){i5dLabAction('i5d-a',-2);i5dLabAction('i5d-op',op);i5dLabAction('i5d-b',b);if(state.signLab.reveal||state.signLab.guess!==null)return false;i5dLabAction('i5d-guess',Math.sign((op?-1:1)*[-3,0,3][b]));i5dLabAction('i5d-reveal');if(!state.signLab.reveal||!i5dLabHTML().includes('¡Predicción correcta!'))return false}return current().draft==='1/'&&current().q.signature===key&&validState(state)&&migrateSave(JSON.parse(JSON.stringify(state))).signLab.reveal})()"
  ],
  [
    "Migración: objetivo antiguo y sesión 13 sin atribuir nuevas destrezas",
    "(()=>{state=fresh();state.onboard=true;for(let id of ['signadd','signsub']){let r=record(id);r.auto.push(JSON.stringify(['math2',id,'num',[id==='signadd'?'+':'−',F(2),F(-1)]]));r.practiced.push(...r.auto);r.first=r.last=Date.now()}record('signadd').auto.push(JSON.stringify(['math2','signadd','num',['+',F(3),F(-1)]]));startExplore(13);current().draft='7/';let old=JSON.parse(JSON.stringify(state));delete old.signMasteryV;delete old.signLegacyMastered;state=migrateSave(old);if(!mastered(11)||i5dGoal().total!==0)return false;startExplore(11);return state.active==='explore:13'&&current().draft==='7/'&&validState(state)})()"
  ],
  [
    "Investigación: un identificador histórico y sin duplicación del logro",
    "(()=>{state=fresh();state.onboard=true;state.explored=[13];startExplore(11);let s=state.work[state.active];for(let j=0;j<s.items.length;j++){s.index=j;let x=current();x.draft=fs(x.q.answer);check();if(!x.ok)return false}s.index=s.items.length;summary(s,'explore:11');return state.explored.length===1&&state.explored[0]===13&&Object.keys(exploreMeta).length===6&&validState(state)&&app.innerHTML.includes('Investigación completada')})()"
  ],
  [
    "Cambio de temática: conserva destreza de una pregunta sin empezar",
    "(()=>{state=fresh();state.onboard=true;state.prefs=[4];start(11,'auto');let x=current(),z=i5dData(x.q);state.prefs=[7];let y=replacementItem(x);return y.q.world===7&&i5dData(y.q).skill===z.skill&&i5dData(y.q).m===z.m&&validQuestion(y.q)})()"
  ],
  [
    "No atribuir dominio con pistas ni con ejercicio ya visto",
    "(()=>{state=fresh();state.onboard=true;let q=i5dQuestion(-1,'signadd','calc','ff',F(-2),F(5)),x=item(q);x.draft=fs(q.answer);x.ok=true;x.finished=true;x.attempts=1;x.hints=1;evidence(x,'auto');if(record(q.id).auto.length)return false;let y=item(i5dQuestion(5,'signadd','direction','ff',F(-2),F(5)));y.draft='2';y.ok=true;y.finished=true;y.attempts=1;evidence(y,'auto');return !record(q.id).auto.length&&y.seenBefore})()"
  ],
  [
    "Validación de respuestas y datos manipulados",
    "(()=>{state=fresh();let q=i5dQuestion(-1,'signsub','calc','ff',F(-1,2),F(-3,4));let bad={...q,answer:F(5)};let q2={...q,mathData:['i5d','calc','ff',F(3),F(5)]};let c=i5dQuestion(-1,'signadd','direction','ff',F(3),F(-1));return !validQuestion(bad)&&!validQuestion(q2)&&!validQuestion({...c,correct:c.choices[2]})&&!i5dValidLab({a:5,b:1,op:0,guess:null,reveal:false})})()"
  ],
  [
    "Recta antes y después; desafío no adelanta resultado",
    "(()=>{state=fresh();let q=i5dQuestion(-1,'signsub','calc','ff',F(-2),F(-3)),x=item(q);if(questionHTML(q,x,'auto').includes('i5a-picture')||i5dPicture(q,false).includes('Final:'))return false;return i5dPicture(q,true).includes('Final:')&&i5dPicture(q,true).includes('Cambio aplicado:')&&questionHTML(q,x,'explore').includes('i5a-picture')})()"
  ]
];
for(const [name,code] of extra)test(name,()=>assert.equal(boot(html)(code),true));
