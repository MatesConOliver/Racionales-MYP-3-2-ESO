// node --test auditoria/scripts/i5a_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v)},window={scrollTo(){},addEventListener(){}};
 const seeded=Object.create(Math);let seed=314159;seeded.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},seeded);
}
const cases=[
["Banco completo: oráculo por productos cruzados, seis escalas, extremos y cero",String.raw`(()=>{
 let counts={},flags=new Set();
 for(let id of ['line','place']){
  let rows=i5aBank(id),keys=new Set();
  for(let row of rows){
   let [m,L,R,n,a,b,p]=row,q=i5aQuestion(-1,id,...row),z=i5aData(q),x=item(q);
   if(!z||!validQuestion(q)||!validItem(x))throw Error('schema '+JSON.stringify(row));
   // Independent unreduced rational arithmetic with cross products.
   let sn=R[0]*L[1]-L[0]*R[1],sd=R[1]*L[1]*(b-a);
   let tn=L[0]*sd+(p-a)*sn*L[1],td=L[1]*sd;
   let [an,ad]=z.answer;
   if(['read','place'].includes(m)?an*td!==tn*ad:an*sd!==sn*ad)throw Error('oracle');
   if(z.step[0]*sd!==sn*z.step[1]||z.left[0]*L[1]*sd!==(L[0]*sd-a*sn*L[1])*z.left[1])throw Error('bounds');
   x.draft=m==='place'?String(p):an+'/'+ad;if(!assess(q,x).ok)throw Error('assessment');
   if(m==='place'&&assess(q,{draft:'0/1'}).invalid!==true)throw Error('copy input');
   flags.add(z.group);
   if(tn===0&&['read','place'].includes(m))flags.add('zero');
   if(p===0||p===n)if(['read','place'].includes(m))flags.add('edge');
   if(Math.abs(tn)>2*td)flags.add('outside');
   if(z.left[0]>0||z.right[0]<0)flags.add('nozero');
   keys.add(q.signature);
  }
  counts[id]=[rows.length,keys.size];
 }
 return counts.line[0]===6305&&counts.place[0]===4559&&['unit','negative','local','decimal','fraction','large','zero','edge','outside','nozero'].every(k=>flags.has(k));
})()`],
["Generación real y traducción, 2 familias × 13 mundos × 40 muestras",String.raw`(()=>{
 for(let id of ['line','place'])for(let w=-1;w<12;w++)for(let j=0;j<40;j++){
  let q=make(id,w),z=i5aData(q),direct=i5aQuestion(-1,id,...q.mathData.slice(1));
  if(!z||q.world!==w||!validQuestion(q)||q.signature!==direct.signature||!pedagogyFor(q)||w>=0&&!q.ask.every((v,i)=>v.includes(q.context[i])))return false;
  for(let lang of ['es','en']){state.lang=lang;let pic=i5aPicture(q,item(q)),work=workedHTML(q);if(/NaN|undefined/.test(pic+work)||!pic.includes('aria-label')||!work.includes('i2b-worked'))return false;}
 }
 return true;
})()`],
["Lectura, equivalencias, diagnóstico y escala no unitaria",String.raw`(()=>{
 let r=i5aQuestion(-1,'line','read',F(-3),F(-1),8,0,8,3),p=i5aQuestion(-1,'place','place',F(-2),F(0),8,0,8,2),d=i5aQuestion(-1,'line','diagnose',F(0),F(1),4,0,4,0),l=i5aQuestion(-1,'line','read',F(-6),F(6),8,1,7,3);
 return assess(r,{draft:'-9/4'}).ok&&assess(r,{draft:'−2,25'}).ok&&assess(p,{draft:'2'}).ok&&!assess(p,{draft:'-3/2'}).ok&&assess(p,{draft:'-3/2'}).invalid&&assess(d,{draft:'1/4'}).ok&&i5aFeedback(d,{draft:'1/5',ok:false})[0].includes('marcas')&&eq(i5aData(l).step,F(2));
})()`],
["Antes de comprobar: ninguna coordenada de respuesta, etiquetas accesibles y pista visual",String.raw`(()=>{
 let q=i5aQuestion(-1,'place','place',F(-2),F(0),8,0,8,2),x=item(q),pic=i5aPicture(q,x),input=inputHTML(q,x),hint=i5aPicture(q,{},false,true);
 return !pic.includes('-3/2')&&!pic.includes('P</text>')&&pic.includes('data-act="i5a-mark"')&&input.includes('type="radio"')&&!input.includes('id="answer"')&&!input.includes('checked')&&!hint.includes('P</text>')&&!hint.includes('data-act="i5a-mark"')&&i5aPicture(q,{draft:'2'}).includes('P</text>')&&i5aPicture(q,{},true).includes('P</text>');
})()`],
["Firmas inversas y temáticas: no generan novedad ni por ejemplo ni por práctica",String.raw`(()=>{
 state=fresh();let a=i5aQuestion(-1,'line','read',F(0),F(1),4,0,4,2),b=i5aQuestion(7,'place','place',F(0),F(1),4,0,4,2),c=i5aQuestion(1,'line','read',F(0),F(1),4,0,4,2);
 if(a.signature!==c.signature||i5aCrossKey(a.signature)!==b.signature)return false;
 record('line').practiced.push(a.signature);
 return seenInHistory(b)&&seenInHistory(c)&&avoidFor('place').includes(b.signature);
})()`],
["Desafío: tres destrezas, primer intento, transferencia y refuerzo",String.raw`(()=>{
 state=fresh();state.onboard=true;start(8,'auto');let s=state.work[state.active];
 if(s.items.length!==3||s.items[0].q.id!=='line'||s.items[1].q.id!=='place')return false;
 let z=s.items.map(x=>i5aData(x.q));if(z[0].group!==z[1].group||z[2].group===z[0].group)return false;
 for(let j=0;j<3;j++){let x=s.items[j],v=z[j];s.index=j;x.draft=j===2?(v.m==='place'?String((v.p+1)%(v.n+1)):'999'):(v.m==='place'?String(v.p):fs(v.answer));check();}
 if(i5aGoal().remaining!==1||mastered(8))return false;
 s.index=s.items.length;start(8,'auto');let r=state.work[state.active];if(r.items.length!==1)return false;
 let x=current(),v=i5aData(x.q);x.draft=v.m==='place'?String(v.p):fs(v.answer);check();
 return mastered(8)&&i5aGoal().remaining===0&&validState(state);
})()`],
["Ayuda, repetición y práctica no completan dominio",String.raw`(()=>{
 state=fresh();state.onboard=true;start(8,'practice','line');let x=current(),z=i5aData(x.q);x.draft=fs(z.answer);check();if(record('line').auto.length)return false;
 start(8,'auto');x=current();x.assisted=true;giveHint();z=i5aData(x.q);x.draft=fs(z.answer);check();if(record('line').auto.length)return false;
 let same=i5aQuestion(-1,'line','read',F(0),F(1),4,0,4,1),y=item(same);y.ok=true;y.attempts=1;y.finished=true;record('line').practiced.push(same.signature);evidence(y,'auto');return !record('line').auto.length;
})()`],
["Migración prospectiva de objetivos completos y parciales",String.raw`(()=>{
 state=fresh();let old=state;delete old.lineMasteryV;delete old.lineLegacyMastered;
 let a=JSON.stringify(['math2','line','num',[1,3]]),b=JSON.stringify(['math2','line','num',[2,3]]),c=JSON.stringify(['math2','place','place',[1,3]]);
 record('line').auto.push(a,b);record('place').auto.push(c);
 let saved=JSON.parse(JSON.stringify(state)),m=migrateSave(saved);state=m;
 if(!m.lineLegacyMastered||!mastered(8)||record('line').auto.length!==2)return false;
 delete m.lineMasteryV;delete m.lineLegacyMastered;record('place').auto=[];state=migrateSave(JSON.parse(JSON.stringify(m)));
 return !state.lineLegacyMastered&&!mastered(8)&&i5aGoal().remaining===3&&record('line').auto.length===2;
})()`],
["Microlecciones, selección conservada y rechazo de estados inválidos",String.raw`(()=>{
 state=fresh();state.onboard=true;teaching('place');let l=state.lessons.place,x=l.item,z=i5aData(x.q);if(!z||i5aData(l.example).group===undefined||l.example.signature===x.q.signature)return false;
 x.draft=String(z.p);state.lang='en';render();if(current().draft!==String(z.p)||!app.innerHTML.includes('Learn with Nova'))return false;
 let copy=JSON.parse(JSON.stringify(state));if(!validState(copy))return false;
 copy.lessons.place.item.q.correct=['Z','Z'];if(validState(copy))return false;
 copy=JSON.parse(JSON.stringify(state));copy.lessons.place.item.draft='99';if(validState(copy))return false;
 copy=JSON.parse(JSON.stringify(state));copy.lineLegacyMastered=true;if(validState(copy))return false;
 copy=JSON.parse(JSON.stringify(state));copy.records.place.auto.push(JSON.stringify(['math2','place','choice',['i5a','place',F(0),F(1),4,0,4,20]]));return !validState(copy);
})()`]
,
["Revisión visual: ejemplo introductorio, escala fácil y datos independientes","(()=>{\n state=fresh();state.onboard=true;for(let id of ['line','place']){\n  teaching(id);let l=state.lessons[id],q=l.item.q,z=i5aData(l.example);\n  if(!z||z.group!=='unit'||z.a!==0||z.b-z.a>4||z.p<=z.a||z.p>=z.b||l.example.signature===q.signature)return false;\n  let old=id==='line'?i5aQuestion(-1,id,'read',F(41,10),F(44,10),8,0,8,5):i5aQuestion(-1,id,'place',F(-7,3),F(-4,3),8,0,8,7);\n  l.example=old;l.item.draft=id==='line'?'2/3':'2';let before=l.item.draft,signature=q.signature;\n  render();if(l.item.draft!==before||l.item.q.signature!==signature||!l.retiredExamples.includes(old.signature)||i5aData(l.example).group!=='unit'||!validState(state))return false;\n }\n return true;\n})()"],
["Revisión visual: explicación decimal coherente, no anticipación y solución gráfica","(()=>{\n state=fresh();let q=i5aQuestion(-1,'line','read',F(16,5),F(18,5),6,1,5,3),w=i5aWorked(q),x=item(q);\n if(!w.formulas[0].includes('0,4 ÷ 4 = 0,1')||!w.formulas[0].includes('3,2 + 2 × 0,1 = 3,4')||!w.formulas[1].includes('3.2 + 2 × 0.1 = 3.4'))return false;\n if(!inputHTML(q,x).includes('placeholder=\"\"')||i5aPicture(q,x,false).includes('Cada intervalo vale')||!i5aPicture(q,x,true).includes('Cada intervalo vale 0,1'))return false;\n let h=i5aQuestion(-1,'line','read',F(41,10),F(44,10),8,0,8,5),a=i5aWorked(h);\n if(!a.formulas[0].includes('0,3 ÷ 8 = 0,0375')||!a.steps[0][0].includes('4,4 − 4,1')||!eq(i5aData(h).target,F(343,80)))return false;\n let k=i5aQuestion(-1,'line','read',F(41,10),F(43,10),4,0,3,1),b=i5aWorked(k);\n return b.formulas[0].includes('0,2 ÷ 3 = 1/5 ÷ 3 = 1/15')&&b.steps.some(t=>t[0].includes('no tiene decimal exacto'));\n})()"],
["Revisión visual: resumen breve, sin duplicar objetivo ni nota de formato","(()=>{\n state=fresh();state.onboard=true;start(8,'auto');let s=state.work[state.active];\n for(let j=0;j<s.items.length;j++){s.index=j;let x=current(),z=i5aData(x.q);x.draft=z.m==='place'?String(z.p):fs(z.answer);check()}\n s.index=s.items.length;summary(s,state.active);\n return app.innerHTML.includes('3/3 destrezas conseguidas')&&app.innerHTML.includes('a la primera y sin ayuda')&&(app.innerHTML.match(/¡Objetivo conseguido!/g)||[]).length===1&&!app.innerHTML.includes('Las respuestas que necesitan corregir');\n})()"]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot()(code),true));
