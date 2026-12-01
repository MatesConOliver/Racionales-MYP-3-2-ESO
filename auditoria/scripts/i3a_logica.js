// node --test auditoria/scripts/i3a_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}});
}
const cases=[
  [
    "Árboles: banco exhaustivo por tamaños, restricción y mundos",
    "(()=>{let total=0,keys=new Set();for(let w=-1;w<12;w++)for(let a=2;a<=4;a++)for(let b=2;b<=3;b++)for(let c=2;c<=4;c++)for(let blocked=0;blocked<=(a>=3?2:1);blocked++){let q=countTreeQ(w,blocked>0,a,b,c,blocked);q.id=blocked?'restrict':'tree';q.signature=coreSig(q);let d=countData(q);if(!d||!validQuestion(q)||val(q.answer)!==(a*b-blocked)*c||q.visual.names.some((row,i)=>row.length!==[a,b,c][i]))throw Error(JSON.stringify(q));keys.add(q.signature);total++;}return total===624&&keys.size===48})()"
  ],
  [
    "Firmas históricas y ausencia de novedad por contexto",
    "(()=>{let q=countTreeQ(-1,false,3,2,2);q.id='tree';q.signature=coreSig(q);let old=JSON.stringify(['math2','tree','num',[3,2,2,false]]);if(q.signature!==old)return false;let e=countTreeQ(7,false,3,2,2);e.id='tree';return coreSig(e)===old})()"
  ],
  [
    "Práctica exige completar ramas, conserva borradores y no concede dominio",
    "(()=>{state=fresh();state.onboard=true;start(0,'practice','tree');let q=countTreeQ(-1,false,3,2,2);q.id='tree';q.signature=coreSig(q);state.work[state.active].items[0]=item(q);render();let x=current();x.draft='12';check();if(x.attempts||!app.innerHTML.includes('Completa las ramas que faltan antes'))throw Error('missing');x.treeFill=['0','1'];check();if(x.finished||x.attempts!==1)throw Error('wrong');x.treeFill=['1','1'];x.organizer='2 × 2 × 3';check();return x.ok&&x.finished&&x.attempts===2&&record('tree').auto.length===0&&validState(state)})()"
  ],
  [
    "Desafío sin árbol resuelto, organizador no penaliza",
    "(()=>{state=fresh();state.onboard=true;start(0,'auto');let q=countTreeQ(-1,true,3,2,2,2);q.id='restrict';q.signature=coreSig(q);state.work[state.active].items[0]=item(q);render();let x=current();if(app.innerHTML.includes('class=\"choice-tree\"')||app.innerHTML.includes('data-count-gap'))throw Error('revealed');x.organizer='2+2+4';x.draft='8';check();return x.ok&&record('restrict').auto.length===1&&x.hints===0&&validState(state)})()"
  ],
  [
    "Elección de método: 4 estructuras y respuestas justificadas",
    "(()=>{let keys=new Set();for(let w=-1;w<12;w++)for(let k=0;k<4;k++){let q=methodQ(w,k,3,2,4);q.id='method';q.signature=coreSig(q);if(!validQuestion(q)||!countData(q)||!assess(q,{draft:String(q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct)))}).ok)throw Error(JSON.stringify(q));keys.add(q.signature)}return keys.size===4})()"
  ],
  [
    "Microlección independiente, feedback y ayudas ES/EN",
    "(()=>{state=fresh();state.onboard=true;teaching('restrict');let l=state.lessons.restrict;let q=countTreeQ(-1,true,3,2,2,2);q.id='restrict';q.signature=coreSig(q);l.item=item(q);render();let x=current();if(l.example.signature===q.signature||!app.innerHTML.includes('Observa un ejemplo'))throw Error('example');x.treeFill=['1','1'];x.draft='12';check();if(!app.innerHTML.includes('incompatibles'))throw Error('feedback');giveHint();giveHint();state.lang='en';render();if(!app.innerHTML.includes('Find the intermediate step'))throw Error('hint');giveHint();return x.finished&&!x.ok&&validState(state)})()"
  ],
  [
    "96 estructuras de método en 13 mundos, ejemplo de contraste",
    "(()=>{let keys=new Set(),total=0;for(let w=-1;w<12;w++)for(let k=0;k<4;k++)for(let a=2;a<=5;a++)for(let b=2;b<=4;b++)for(let c=2;c<=(k===0||k===2?2:4);c++){let q=methodQ(w,k,a,b,c);q.id='method';q.signature=coreSig(q);if(!validQuestion(q)||q.choices.length!==3||!q.choices.some(c=>JSON.stringify(c)===JSON.stringify(q.correct)))throw Error('method');let e=countExample(q);if(!validQuestion(e)||countData(e).k===k)throw Error('example');keys.add(q.signature);total++}return keys.size===96&&total===1248})()"
  ],
  [
    "Ramas variables, nunca prohibidas, sin cambiar firmas ni borradores anteriores",
    "(()=>{let pos=new Set();for(let a=2;a<=4;a++)for(let b=2;b<=3;b++)for(let c=2;c<=4;c++)for(let blocked=0;blocked<=(a>=3?2:1);blocked++){let q=countTreeQ(-1,blocked>0,a,b,c,blocked);q.id=blocked?'restrict':'tree';q.signature=coreSig(q);if(!validQuestion(q))throw Error('schema');let gaps=countGaps(q);if(gaps.some(g=>g.i<blocked&&g.j===0))throw Error('blocked');pos.add(gaps[0].j);delete q.gapLayout;if(countGaps(q).some(g=>g.j!==b-1)||!validQuestion(q)||coreSig(q)!==q.signature)throw Error('old layout')}return pos.size===3})()"
  ],
  [
    "Ejemplo visual plegable, tabla de parejas y ausencia de solución previa en Desafío",
    "(()=>{state=fresh();state.onboard=true;teaching('method');let l=state.lessons.method,q=methodQ(-1,2,3,4,2);q.id='method';q.signature=coreSig(q);l.item=item(q);let e=methodQ(-1,0,2,3,2);e.id='method';e.signature=coreSig(e);l.example=e;render();let h=app.innerHTML;if(!h.includes('i3-example\" open')||!h.includes('i3-method-table')||(h.match(/<td aria-label=/g)||[]).length!==6)return false;current().draft=String(q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct)));check();if(app.innerHTML.includes('i3-example\" open'))return false;start(0,'auto');state.work[state.active].items[0]=item(e);render();return !app.innerHTML.includes('i3-method-table')&&validState(state)})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
