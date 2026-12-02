// node --test auditoria/scripts/i5c_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v)},window={scrollTo(){},addEventListener(){}};
 const seeded=Object.create(Math);let seed=314159;seeded.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},seeded);
}
const cases=[
  [
    "Banco exhaustivo: oráculo independiente, formato, signo, cero y simetría",
    "(()=>{\n state=fresh();let flags=new Set(),counts={};const value=a=>a[0]/a[1],same=(a,b)=>a[0]*b[1]===b[0]*a[1];\n for(let id of ['opp','abs','dist']){\n  let rows=i5cBank(id),keys=new Set();\n  for(let row of rows){let q=i5cQuestion(-1,id,...row),z=i5cData(q),[a,b]=row.slice(2),m=row[0];\n   if(!z||!validQuestion(q)||!validItem(item(q))||i5cHistoryKey(id,q.signature)!==q.signature)throw Error('schema '+JSON.stringify(row));\n   let expected=id==='opp'?[-a[0],a[1]]:id==='abs'?[Math.abs(a[0]),a[1]]:[(m==='shift'?1:Math.sign(b[0]*a[1]-a[0]*b[1]))*(b[0]*a[1]-a[0]*b[1]),a[1]*b[1]];\n   if(q.type==='num'&&!same(q.answer,expected))throw Error('oracle '+JSON.stringify(row));\n   if(q.type==='choice'){\n    let p=i5cAbs(a),want;\n    if(m==='sym')want=a[0]>0?'A':'C';\n    if(m==='contrast')want=fs(neg(a)).replace(/^-/,'−')+' ; '+fs(p).replace(/^-/,'−');\n    if(m==='pair')want=fs(neg(p)).replace(/^-/,'−')+' ; '+fs(p).replace(/^-/,'−');\n    if(m==='magnitude')want=[value(a)>value(b)?a:b,Math.abs(value(a))>Math.abs(value(b))?a:b].map(v=>fs(v).replace(/^-/,'−')).join(' ; ');\n    if(m==='both'){let d=b[0]*a[1]-a[0]*b[1],den=a[1]*b[1];want=[F(Math.abs(d),den),F(d,den)].map(v=>fs(v).replace(/^-/,'−')).join(' ; ')}\n    if(q.correct[0]!==want)throw Error('choice oracle '+JSON.stringify(row));\n   }\n   let x=item(q);x.draft=q.type==='choice'?String(q.choices.findIndex(a=>a[0]===q.correct[0])):fs(q.answer);if(!assess(q,x).ok)throw Error('assess');\n   flags.add(id+':'+m);if(!a[0])flags.add(id+':zero');if(a[0]>0)flags.add(id+':pos');if(a[0]<0)flags.add(id+':neg');if(row[1].includes('d'))flags.add(id+':decimal');\n   if(b){if(same(a,b))flags.add('equal');if(a[0]*b[0]>0)flags.add(a[0]>0?'samepos':'sameneg');if(a[0]*b[0]<0)flags.add('cross');if(value(a)>value(b))flags.add('reverse')}\n   keys.add(q.signature)\n  }counts[id]=[rows.length,keys.size]\n }\n return Object.values(counts).every(([n,k])=>n>500&&k>100)&&['opp:zero','opp:pos','opp:neg','opp:decimal','abs:zero','abs:pos','abs:neg','abs:decimal','dist:zero','equal','samepos','sameneg','cross','reverse','opp:sym','opp:reciprocal','abs:pair','abs:contrast','abs:magnitude','dist:measure','dist:both'].every(k=>flags.has(k))\n})()"
  ],
  [
    "Generación real ES/EN: tres familias y trece modos temáticos",
    "(()=>{\n state=fresh();\n for(let id of ['opp','abs','dist'])for(let w=-1;w<12;w++)for(let j=0;j<20;j++){\n  let q=make(id,w),z=i5cData(q);if(!z||q.world!==w||!validQuestion(q)||!pedagogyFor(q)||w>=0&&!q.ask.every((v,i)=>v.includes(q.context[i])))return false;\n  let direct=i5cQuestion(-1,id,...q.mathData.slice(1));if(direct.signature!==q.signature)return false;\n  for(let l of ['es','en']){state.lang=l;let h=workedHTML(q)+i5cPicture(q,true)+inputHTML(q,item(q));if(/NaN|undefined/.test(h)||!h.includes('i2b-worked')||!h.includes('aria-label'))return false}\n }return true\n})()"
  ],
  [
    "Opuesto, absoluto y cero: equivalencias y contraste real",
    "(()=>{\n let p=i5cQuestion(-1,'opp','opp','d',F(3,4)),n=i5cQuestion(-1,'opp','opp','f',F(-3,4)),a=i5cQuestion(-1,'abs','abs','a',F(3,4)),b=i5cQuestion(-1,'abs','abs','d',F(-3,4)),zero=i5cQuestion(-1,'opp','opp','f',F(0)),contrast=i5cQuestion(-1,'abs','contrast','f',F(3,4));\n return assess(p,{draft:'-6/8'}).ok&&assess(n,{draft:'0,75'}).ok&&assess(a,{draft:'3/4'}).ok&&assess(b,{draft:'0.75'}).ok&&assess(zero,{draft:'-0'}).ok&&contrast.correct[0]==='−3/4 ; 3/4'&&!assess(p,{draft:'0,75'}).ok&&!assess(a,{draft:'-3/4'}).ok\n})()"
  ],
  [
    "Distancia y desplazamiento: mismo lado, signos opuestos, cero y coincidentes",
    "(()=>{\n for(let [a,b,d] of [[F(-3),F(-1),F(2)],[F(5),F(2),F(3)],[F(-3),F(2),F(5)],[F(0),F(-2),F(2)],[F(3,4),F(3,4),F(0)],[F(-1,2),F(3,4),F(5,4)]]){\n  let q=i5cQuestion(-1,'dist','dist','ff',a,b),r=i5cQuestion(-1,'dist','dist','ff',b,a),s=i5cQuestion(-1,'dist','shift','ff',a,b),t=i5cQuestion(-1,'dist','shift','ff',b,a);\n  if(!eq(q.answer,d)||!eq(r.answer,d)||q.signature!==r.signature||s.signature!==t.signature||!eq(s.answer,neg(t.answer))||!eq(i5cAbs(s.answer),d))return false\n }return true\n})()"
  ],
  [
    "Unidades: aceptar opcionales correctas y no gastar intento en formato",
    "(()=>{\n state=fresh();state.onboard=true;state.prefs=[0];start(10,'practice','dist');let s=state.work[state.active];let q=i5cQuestion(0,'dist','dist','dd',F(-5,2),F(-1,2));s.items=[item(q)];let x=current();\n if(!['2','2 cm','2cm','2,0 cm','4/2 cm'].every(draft=>assess(q,{draft}).ok)||!assess(q,{draft:'2 m'}).invalid)return false;\n x.draft='2 m';check();if(x.attempts!==0||!x.format||x.finished)return false;x.draft='-2 cm';check();if(x.attempts!==1||x.ok)return false;x.draft='2 cm';check();return x.ok&&x.attempts===2&&validState(state)&&inputHTML(q,x).includes('cm')\n})()"
  ],
  [
    "Feedback: mantener signo, inverso, magnitud, suma de absolutos y orientación",
    "(()=>{\n let o=i5cQuestion(-1,'opp','opp','f',F(3,5)),a=i5cQuestion(-1,'abs','abs','f',F(4)),b=i5cQuestion(-1,'abs','abs','f',F(-4)),d=i5cQuestion(-1,'dist','dist','ff',F(-3),F(-1)),e=i5cQuestion(-1,'dist','dist','ff',F(3),F(-1)),f=i5cQuestion(-1,'dist','dist','ff',F(2),F(2)),g=i5cQuestion(-1,'dist','shift','ff',F(3),F(-1));\n return i5cFeedback(o,{draft:'3/5'})[0].includes('simétrica')&&i5cFeedback(o,{draft:'5/3'})[0].includes('intercambies')&&i5cFeedback(a,{draft:'-4'})[0].includes('negativa')&&i5cFeedback(b,{draft:'-4'})[0].includes('posición')&&i5cFeedback(d,{draft:'4'})[0].includes('mismo lado')&&i5cFeedback(e,{draft:'-4'})[0].includes('desplazamiento')&&i5cFeedback(f,{draft:'2'})[0].includes('coinciden')&&i5cFeedback(g,{draft:'4'})[0].includes('sentido')\n})()"
  ],
  [
    "Representación: recta común, simetría, segmentos y flecha sin entregar el resultado antes",
    "(()=>{\n let q=i5cQuestion(-1,'opp','opp','f',F(3)),a=i5cQuestion(-1,'abs','abs','f',F(-3)),d=i5cQuestion(-1,'dist','both','ff',F(3),F(-1)),m=i5cQuestion(-1,'dist','measure','ff',F(-3),F(-1)),v=i5cQuestion(-1,'opp','sym','f',F(2));\n let x=item(q);x.hints=2;\n return !questionHTML(q,item(q),'auto').includes('i5a-picture')&&!i5cPicture(q,false).includes('Q =')&&i5cPicture(q,true).includes('Q = −3')&&i5cPicture(q,true).includes(i5bAxis())&&i5cPicture(a,true).includes('Distancia al cero: 3')&&!i5cPicture(a,false).includes('Distancia al cero: 3')&&i5cPicture(d,true).includes('Cambio de A a B: −4')&&!i5cPicture(d,false).includes('Cambio de A a B:')&&questionHTML(m,item(m),'practice').includes('i5a-picture')&&questionHTML(v,item(v),'practice').includes('A / P')===false&&guidanceHTML(q,x).includes('i5a-picture')&&!guidanceHTML(q,x).includes('Q =')\n})()"
  ],
  [
    "Identidad matemática: representaciones, temas, orden de extremos, modalidades y alias históricos",
    "(()=>{\n state=fresh();\n let a=i5cQuestion(-1,'opp','opp','f',F(3,4)),b=i5cQuestion(5,'opp','opp','a',F(3,4)),c=i5cQuestion(-1,'opp','inverse','d',F(3,4));\n record('opp').practiced.push(JSON.stringify(['math2','opp','num',[F(3,4)]]));\n let d=i5cQuestion(-1,'dist','dist','ff',F(3),F(-1)),e=i5cQuestion(2,'dist','measure','dd',F(-1),F(3));\n record('dist').practiced.push(JSON.stringify(['math2','dist','num',[F(-1),F(3)]]));\n let f=i5cQuestion(-1,'dist','both','ff',F(3),F(-1)),g=i5cQuestion(-1,'dist','shift','ff',F(-1),F(3));\n return a.signature===b.signature&&b.signature===c.signature&&[a,b,c].every(q=>seenInHistory(q))&&avoidFor('opp').includes(a.signature)&&d.signature===e.signature&&seenInHistory(d)&&seenInHistory(e)&&f.signature===g.signature&&f.signature!==d.signature\n})()"
  ],
  [
    "Desafío: seis destrezas en dos rondas, primer intento y repaso focalizado",
    "(()=>{\n state=fresh();state.onboard=true;let answer=x=>x.q.type==='choice'?String(x.q.choices.findIndex(a=>a[0]===x.q.correct[0])):fs(x.q.answer);\n start(10,'auto');let s=state.work[state.active];if(s.items.length!==3)return false;\n for(let j=0;j<3;j++){s.index=j;let x=current();x.draft=j===1?'999':answer(x);check()}\n if(i5cGoal().remaining!==4||!i5cGoal().missingSkills.includes('abs')||mastered(10))return false;\n s.index=s.items.length;start(10,'auto');s=state.work[state.active];if(s.items.length!==3)return false;\n for(let j=0;j<3;j++){s.index=j;let x=current();x.draft=answer(x);check()}\n if(i5cGoal().remaining!==1||i5cGoal().missingSkills[0]!=='shift')return false;\n s.index=s.items.length;start(10,'auto');s=state.work[state.active];let x=current();if(s.items.length!==1||i5cData(x.q).m!=='both')return false;x.draft=answer(x);check();return mastered(10)&&validState(state)\n})()"
  ],
  [
    "Práctica, ayuda, diagnóstico y repetición no otorgan dominio nuevo",
    "(()=>{\n state=fresh();state.onboard=true;start(10,'practice');let s=state.work[state.active];if(s.items.length!==6)return false;let answer=x=>x.q.type==='choice'?String(x.q.choices.findIndex(a=>a[0]===x.q.correct[0])):fs(x.q.answer);\n let x=current();x.draft=answer(x);check();if(record(x.q.id).auto.length)return false;\n start(10,'auto');x=current();x.assisted=true;giveHint();x.draft=answer(x);check();if(record(x.q.id).auto.length)return false;\n let q=i5cGenerate(-1,'opp',avoidFor('opp'),v=>v.m==='reciprocal'),y=item(q);y.draft=answer(y);Object.assign(y,{ok:true,attempts:1,finished:true});evidence(y,'auto');if(record('opp').auto.length)return false;\n let z=i5cQuestion(-1,'dist','shift','ff',F(3),F(-1)),w=item(z);w.draft=answer(w);Object.assign(w,{ok:true,attempts:1,finished:true});evidence(w,'auto');return !record('dist').auto.length\n})()"
  ],
  [
    "Microlecciones: ejemplos independientes, signos contrastados y ayudas graduadas",
    "(()=>{\n state=fresh();state.onboard=true;for(let id of ['opp','abs','dist']){\n  teaching(id);let l=state.lessons[id],q=l.item.q,e=l.example;if(!i5cData(q)||!i5cData(e)||q.signature===e.signature||!app.innerHTML.includes('i2b-example')||!app.innerHTML.includes('i2b-worked'))return false;\n  if(id!=='dist'&&(i5cData(q).a[0]<=0||i5cData(e).a[0]>=0||!app.innerHTML.includes('Compara los dos conceptos')))return false;\n  if(i5cReserved(id).includes(q.signature)||i5cReserved(id).includes(e.signature))return false;\n  let x=current();x.draft='999';check();giveHint();giveHint();if(x.finished||!app.innerHTML.includes('i2b-hints'))return false;giveHint();if(!x.finished||x.ok)return false;retryLesson();if(current().q.signature===q.signature||record(id).auto.length)return false\n }return validState(state)\n})()"
  ],
  [
    "Exploración integrada: predicción, cero, cambio de lado y borrador conservado",
    "(()=>{\n state=fresh();state.onboard=true;teaching('opp');let x=current(),sig=x.q.signature;x.draft='1/2';\n i5cLabAction('i5c-pos',4);i5cLabAction('i5c-reveal');if(state.symmetryLab.reveal)return false;i5cLabAction('i5c-guess',1);i5cLabAction('i5c-reveal');if(!app.innerHTML.includes('Revisa tu predicción'))return false;\n i5cLabAction('i5c-pos',2);if(state.symmetryLab.reveal||state.symmetryLab.guess!==null)return false;i5cLabAction('i5c-guess',0);i5cLabAction('i5c-reveal');if(!app.innerHTML.includes('¡Predicción correcta!'))return false;\n let copy=migrateSave(JSON.parse(JSON.stringify(state)));state=copy;state.lang='en';render();if(!app.innerHTML.includes('Correct prediction!')||current().draft!=='1/2'||current().q.signature!==sig||record('opp').auto.length)return false;\n go('home');teaching('opp');return current().draft==='1/2'&&state.symmetryLab.pos===2&&state.symmetryLab.reveal&&validState(state)\n})()"
  ],
  [
    "Migración prospectiva: objetivo histórico completo y aciertos parciales verificables",
    "(()=>{\n const old=(id,v)=>JSON.stringify(['math2',id,'num',v]);state=fresh();delete state.symmetryMasteryV;delete state.symmetryLegacyMastered;\n record('opp').auto.push(old('opp',[F(2)]));record('abs').auto.push(old('abs',[F(-2)]));record('dist').auto.push(old('dist',[F(-1),F(2)]));\n state=migrateSave(JSON.parse(JSON.stringify(state)));if(!state.symmetryLegacyMastered||!mastered(10)||i5cGoal().remaining!==0)return false;\n state=fresh();delete state.symmetryMasteryV;delete state.symmetryLegacyMastered;record('opp').auto.push(old('opp',[F(2)]));record('dist').auto.push(old('dist',[F(-1),F(2)]));state=migrateSave(JSON.parse(JSON.stringify(state)));\n return !state.symmetryLegacyMastered&&!mastered(10)&&i5cGoal().remaining===4&&i5cGoal().missingSkills.includes('contrast')&&i5cGoal().missingSkills.includes('same')&&validState(state)\n})()"
  ],
  [
    "Cambio de temática: conservar tarea empezada y destreza de desafío",
    "(()=>{\n state=fresh();state.onboard=true;state.prefs=[0];start(10,'auto');let s=state.work[state.active],x=current(),sig=x.q.signature;x.draft='2';state.prefs=[7];state.lang='en';refreshWorkThemes(s);render();\n if(x.q.signature!==sig||x.draft!=='2'||x.q.world!==0)return false;let q=s.items[1].q;if(q.world!==7||i5cData(q).skill!=='abs'||i5cData(q).a[0]<=0)return false;\n state=migrateSave(JSON.parse(JSON.stringify(state)));return current().draft==='2'&&state.lang==='en'&&validState(state)\n})()"
  ],
  [
    "Validación de respaldo: rechazar datos de pregunta y laboratorio incoherentes",
    "(()=>{\n state=fresh();state.onboard=true;start(10,'auto');let x=current(),q=x.q,s=JSON.parse(JSON.stringify(state));s.work[state.active].items[0].q.answer=F(999);if(validState(s))return false;\n s=JSON.parse(JSON.stringify(state));s.work[state.active].items[0].ok=true;s.work[state.active].items[0].finished=true;if(validState(s))return false;\n s=JSON.parse(JSON.stringify(state));s.symmetryLegacyMastered=true;if(validState(s))return false;\n s=JSON.parse(JSON.stringify(state));s.symmetryLab={pos:2,guess:null,reveal:true};if(validState(s))return false;\n s=JSON.parse(JSON.stringify(state));s.symmetryLab={pos:5,guess:1,reveal:false};if(validState(s))return false;\n s=JSON.parse(JSON.stringify(state));s.records.opp.auto.push(JSON.stringify(['math2','opp','num',['i5c','bad',F(1)]]));if(validState(s))return false;\n return validState(state)\n})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot()(code),true));

for(const [name,code] of [
  [
    "Ajuste visual: decimales exactos y métodos alternativos de distancia",
    "(()=>{state=fresh();let a=i5cQuestion(-1,'abs','abs','d',F(-6,5)),d=i5cQuestion(-1,'dist','dist','fd',F(1),F(2,5)),c=i5cQuestion(-1,'dist','dist','ff',F(-3),F(2));let w=i5cWorked(d);if(!i5cWorked(a).formula.includes('|−1,2| = 1,2 = 6/5')||w.steps.some(t=>t[0].includes('partes del mismo tamaño'))||!w.formula.includes('0,4 − 1 = −0,6')||!w.formula.includes('|−0,6| = 0,6')||!i5cWorked(c).formula.includes('Método 1: 3 + 2 = 5')||!i5cWorked(c).formula.includes('Método 2: 2 − (−3) = 5'))return false;state.lang='en';return i5cWorked(a).formula.includes('|−1.2| = 1.2 = 6/5')&&i5cWorked(d).formula.includes('0.4 − 1 = −0.6')&&i5cWorked(c).formula.includes('Method 2:')})()"
  ],
  [
    "Ajuste visual: etiquetas dobles sin modificar opciones guardadas",
    "(()=>{state=fresh();let q=i5cQuestion(-1,'abs','contrast','f',F(3,4)),d=i5cQuestion(-1,'dist','both','ff',F(3),F(-1)),before=JSON.stringify(q),h=inputHTML(q,item(q));if(!h.includes('Opuesto:')||!h.includes('Valor absoluto:')||!inputHTML(d,item(d)).includes('Desplazamiento:')||JSON.stringify(q)!==before||!validQuestion(q))return false;state.lang='en';return inputHTML(q,item(q)).includes('Absolute value:')&&inputHTML(d,item(d)).includes('Displacement:')})()"
  ],
  [
    "Ajuste visual: predicción, cero y pistas específicas",
    "(()=>{state=fresh();state.onboard=true;teaching('opp');i5cLabAction('i5c-pos',4);i5cLabAction('i5c-guess',1);i5cLabAction('i5c-reveal');if(!i5cLabHTML().includes('Elegiste derecha. El opuesto está a la izquierda.'))return false;i5cLabAction('i5c-pos',2);i5cLabAction('i5c-guess',0);i5cLabAction('i5c-reveal');let h=i5cLabHTML(),d=i5cQuestion(-1,'dist','dist','ff',F(-3),F(-1)),s=i5cQuestion(-1,'dist','shift','ff',F(3),F(-1));return h.includes('P y su opuesto')&&h.includes('El cero es su propio opuesto')&&!h.includes('P: 0 = 0')&&i5cHints(d)[1].text[0].includes('¿Cuánto mide?')&&i5cHints(s)[1].text[0].includes('sentido')&&i5cPicture(i5cQuestion(-1,'opp','sym','f',F(2)),false).includes('C (P)')})()"
  ],
  [
    "Ajuste visual: progreso sin lista duplicada y recta coincidente única",
    "(()=>{state=fresh();state.onboard=true;go('objective',10);if((app.innerHTML.match(/Encontrar el opuesto/g)||[]).length!==1||!app.innerHTML.includes('i5c-skills'))return false;let q=i5cQuestion(-1,'dist','measure','ff',F(3,4),F(3,4)),x=item(q);x.draft='0';Object.assign(x,{checked:true,finished:true,ok:true,attempts:1});return (questionHTML(q,x,'practice').match(/<svg/g)||[]).length===1})()"
  ]
])test(name,()=>assert.equal(boot()(code),true));
