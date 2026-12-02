// node --test auditoria/scripts/i3c_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}});
}
const cases=[
  [
    "Divisores: 36 números en 13 contextos, oráculo independiente",
    "(()=>{let keys=new Set();for(let w=-1;w<12;w++)for(let n of FACTOR_BANK){let q=factorsQ(w,n);q.id='factors';q.signature=coreSig(q);let p=primePowers(n),all=[1];for(let [a,e] of p)all=all.flatMap(v=>Array.from({length:e+1},(_,i)=>v*a**i));let pairs=factorPairs(n).flat(),d=[...new Set(pairs)].sort((a,b)=>a-b);if(!validQuestion(q)||JSON.stringify(all.sort((a,b)=>a-b))!==JSON.stringify(q.list)||JSON.stringify(d)!==JSON.stringify(q.list)||!assess(q,{draft:q.list.slice().reverse().join('; ')}).ok||p.reduce((r,[p,e])=>r*p**e,1)!==n)throw Error(n);keys.add(q.signature)}return keys.size===36})()"
  ],
  [
    "Rectángulos: enumeración por vértices, 36 orientaciones y 13 mundos",
    "(()=>{let keys=new Set();for(let w=-1;w<12;w++)for(let a=2;a<=7;a++)for(let b=2;b<=7;b++){let q=rectQ(w,a,b);q.id='rect';q.signature=coreSig(q);let r=0;for(let x=0;x<a;x++)for(let y=0;y<b;y++)for(let x2=x+1;x2<=a;x2++)for(let y2=y+1;y2<=b;y2++)r++;if(!validQuestion(q)||r!==val(q.answer)||!assess(q,{draft:String(r)}).ok||!factorRectWorked(q).formula.endsWith('= '+r))throw Error(a+','+b);keys.add(q.signature)}return keys.size===36})()"
  ],
  [
    "Divisores: sobrantes, olvidados, repetidos y cuadrados perfectos",
    "(()=>{let q=factorsQ(-1,36);q.id='factors';let a=tr(factorRectFeedback(q,{draft:'1 2 3 4 5 6 9 12 18 36',ok:false})),b=tr(factorRectFeedback(q,{draft:'1 2 3 4 6 6 9 12 18 36',ok:false})),c=tr(factorRectFeedback(q,{draft:'1 2 3 4 6 9 12 18',ok:false}));return a.includes('5 no divide')&&b.includes('repetidos')&&c.includes('Faltan')&&factorPairs(36).at(-1).join(',')==='6,6'&&!assess(q,{draft:'1 2 3 4 6 6 9 12 18 36'}).ok&&assess(q,{draft:'36, 18, 12, 9, 6, 4, 3, 2, 1'}).ok})()"
  ],
  [
    "Rectángulos: solo casillas, solo cuadrados y exclusión de cuadrados",
    "(()=>{let q=rectQ(-1,3,3);q.id='rect';return val(q.answer)===36&&tr(factorRectFeedback(q,{draft:'9'})).includes('1 × 1')&&tr(factorRectFeedback(q,{draft:'14'})).includes('solo los cuadrados')&&tr(factorRectFeedback(q,{draft:'22'})).includes('excluido los cuadrados')})()"
  ],
  [
    "Microlección de divisores: árbol, tabla de potencias y prueba guiada independiente",
    "(()=>{state=fresh();state.onboard=true;teaching('factors');let q=factorsQ(-1,72);q.id='factors';q.signature=coreSig(q);state.lessons.factors.item=item(q);render();let x=current();if(state.lessons.factors.example.signature===q.signature||!app.innerHTML.includes('i3c-prime-tree')||!app.innerHTML.includes('i3c-power-table')||!app.innerHTML.includes('i3c-factor'))throw Error('lesson');x.factorTrial=5;x.draft='1 2 3 4 6 8 9 12 18 24 36 72';check();return x.ok&&!record('factors').auto.length&&validState(state)&&primeTree(72).includes('72 = 2 × 36')&&factorTrialText(72,5).includes('resto 2')})()"
  ],
  [
    "Rectángulos: herramienta guiada, conservación de selección y desafío sin tabla",
    "(()=>{state=fresh();state.onboard=true;start(2,'practice','rect');let q=rectQ(-1,3,4);q.id='rect';q.signature=coreSig(q);state.work[state.active].items[0]=item(q);render();let x=current();x.rectPick=[2,2,1,2];render();if(!app.innerHTML.includes('i3c-pick-0')||!validState(state))throw Error('guide');x.draft='60';check();if(!x.ok||!app.innerHTML.includes('i3c-rect-table'))throw Error('result');start(2,'auto');let e=rectQ(-1,5,3);e.id='rect';e.signature=coreSig(e);state.work[state.active].items[0]=item(e);render();let y=current();if(app.innerHTML.includes('i3c-rect-table')||app.innerHTML.includes('i3c-pick-0')||!app.innerHTML.includes('i3c-grid'))throw Error('challenge');y.draft='90';check();return y.ok&&record('rect').auto.length===1&&validState(state)})()"
  ],
  [
    "Novedad de rectángulos rotados y firmas históricas",
    "(()=>{state=fresh();state.onboard=true;start(2,'auto');let w=state.work[state.active],a=rectQ(-1,2,5),b=rectQ(-1,5,2);for(let q of [a,b]){q.id='rect';q.signature=coreSig(q)}w.items=[item(a),item(b)];render();current().draft='45';check();if(record('rect').auto.length!==1||!avoidFor('rect').includes(b.signature))throw Error('alias');w.index=1;render();current().draft='45';check();return current().ok&&current().seenBefore&&record('rect').auto.length===1&&a.signature===JSON.stringify(['math2','rect','num',[2,5]])&&validState(state)})()"
  ],
  [
    "Validación de controles guardados y ejemplos ES/EN",
    "(()=>{let q=rectQ(-1,3,3);q.id='rect';q.signature=coreSig(q);let x=item(q);x.rectPick=[2,2,1,1];if(!validItem(x))return false;x.rectPick=[2,2,2,1];if(validItem(x))return false;let f=factorsQ(-1,72);f.id='factors';f.signature=coreSig(f);let y=item(f);y.factorTrial=99;if(validItem(y))return false;state.lang='en';return factorTrialText(72,5).includes('remainder 2')&&rectCountTable(3,3).includes('All rectangles')&&tr(factorRectHints(f)[0].text).includes('divides it exactly')})()"
  ],
  [
    "Posición del rectángulo: coordenadas visibles desde 1, límites y ajuste al cambiar tamaño",
    "(()=>{let q=rectQ(-1,3,4);q.id='rect';q.signature=coreSig(q);let x=item(q);for(let [i,v,want] of [[1,2,[2,2,0,0]],[2,2,[2,2,1,0]],[3,3,[2,2,1,2]],[0,3,[3,2,0,2]],[1,4,[3,4,0,0]]]){let next=rectMove(q,x,i,v);if(JSON.stringify(next)!==JSON.stringify(want))throw Error('move '+i+': '+JSON.stringify(next));x.rectPick=next;if(!validItem(x))throw Error('save')}return rectMove(q,x,2,2)===null&&rectMove(q,x,3,0)===null&&rectOptions(3,2).includes('value=\"2\" selected')&&rectExplorer(q,x).includes('id=\"i3c-position-grid\"')})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
