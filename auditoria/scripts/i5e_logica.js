const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(html){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 let document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},storage=new Map(),localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},Math)
}

const cases=[
  [
    "Banco completo: aritmética exacta, seis destrezas, signos y decimales",
    "(()=>{state=fresh();let coverage=new Set(),sizes=[];for(let id of i5eIds){let bank=i5eBank(id);sizes.push(bank.length);for(let z of bank){let q=i5eQuestion(-1,id,z.op,'calc',z.a,z.b),[a,b]=[z.a,z.b],n=a[0]*b[1]+(z.op==='+'?1:-1)*b[0]*a[1],d=a[1]*b[1];if(!validQuestion(q)||q.answer[0]*d!==n*q.answer[1]||!assess(q,{draft:fs(q.answer)}).ok)throw Error(JSON.stringify(z));coverage.add(z.skill);coverage.add('sign:'+Math.sign(n));if(z.dec)coverage.add('places:'+Math.max(i4dPlaces(a),i4dPlaces(b)));else coverage.add('den:'+((a[1]===b[1])?'equal':a[1]%b[1]===0||b[1]%a[1]===0?'multiple':gcd(a[1],b[1])===1?'coprime':'other'))}}return sizes.every(n=>n>1000)&&i5eSkills().every(v=>coverage.has(v[0]))&&['sign:-1','sign:0','sign:1','places:1','places:2','places:3','den:equal','den:multiple','den:coprime','den:other'].every(v=>coverage.has(v))})()"
  ],
  [
    "Generación real: tres familias y trece modos, textos y datos válidos",
    "(()=>{state=fresh();for(let id of i5eIds)for(let w=-1;w<12;w++){state.plain=w<0;state.prefs=w<0?[]:[w];for(let j=0;j<20;j++){let q=make(id,w);if(q.world!==w||!validQuestion(q))return false;for(let l of ['es','en']){state.lang=l;if(/undefined|NaN|Infinity/.test(q.ask.join(' ')+workedHTML(q)+i5ePicture(q,true)))return false}}}return true})()"
  ],
  [
    "Denominadores alternativos, equivalencias y forma",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'add','+','den',F(1,2),F(1,3)),r=i5eQuestion(-1,'add','+','numerator',F(2,3),F(1,4)),c=i5eQuestion(-1,'add','+','calc',F(1,2),F(1,3));return ['6','12','18','24'].every(v=>assess(q,{draft:v}).ok)&&['4','-6','0','7','6,5'].every(v=>!assess(q,{draft:v}).ok)&&assess(r,{draft:'8'}).ok&&assess(r,{draft:'8/12'}).invalid&&assess(c,{draft:'10/12'}).ok&&i5eDenLab().includes('También sirve')})()"
  ],
  [
    "Decimal exacto, ceros, reagrupación y signos",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'decadd','−','calc',F(23,10),F(45,100)),r=i5eQuestion(-1,'decadd','+','calc',F(-105,1000),F(-2,10)),a=i5eQuestion(-1,'decadd','+','calc',F(95,100),F(17,100));return eq(q.answer,F(185,100))&&assess(q,{draft:'1.85'}).ok&&assess(q,{draft:'185/100'}).ok&&i5ePicture(q,true).includes('Reagrupa')&&i5ePicture(a,true).includes('llevamos')&&eq(r.answer,F(-305,1000))&&i5ePicture(r,true).includes('signo negativo')&&!i5ePicture(q,false).includes('1,85')})()"
  ],
  [
    "Barras de varias unidades, recta y ayuda intermedia",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'add','+','calc',F(3,4),F(1,2)),r=i5eQuestion(-1,'sub','−','calc',F(-1,2),F(-3,4));return i5ePicture(q,true).includes('Unidad 2')&&i5ePicture(r,true).includes('Cada división vale')&&i5ePicture(q,false).includes('Comprobar estas equivalencias')&&!questionHTML(q,item(q),'auto').includes('Comprobar estas equivalencias')&&!questionHTML(q,item(q),'auto').includes('i5e-help')&&questionHTML(q,item(q),'practice').includes('i5e-help')})()"
  ],
  [
    "Novedad por operandos, no tema, modo ni orden de suma",
    "(()=>{state=fresh();let a=i5eQuestion(-1,'add','+','calc',F(2,3),F(1,4)),b=i5eQuestion(4,'add','+','calc',F(1,4),F(2,3)),c=i5eQuestion(-1,'add','+','numerator',F(2,3),F(1,4)),k=JSON.stringify(['math2','add','num',['+',F(1,4),F(2,3)]]);record('add').practiced.push(k);return a.signature===b.signature&&a.signature===c.signature&&i5eHistoryKey('add',k)===a.signature&&seenInHistory(a)&&seenInHistory(c)&&i5eQuestion(-1,'sub','−','calc',F(1,4),F(2,3)).signature!==i5eQuestion(-1,'sub','−','calc',F(2,3),F(1,4)).signature})()"
  ],
  [
    "Desafío: dos rondas, seis destrezas y sin dominio prematuro",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let t=0;t<2;t++){start(12,'auto');let s=state.work[state.active];if(s.items.length!==3)return false;for(let j=0;j<3;j++){s.index=j;let x=current();x.draft=fs(x.q.answer);check();if(!x.ok||x.hints)return false}s.index=3;if(i5eGoal().total!==3*(t+1)||mastered(12)!==(t===1))return false}return validState(state)})()"
  ],
  [
    "Ayuda, modalidad intermedia y práctica no acreditan dominio",
    "(()=>{state=fresh();let fixtures=[['calc',1,'auto'],['den',0,'auto'],['calc',0,'practice']];for(let j=0;j<fixtures.length;j++){let [m,hints,mode]=fixtures[j],q=i5eQuestion(-1,'add','+',m,F(2+j,7),F(1,4)),x=item(q);Object.assign(x,{ok:true,attempts:1,finished:true,hints});evidence(x,mode)}return !record('add').auto.length&&i5eGoal().total===0})()"
  ],
  [
    "Migración prospectiva de objetivo completo y parcial",
    "(()=>{state=fresh();for(let [id,op] of [['add','+'],['sub','−'],['decadd','+']]){let r=record(id);r.auto.push(JSON.stringify(['math2',id,'num',[op,F(1,2),F(1,4)]]));r.first=r.last=Date.now()}let old=JSON.parse(JSON.stringify(state));delete old.additiveMasteryV;delete old.additiveLegacyMastered;state=migrateSave(old);if(!mastered(12)||!state.additiveLegacyMastered||i5eGoal().total!==3||!validState(state))return false;delete old.records.decadd;delete old.additiveMasteryV;delete old.additiveLegacyMastered;state=migrateSave(old);return !mastered(12)&&i5eGoal().total===2&&validState(state)})()"
  ],
  [
    "Microlección, ejemplo independiente, borrador y refuerzo",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let id of i5eIds){teaching(id);let l=state.lessons[id],z=i5eData(l.item.q);if(!z||!i5eData(l.example)||z.skill!==i5eData(l.example).skill||i5eSame(id,l.item.q.signature,l.example.signature))return false;l.item.draft='1/';let sig=l.item.q.signature;state.lang='en';render();if(current().draft!=='1/'||current().q.signature!==sig)return false;state.lang='es';render()}return validState(state)})()"
  ],
  [
    "Formato y unidades, respuesta equivalente y feedback",
    "(()=>{state=fresh();let q=i5eQuestion(0,'sub','−','calc',F(3,4),F(1,3)),r=i5eQuestion(-1,'add','+','calc',F(2,3),F(1,4));return i5eUnit(q)==='m'&&assess(q,{draft:'5/12 m'}).ok&&assess(q,{draft:'5/12 cm'}).invalid&&assess(q,{draft:'10/24'}).ok&&i5eFeedback(r,{draft:'3/7',ok:false})[0].includes('denominadores')&&i5eFeedback(r,{draft:'3/12',ok:false})[0].includes('numeradores')})()"
  ],
  [
    "Guardado: datos manipulados, temática y conservación de destreza",
    "(()=>{state=fresh();state.onboard=true;state.prefs=[4];start(12,'auto');let x=current(),q=x.q,z=i5eData(q);if(!validQuestion(q)||validQuestion({...q,answer:F(99)})||validQuestion({...q,op:z.op==='+'?'−':'+'}))return false;state.prefs=[7];let y=replacementItem(x);if(y.q.world!==7||i5eData(y.q).skill!==z.skill)return false;x.draft='1/';let saved=JSON.parse(JSON.stringify(state));state=migrateSave(saved);return current().draft==='1/'&&current().q.signature===q.signature&&validState(state)})()"
  ]
];
cases.push(...[
  [
    "I5e-R2 · Dos equivalencias independientes en pistas y soluciones intermedias",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'add','+','calc',F(2,3),F(1,4)),h=i5ePicture(q,false);return !h.includes(' · ')&&(h.match(/<p>/g)||[]).length===4&&h.includes('</p><p>')&&h.includes('Comprobar estas equivalencias')})()"
  ],
  [
    "I5e-R3 · Justificar el denominador elegido antes de mostrar el mínimo, incluso en repaso",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'add','+','den',F(1,2),F(1,3)),x=item(q);x.draft='12';x.ok=true;x.seenBefore=true;let w=workedHTML(q,x);if(!feedback(q,x).includes('12 es múltiplo de 2 y de 3')||!feedback(q,x).includes('repaso')||w.indexOf('12 = 2')<0||w.indexOf('12 = 2')>w.indexOf('El menor denominador común es 6'))return false;state.lang='en';return feedback(q,x).includes('12 is a multiple of 2 and 3')&&workedHTML(q,x).includes('The least common denominator is 6')})()"
  ],
  [
    "I5e-R4 · Ejemplos decimales no triviales y con distinta precisión",
    "(()=>{state=fresh();for(let skill of ['decimalAdd','decimalSub'])for(let i=0;i<60;i++){let q=i5eLessonQuestion('decadd',[],skill),z=i5eData(q);if(z.skill!==skill||!z.a[0]||!z.b[0]||Math.max(i4dPlaces(z.a),i4dPlaces(z.b))!==2||i4dPlaces(z.a)===i4dPlaces(z.b))return false}return true})()"
  ],
  [
    "I5e-R5 · Recursos plegables, ayuda específica ausente del desafío",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'add','+','calc',F(2,3),F(1,4)),x=item(q),p=questionHTML(q,x,'practice'),c=questionHTML(q,x,'auto');return p.includes('<details class=\"i5e-resources\">')&&p.includes('Recursos de fracciones')&&p.includes('i5e-help')&&c.includes('equivlab')&&!c.includes('i5e-help')})()"
  ],
  [
    "I5e-R6 · Signos, opuesto y valor absoluto sin resultado prematuro",
    "(()=>{state=fresh();let q=i5eQuestion(-1,'decadd','−','calc',F(23,10),F(45,100)),same=i5eQuestion(-1,'decadd','+','calc',F(-3,10),F(-7,100)),zero=i5eQuestion(-1,'decadd','+','calc',F(-3,10),F(3,10));let a=i5ePicture(q,false),b=i5ePicture(same,true),c=i5ePicture(zero,true);return a.includes('suma del opuesto')&&a.includes('signos distintos')&&!a.includes('1,85')&&b.includes('mismo signo')&&b.includes('signo negativo')&&c.includes('resultado es cero')})()"
  ]
]);
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
