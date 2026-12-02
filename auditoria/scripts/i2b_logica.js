// node --test auditoria/scripts/i2b_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}});
}
const cases=[
  [
    "90 variantes, solución y ayudas",
    "(()=>{let count=0;for(let d=2;d<=6;d++)for(let n=1;n<d;n++)for(let k=2;k<=4;k++)for(let top of [true,false]){let q=explicitEquiv(n,d,k,top),z=equivData(q);if(!validQuestion(q)||!z||q.answer[0]!==k*(top?n:d)||!assess(q,{draft:String(k*(top?n:d))}).ok||!pedagogyFor(q)||equivHints(q).length!==2||equivWorked(q).formula!==n+'/'+d+' = '+n*k+'/'+d*k)throw Error(JSON.stringify(q));count++}return count===90})()"
  ],
  [
    "Ejemplo independiente y reserva de ambas incógnitas",
    "(()=>{state=fresh();state.onboard=true;teaching('equiv');let l=state.lessons.equiv;l.item=item(explicitEquiv(2,3,2,true));l.example=explicitEquiv(2,3,2,false);render();let z=equivData(l.example);return !sameEquivData(l.item.q,l.example)&&avoidFor('equiv').includes(explicitEquiv(z.n,z.d,z.k,!z.top).signature)&&app.innerHTML.includes('Observa un ejemplo')&&!app.innerHTML.includes('data-act=\"hint\"')&&!app.innerHTML.includes('data-mode=\"auto\"')&&validState(state)})()"
  ],
  [
    "Feedback ES/EN y ambigüedad",
    "(()=>{let q=explicitEquiv(3,5,4,true);state.lang='es';let a=tr(equivFeedback(q,{draft:'18',ok:false}));state.lang='en';let b=tr(equivFeedback(q,{draft:'18',ok:false}));let c=tr(equivFeedback(explicitEquiv(2,3,2,true),{draft:'2',ok:false}));return a.includes('sumado')&&b.includes('added')&&c.includes('Look at how')})()"
  ],
  [
    "Microlección: error, dos pistas, solución y nueva variante",
    "(()=>{state=fresh();state.onboard=true;teaching('equiv');let l=state.lessons.equiv;l.item=item(explicitEquiv(3,5,4,true));render();current().draft='18';check();if(current().finished||current().attempts!==1||!app.innerHTML.includes('sumado'))throw Error('error');giveHint();if(current().hints!==1||!app.innerHTML.includes('Recuerda la idea'))throw Error('first');giveHint();if(current().hints!==2||!app.innerHTML.includes('Encuentra el paso intermedio'))throw Error('second');giveHint();let old=current().q.signature;if(!current().finished||current().ok||l.done||record('equiv').auto.length||!app.innerHTML.includes('i2b-worked'))throw Error('solution');retryLesson();return current().q.signature!==old&&!current().finished&&current().hints===0&&l.retiredExamples.includes(old)&&validState(state)})()"
  ],
  [
    "Desafío autónomo, asistido y refuerzo",
    "(()=>{state=fresh();state.onboard=true;start(6,'auto');let s=state.work[state.active];s.items=[item(explicitEquiv(3,5,4,true)),item(explicitEquiv(2,5,3,true)),item(explicitEquiv(1,5,2,true))];render();if(app.innerHTML.includes('data-act=\"hint\"'))throw Error('challenge hint');giveHint();if(current().hints)throw Error('guard');current().draft='12';check();if(record('equiv').auto.length!==1)throw Error('credit');s.index++;render();current().assisted=true;giveHint();current().draft='6';check();if(record('equiv').auto.length!==1)throw Error('assisted credit');s.index++;render();current().draft='99';check();let old=current().q.signature;if(!current().finished||current().ok||!app.innerHTML.includes('data-act=\"reinforce\"'))throw Error('failed challenge');reinforceCurrent();return state.active==='practice:family:equiv'&&current().q.signature!==old&&s.items[2].finished&&record('equiv').auto.length===1&&validState(state)})()"
  ],
  [
    "Conservación de práctica y nuevo ejercicio tras solución",
    "(()=>{state=fresh();state.onboard=true;start(6,'practice','equiv');let x=current();x.draft='7/';giveHint();let key=state.active,snapshot=JSON.stringify(x);go('home');teaching('equiv');go('exercise',key);if(JSON.stringify(current())!==snapshot)throw Error('draft');giveHint();giveHint();let old=current().q.signature;reinforceCurrent();return !current().finished&&current().q.signature!==old&&validState(state)})()"
  ],
  [
    "Compatibilidad sin mathData y resto de familias",
    "(()=>{let q=explicitEquiv(2,3,2,true);delete q.mathData;q.signature='old-test';let z=equivData(q);let legacy={...family.add.gen(-1),id:'add'};legacy.signature=coreSig(legacy);let historical=validQuestion(legacy)&&!pedagogyFor(legacy)&&workedHTML(legacy).includes('<p>')&&assess(legacy,{draft:fs(legacy.answer)}).ok;delete legacy.mathData;legacy.signature='old-add-test';let modern=make('add',-1),other={...family.multiply.gen(-1),id:'multiply'};other.signature=coreSig(other);return !!z&&z.top&&z.n===2&&historical&&validQuestion(legacy)&&!pedagogyFor(legacy)&&assess(legacy,{draft:fs(legacy.answer)}).ok&&!!pedagogyFor(modern)&&workedHTML(modern).includes('i2b-worked')&&!pedagogyFor(other)&&workedHTML(other).includes('<p>')})()"
  ],
  [
    "Revisión visual: feedback antes del dibujo y solución sin penalización visual",
    "(()=>{state=fresh();state.onboard=true;teaching('equiv');let l=state.lessons.equiv;l.item=item(explicitEquiv(3,5,4,true));l.example=explicitEquiv(2,3,2,true);render();current().draft='18';check();if(!app.innerHTML.includes('Todavía no es correcto.'))throw Error('feedback');for(let i=0;i<3;i++)giveHint();let h=app.innerHTML,idx=h.indexOf('feedback i2b-study'),pic=h.indexOf('i2b-picture',idx);return idx>=0&&pic>idx&&h.includes('data-act=\"learnretry\"')&&h.includes('class=\"i2b-more\"')&&validState(state)})()"
  ],
  [
    "90 variantes de práctica: iniciar microlección no cambia borrador ni novedad",
    "(()=>{for(let d=2;d<=6;d++)for(let n=1;n<d;n++)for(let k=2;k<=4;k++)for(let top of [true,false]){state=fresh();state.onboard=true;start(6,'practice','equiv');let key=state.active,w=state.work[key];w.items=[item(explicitEquiv(n,d,k,top))];render();let x=current();x.draft='7/';giveHint();let before=JSON.stringify(x);go('home');teaching('equiv');let l=state.lessons.equiv;if(sameEquivData(x.q,l.item.q)||sameEquivData(x.q,l.example)||sameEquivData(l.item.q,l.example))throw Error('overlap');go('exercise',key);if(JSON.stringify(current())!==before)throw Error('draft '+x.q.signature)}return true})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
