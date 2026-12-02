const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(html){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 let document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},storage=new Map(),localStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console","Math",html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}},Math)
}




const cases=[
  [
    "Generadores, mundo, traducciones y oráculo racional independiente",
    "(()=>{state=fresh();let coverage=new Set();for(let id of i6bIds)for(let w=-1;w<12;w++)for(let j=0;j<40;j++){state.plain=w<0;state.prefs=w<0?[]:[w];let q=make(id,w),z=i6bData(q);if(!z||!validQuestion(q)||q.world!==(id==='divcontext'?w:-1))throw Error(JSON.stringify(q));if(z.type==='num'){let [a,b]=[z.a,z.b],r=z.answer;if(id==='inverse'&&a[0]*r[0]!==a[1]*r[1])return false;if(id!=='inverse'&&z.m!=='full'&&a[0]*b[1]*r[1]!==b[0]*a[1]*r[0])return false;if(z.m==='full'&&r[0]!==Math.floor(a[0]*b[1]/(a[1]*b[0])))return false}for(let l of ['es','en']){state.lang=l;if(/NaN|Infinity|>undefined</.test(workedHTML(q)+i6bPicture(q,true)))throw Error('text '+JSON.stringify(q))};coverage.add(id+':'+z.m)}return ['inverse:calc','divzero:quotient','divzero:reciprocal','divide:calc','divcontext:full','divcontext:measure','divcontext:share','diverror:invert','diverror:both','diverror:opposite','diverror:sign','diverror:effect'].every(x=>coverage.has(x))})()"
  ],
  [
    "Cuatro casos del cero y elecciones únicas",
    "(()=>{state=fresh();for(let [m,a,b,correct] of [['quotient',F(0),F(5),'0'],['quotient',F(5),F(0),'No está definido'],['quotient',F(0),F(0),'No está definido'],['reciprocal',F(0),F(1),'No existe']]){let q=i6bQuestion(-1,'divzero',m,'f',a,b);if(!validQuestion(q)||q.correct[0]!==correct)return false}return !i6bSpec('divide','calc','f',F(1),F(0))&&!i6bSpec('inverse','calc','f',F(0),F(1))})()"
  ],
  [
    "Fracciones equivalentes, signo, decimales y divisor no unitario",
    "(()=>{state=fresh();let q=i6bQuestion(-1,'divide','calc','f',F(3,5),F(9,10)),d=i6bQuestion(-1,'divide','calc','d',F(24,10),F(6,10));return ['2/3','4/6','-2/-3'].every(draft=>assess(q,{draft}).ok)&&!assess(q,{draft:'2/0'}).ok&&assess(d,{draft:'4,0'}).ok&&workedHTML(d).includes('24 ÷ 6')&&eq(i6bQuestion(-1,'divide','calc','f',F(-3),F(-2)).answer,F(3,2))})()"
  ],
  [
    "Medida exacta, tramos completos y reparto con unidades",
    "(()=>{state=fresh();let a=F(5,2),b=F(2,3),m=i6bQuestion(0,'divcontext','measure','f',a,b),c=i6bQuestion(0,'divcontext','full','f',a,b),s=i6bQuestion(0,'divcontext','share','f',F(6),F(4));return eq(m.answer,F(15,4))&&eq(c.answer,F(3))&&assess(s,{draft:'1,5 cm'}).ok&&assess(s,{draft:'1,5 m'}).invalid&&i6bPicture(m,true).includes('<svg')&&!i6bPicture(m,false)})()"
  ],
  [
    "Lecciones, borrador e idioma",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let id of i6bIds){teaching(id);let l=state.lessons[id];if(!i6bData(l.example)||l.example.signature===l.item.q.signature||!app.innerHTML.includes('Ahora tú'))return false;l.item.draft=l.item.q.type==='choice'?'1':'1/';let d=l.item.draft;state.lang='en';render();if(current().draft!==d||!app.innerHTML.includes('Your turn'))return false;state.lang='es';render()}return validState(state)})()"
  ],
  [
    "Dominio en dos rondas: tres y dos, solo pendientes",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;for(let round=0;round<2;round++){start(16,'auto');let s=state.work[state.active];if(s.items.length!==3-round)return false;for(let j=0;j<s.items.length;j++){s.index=j;let x=current();x.draft=x.q.type==='choice'?String(x.q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(x.q.correct))):fs(x.q.answer);check();if(!x.ok)return false}s.index=s.items.length;render()}return mastered(16)&&validState(state)&&app.innerHTML.includes('Continuar al siguiente objetivo')})()"
  ],
  [
    "Investigación guardable, recta después de comprobar y sin dominio",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;startExplore(16);let s=state.work[state.active];if(s.items.length!==6||!validState(state))return false;for(let j=0;j<s.items.length;j++){s.index=j;let x=current();if(i6bData(x.q).m==='predict'&&( !i6bPicture(x.q,false).includes('<svg')||i6bPicture(x.q,false).includes('Inverso:')))return false;x.draft=x.q.type==='choice'?String(x.q.choices.findIndex(v=>JSON.stringify(v)===JSON.stringify(x.q.correct))):fs(x.q.answer);check();if(!x.ok||!validState(state))return false} s.index=s.items.length;render();return validState(state)&&state.explored.includes(16)&&!record('inverse').auto.length})()"
  ],
  [
    "Historial: cociente ordenado, representación equivalente, pregunta manipulada",
    "(()=>{state=fresh();let a=F(3,2),b=F(1,2),q=i6bQuestion(-1,'divide','calc','f',a,b),r=i6bQuestion(-1,'divide','calc','d',a,b);record('divide').practiced.push(JSON.stringify(['math2','divide','num',['÷',a,b]]));return q.signature===r.signature&&seenInHistory(q)&&q.signature!==i6bQuestion(-1,'divide','calc','f',b,a).signature&&!validQuestion({...q,answer:F(99)})&&validState(state)})()"
  ],
  [
    "Ayuda y repetición no acreditan dominio",
    "(()=>{state=fresh();let q=i6bQuestion(-1,'divide','calc','f',F(3,5),F(9,10)),x=item(q);Object.assign(x,{draft:'2/3',ok:true,attempts:1,hints:1,finished:true});evidence(x,'auto');let y=item(q);Object.assign(y,{draft:'2/3',ok:true,attempts:1,finished:true});evidence(y,'auto');return !record('divide').auto.length&&y.seenBefore&&!mastered(16)})()"
  ],
  [
    "Partidas históricas válidas y dominio conservado",
    "(()=>{state=fresh();for(let id of i6bIds){let q={...family[id].gen(-1),id};q.signature=coreSig(q);if(!validQuestion(q)||pedagogyFor(q))return false;record(id).auto.push(q.signature);record(id).first=record(id).last=Date.now()}return mastered(16)&&validState(state)})()"
  ],
  [
    "Predicción con recta sin solución y novedad de inversos mostrados",
    "(()=>{state=fresh();let a=F(2,3),p=i6bQuestion(-1,'inverse','predict','f',a),q=i6bQuestion(-1,'inverse','calc','f',a);if(i6bPicture(p,false).includes('Inverso:')||!i6bPicture(p,true).includes('Inverso:'))return false;record('inverse').practiced.push(p.signature);if(!seenInHistory(q)||!validState(state))return false;for(let i=0;i<30;i++){let items=i6bExploreItems(),a=i6bData(items[5].q).a;if(items.slice(0,5).some(x=>{let z=i6bData(x.q);return eq(z.a,a)||z.answer&&eq(z.answer,a)}))return false}return true})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));

test("I6b ajuste visual: tramos, resto exacto, etiquetas, unidades y ES/EN",()=>assert.equal(boot(html)(`(()=>{state=fresh();for(let w=-1;w<12;w++)for(let l of ['es','en']){state.lang=l;let u=i6bMeasureUnit(w),a=F(5,2),b=F(2,3),m=i6bQuestion(w,'divcontext','measure','f',a,b),c=i6bQuestion(w,'divcontext','full','f',a,b),exact=i6bQuestion(w,'divcontext','measure','f',F(2),b);let v=i6bPicture(m,true),p=i6bPicture(c,true),e=i6bPicture(exact,true);let width=Number(v.match(/data-part="remainder"[^>]*width="([^"]+)"/)?.[1]);let checks=[validQuestion(m),validQuestion(c),eq(m.answer,F(15,4)),eq(c.answer,F(3)),Math.abs(width-56)<1e-8,v.includes('1/2 '+u),p.includes('3/4'),workedHTML(c).includes('1/2 '+u),workedHTML(m).includes('3/4'),!e.includes('data-part="remainder"'),!i6bPicture(m,false)];if(checks.some(x=>!x))throw Error(JSON.stringify({w,l,checks,width,v,p,work:workedHTML(c)}))}return true})()`),true));
