// node --test auditoria/scripts/i3d_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}});
}
const cases=[
  [
    "Caminos: 12 dimensiones en 13 contextos, enumeración de secuencias",
    "(()=>{let keys=new Set();for(let w=-1;w<12;w++)for(let a=2;a<=5;a++)for(let b=2;b<=4;b++){let q=routesQ(w,a,b);q.id='routes';q.signature=coreSig(q);let n=0;function rec(x,y){if(x===a&&y===b){n++;return}if(x<a)rec(x+1,y);if(y<b)rec(x,y+1)}rec(0,0);if(!validQuestion(q)||val(q.answer)!==n||!assess(q,{draft:String(n)}).ok||!routeGreetingWorked(q).formula.endsWith('= '+n))throw Error(a+','+b);keys.add(q.signature)}return keys.size===12})()"
  ],
  [
    "Caminos guiados: anotaciones sin resolver, desafío solo cuadrícula",
    "(()=>{state=fresh();state.onboard=true;start(3,'practice','routes');let q=routesQ(-1,3,2);q.id='routes';q.signature=coreSig(q);state.work[state.active].items[0]=item(q);render();let x=current();x.routeNotes=Array(12).fill('');x.routeNotes[5]='2';render();if(!app.innerHTML.includes('data-route-note=\"5\"')||!validState(state)||!startedItem(x))throw Error('notes');x.draft='10';check();if(!x.ok||record('routes').auto.length)throw Error('practice');start(3,'auto');let e=routesQ(-1,4,3);e.id='routes';e.signature=coreSig(e);state.work[state.active].items[0]=item(e);render();if(app.innerHTML.includes('data-route-note')||!app.innerHTML.includes('i3d-route-grid'))throw Error('challenge');current().draft='35';check();return current().ok&&record('routes').auto.length===1&&validState(state)})()"
  ],
  [
    "Saludo: cinco fases, sin regla antes de generalizar y aplicación",
    "(()=>{state=fresh();state.onboard=true;startExplore(3);let s=state.work['explore:3'];if(s.items.length!==5||!validState(state))throw Error('schema');for(let i=0;i<5;i++){s.index=i;render();let x=current(),d=routeGreetingData(x.q);if(i<3){if(!app.innerHTML.includes('data-greet-mark')||app.innerHTML.includes('n × (n − 1)')||d.n!==i+3)throw Error('premature');x.greetMarks=[0];x.draft=String(greetTotal(d.n))}else if(i===3){if(!app.innerHTML.includes('Resultados de la investigación'))throw Error('table');x.draft=String(x.q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(x.q.correct)))}else x.draft='66';check();if(!x.ok||!validState(state))throw Error('check '+i);if(i<3&&app.innerHTML.includes('n × (n − 1)'))throw Error('early rule')}s.index=5;render();return state.explored.includes(3)&&!record('pairrule').auto.length&&validState(state)})()"
  ],
  [
    "Saludos: enumeración de parejas, contextos y explicación",
    "(()=>{for(let w=-1;w<12;w++)for(let n=7;n<=16;n++){let q=greetingQ(w,n);q.id='pairrule';q.signature=coreSig(q);if(!validQuestion(q)||greetingPairs(n).length!==val(q.answer)||!assess(q,{draft:String(greetingPairs(n).length)}).ok)throw Error(n)}return greetingPairs(5).length===10&&greetGraph(5,[0,1]).includes('A–B, A–C')})()"
  ],
  [
    "Validación de anotaciones y marcas; rotación de rutas sin doble dominio",
    "(()=>{state=fresh();state.onboard=true;let q=routesQ(-1,2,3);q.id='routes';q.signature=coreSig(q);let x=item(q);x.routeNotes=Array(12).fill('');x.routeNotes[0]='1';if(validItem(x))return false;x.routeNotes[0]='';x.routeNotes[4]='2';if(!validItem(x))return false;let g=greetingQ(-1,3,true);g.id='pairrule';g.signature=coreSig(g);let y=item(g);y.greetMarks=[0,0];if(validItem(y))return false;y.greetMarks=[0,2];if(!validItem(y))return false;record('routes').practiced.push(q.signature);let p=routesQ(-1,3,2);p.id='routes';p.signature=coreSig(p);return seenInHistory(p,item(p))&&avoidFor('routes').includes(p.signature)})()"
  ],
  [
    "Exploración anterior de tres preguntas conserva esquema; microlecciones nuevas independientes",
    "(()=>{state=fresh();state.onboard=true;let p=pairQ(-1,false,4,false);p.id='pairs';p.signature=coreSig(p);let a=Q('Añade una persona','Add one person',4,'4','4','Suma','Add',{mathData:['additional',4],world:-1});a.id='pairrule';a.signature=coreSig(a);let b=greetingRuleQ();b.id='pairrule';b.signature=coreSig(b);state.work['explore:3']={mode:'explore',objective:3,items:[item(p),item(a),item(b)],index:1,created:Date.now()};if(!validState(state))return false;for(let id of ['routes','pairrule']){teaching(id);let l=state.lessons[id];if(l.example.signature===l.item.q.signature||!validState(state))return false}return true})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
