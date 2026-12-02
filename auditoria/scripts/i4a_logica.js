// node --test auditoria/scripts/i4a_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 const seeded=Object.create(Math);let seed=314159;seeded.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 return new Function("document","localStorage","window","console","Math",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},seeded);
}
const cases=[
  [
    "Amplificar: exhaustivo por signos, impropias y posición del hueco",
    "(()=>{let count=0;for(let d=2;d<=6;d++)for(let n=-2*d;n<=2*d;n++)if(n)for(let k=2;k<=4;k++)for(let top of [true,false]){let q=explicitEquiv(n,d,k,top),z=equivData(q);if(!z||!validQuestion(q)||q.answer[0]!==(top?n:d)*k||!assess(q,{draft:String((top?n:d)*k)}).ok||!pedagogyFor(q)||!i4aPicture(q).includes('i2b-picture')||i4aPicture(q).includes('NaN'))throw Error(JSON.stringify(q));count++}return count===480})()"
  ],
  [
    "Simplificación: oráculo independiente, 1000 muestras y signos",
    "(()=>{let kinds=new Set();for(let i=0;i<1000;i++){let q=make('reduce',-1),[n,d]=q.mathData,g=1;for(let j=2;j<=Math.min(Math.abs(n),d);j++)if(n%j===0&&d%j===0)g=j;if(!validQuestion(q)||!reduceData(q)||q.answer[0]!==n/g||q.answer[1]!==d/g||!assess(q,{draft:fs(q.answer)}).ok||!reduceWorked(q).formula||reduceHints(q).length!==2)throw Error(JSON.stringify(q));kinds.add(n<0?'negative':n===d?'whole':n>d?'improper':'proper')}return kinds.size===4})()"
  ],
  [
    "Hueco: fracción completa correcta no gasta intento; error matemático sí",
    "(()=>{state=fresh();state.onboard=true;start(6,'auto');let w=state.work[state.active];w.items=[item(explicitEquiv(4,5,3,true)),item(explicitEquiv(3,5,4,true))];render();current().draft='12/15';check();if(current().attempts!==0||current().finished||!tr(current().feedback).includes('correctamente')||record('equiv').auto.length)return false;current().draft='12';check();if(!current().ok||record('equiv').auto.length!==1)return false;w.index=1;render();current().draft='18';check();return current().attempts===1&&!current().ok&&current().finished&&record('equiv').auto.length===1&&validState(state)})()"
  ],
  [
    "Simplificar: forma, signo, pistas, solución de microlección",
    "(()=>{state=fresh();state.onboard=true;teaching('reduce');let q=Q('Simplifica completamente -5/10.','Fully simplify -5/10.',F(-5,10),'-5/10 = -1/2.','-5/10 = -1/2.','Divide ambos.','Divide both.',{mathData:[-5,10],irreducible:true,world:-1});q.id='reduce';q.signature=coreSig(q);state.lessons.reduce.item=item(q);render();if(!assess(q,{draft:'1/-2'}).ok||assess(q,{draft:'-2/4'}).reason!=='simplify'||assess(q,{draft:'-0,5'}).reason!=='fraction')return false;current().draft='1/2';check();if(!app.innerHTML.includes('signo'))return false;giveHint();giveHint();giveHint();return current().finished&&!current().ok&&app.innerHTML.includes('i2b-worked')&&app.innerHTML.includes('Recta de')&&!record('reduce').auto.length&&validState(state)})()"
  ],
  [
    "Comprensión: 63 estructuras, 819 invocaciones, distractores y temas",
    "(()=>{let count=0,keys=new Set();for(let w=-1;w<12;w++)for(let mode of ['recognize','construct','diagnose'])for(let d=2;d<=6;d++)for(let n=1;n<d;n++)for(let k=2;k<=3;k++)if(d*k<=12){let q=i4aConceptQuestion(w,mode,n,d,k),z=i4aConceptData(q);if(!validQuestion(q)||!z||!pedagogyFor(q)||!i4aConceptBefore(q)||!i4aPicture(q))throw Error(JSON.stringify(q));let draft=q.type==='choice'?String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct))):String(q.answer[0]);if(!assess(q,{draft}).ok)throw Error('answer');if(mode==='recognize'&&q.choices.filter(c=>eq(parseNum(c[0])?.v,F(n,d))).length!==1)throw Error('ambiguous');if(q.world!==(mode==='diagnose'?-1:w))throw Error('theme');keys.add(q.signature);count++}return count===819&&keys.size===63})()"
  ],
  [
    "Construcción: seis novenos en cualquier posición; alternativa numérica y rechazo",
    "(()=>{let q=i4aConceptQuestion(-1,'construct',2,3,3),x=item(q);x.draft='6';x.cells=[0,2,3,5,7,8];if(!validItem(x)||!assess(q,x).ok||!i4aBuildInput(q,x).includes('repeat(9,'))return false;x.cells=[];if(!assess(q,x).ok||assess(q,{draft:'5'}).ok||assess(q,{draft:'7'}).ok||!assess(q,{draft:'10'}).invalid)return false;x.cells=[0,1];return !validItem(x)})()"
  ],
  [
    "Nuevo Desafío: los tres componentes necesarios, 3/3 sin ayudas",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;start(6,'auto');let w=state.work[state.active];if(w.items.length!==3||w.items[0].q.id!=='equiv'||w.items[1].q.id!=='reduce'||!i4aConceptData(w.items[2].q))return false;for(let i=0;i<3;i++){w.index=i;render();let x=current(),q=x.q;if(app.innerHTML.includes('data-act=\"hint\"'))throw Error('hint');x.draft=q.type==='choice'?String(q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(q.correct))):fs(q.answer);check();if(!x.ok||!x.finished||!validState(state)||i<2&&mastered(6))throw Error('step '+i)}return mastered(6)&&goalDetails(6).remaining===0})()"
  ],
  [
    "Dominio prospectivo: conservar objetivo histórico y no conceder comprensión sin evidencia",
    "(()=>{state=fresh();record('equiv').auto=['one','two'];record('reduce').auto=['three'];if(mastered(6)||goalDetails(6).remaining!==1)return false;let old=JSON.parse(JSON.stringify(state));delete old.equivMasteryV;delete old.equivLegacyMastered;let incomplete=JSON.parse(JSON.stringify(old));incomplete.records.reduce.auto=[];state=migrateSave(incomplete);if(mastered(6)||state.equivLegacyMastered)return false;state=migrateSave(old);return mastered(6)&&state.equivLegacyMastered&&validState(state)&&record('equiv').auto.join()==='one,two'})()"
  ],
  [
    "Novedad, mundos y refuerzo de comprensión conservando borrador",
    "(()=>{state=fresh();state.onboard=true;state.prefs=[7];let a=i4aConceptQuestion(0,'construct',2,3,3),b=i4aConceptQuestion(7,'construct',2,3,3);if(a.signature!==b.signature||make('equiv',7).world!==7||make('reduce',7).world!==7)return false;record('equiv').practiced.push(a.signature);if(!item(b).seenBefore)return false;startI4aConceptPractice();let x=current(),key=state.active;x.draft=x.q.type==='choice'?'0':'1';save();let snap=JSON.stringify(x);state.prefs=[5];state.lang='en';go('home');go('exercise',key);return JSON.stringify(current())===snap&&validState(state)&&!record('equiv').auto.length})()"
  ],
  [
    "Investigación: cuatro casos, predicción, agrupación, regla, aplicación y cambio de idioma",
    "(()=>{for(let j=0;j<i4aInvestSamples.length;j++){state=fresh();state.onboard=true;state.equivMode='guided';state.equivInvestigation=newI4aInvest(j);go('equivlab');let z=i4aInvestData(),[n,d,k,u,v,f]=i4aInvestSamples[j];if(app.innerHTML.includes('i4a-mulnext')||!validState(state))return false;i4aInvestAction('i4a-pred',0);i4aInvestAction('i4a-predcheck');i4aInvestAction('i4a-mul',k);if(!validState(state))return false;i4aInvestAction('i4a-mulnext');while(gcd(z.n,z.d)>1){let g=gcd(z.n,z.d),t=[2,3,4,5,6].find(a=>g%a===0);if(!t)throw Error('factor');i4aInvestAction('i4a-div',t);if(!validState(state))throw Error('save')}i4aInvestAction('i4a-divnext');i4aInvestAction('i4a-rule',0);i4aInvestAction('i4a-rulecheck');if(z.step!==3)return false;i4aInvestAction('i4a-rule',1);i4aInvestAction('i4a-rulecheck');z.draft='99';i4aInvestAction('i4a-appcheck');if(z.step!==4)return false;z.draft=String(u*f);i4aInvestAction('i4a-appcheck');if(z.step!==5||!validState(state)||record('equiv').auto.length)return false;let snap=JSON.stringify(z);state.lang='en';render();go('home');go('equivlab');if(JSON.stringify(i4aInvestData())!==snap||!app.innerHTML.includes('Investigation complete'))return false;}return true})()"
  ],
  [
    "Explorador libre: 12 referencias, conservación e independencia",
    "(()=>{state=fresh();state.onboard=true;state.equivMode='guided';go('equivlab');i4aInvestAction('i4a-pred',2);let snap=JSON.stringify(i4aInvestData());state.equivMode='free';for(let i=0;i<eqSamples.length;i++){setI4aReference(i);let z=labData(),[n,d]=eqSamples[i];z.last={n,d,op:'mul',k:2};z.n=n*2;z.d=d*2;render();if(!validState(state)||!eq(F(z.n,z.d),F(n,d))||app.innerHTML.includes('NaN'))return false;}let l=JSON.stringify(labData());state.equivMode='guided';render();return snap===JSON.stringify(i4aInvestData())&&l===JSON.stringify(labData())&&validState(state)})()"
  ],
  [
    "Migración y rechazo de datos nuevos inválidos",
    "(()=>{state=fresh();state.onboard=true;startI4aConceptPractice();let key=state.active;state.equivMode='guided';state.equivInvestigation=newI4aInvest(0);labData();let snap=JSON.stringify(state);for(let code of ['s.equivLegacyMastered=null','delete s.equivMasteryV','s.equivInvestigation.step=5','s.equivInvestigation.n=99','s.equivLab.d=0','s.work[key].items[0].q.mathData[1]=99']){let s=JSON.parse(snap);eval(code);try{migrateSave(s);return false}catch{}}return JSON.stringify(state)===snap&&validState(state)})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
