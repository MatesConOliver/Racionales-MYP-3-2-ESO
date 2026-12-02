// node --test auditoria/scripts/i3b_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}});
}
const cases=[
  [
    "Códigos: 42 estructuras, 13 contextos, peor caso y cero inicial",
    "(()=>{let keys=new Set(),count=0;for(let w=-1;w<12;w++)for(let a=4;a<=10;a++)for(let b=2;b<=4;b++)for(let repeat of [false,true])for(let worst of [false,true]){let q=codeQ(w,a,b,repeat,worst);q.id='code';q.signature=coreSig(q);let digits=Array.from({length:a},(_,i)=>i),r=0;function rec(chosen){if(chosen.length===b){r++;return}for(let x of digits)if(repeat||!chosen.includes(x))rec([...chosen,x])}rec([]);if(!validQuestion(q)||val(q.answer)!==r||!q.ask[0].includes('Puede empezar por 0')||!assess(q,{draft:String(r)}).ok)throw Error(JSON.stringify(q));keys.add(q.signature);count++}return keys.size===42&&count===1092})()"
  ],
  [
    "Parejas e ida y vuelta: 56 estructuras en 13 mundos, oráculo por enumeración",
    "(()=>{let keys=new Set();for(let w=-1;w<12;w++)for(let n=3;n<=16;n++)for(let d of [false,true])for(let diagnose of [false,true]){let q=pairQ(w,d,n,diagnose);q.id=d?'double':'pairs';q.signature=coreSig(q);let count=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(d?i!==j:j>i)count++;let answer=diagnose?String(q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct))):String(count);if(!validQuestion(q)||!assess(q,{draft:answer}).ok||!countWorked(q).formula.endsWith('= '+count))throw Error(JSON.stringify(q));keys.add(q.signature)}return keys.size===56})()"
  ],
  [
    "Firmas históricas: ni tema ni peor caso generan una firma nueva",
    "(()=>{for(let w=-1;w<12;w++){let q=codeQ(w,10,3,false,true);q.id='code';if(coreSig(q)!==JSON.stringify(['math2','code','num',[10,3]]))return false;for(let d of [false,true]){let p=pairQ(w,d,8,false);p.id=d?'double':'pairs';if(coreSig(p)!==JSON.stringify(['math2',p.id,'num',[8]]))return false}}return true})()"
  ],
  [
    "Errores típicos de códigos, parejas, encuentros y ambigüedad",
    "(()=>{let q=codeQ(-1,10,3,false,true);q.id='code';let p=pairQ(-1,false,8,false);p.id='pairs';let d=pairQ(-1,true,6,false);d.id='double';return tr(seqPairFeedback(q,{draft:'1000',ok:false})).includes('repetidas')&&tr(seqPairFeedback(q,{draft:'648',ok:false})).includes('empiezan por 0')&&tr(seqPairFeedback(q,{draft:'719',ok:false})).includes('peor caso')&&tr(seqPairFeedback(p,{draft:'56',ok:false})).includes('dos veces')&&tr(seqPairFeedback(d,{draft:'36',ok:false})).includes('consigo mismo')&&tr(seqPairFeedback(d,{draft:'15',ok:false})).includes('cada sentido')})()"
  ],
  [
    "Microlecciones nuevas: ejemplo independiente, apoyo graduado y reintento",
    "(()=>{state=fresh();state.onboard=true;teaching('code');let l=state.lessons.code,q=codeQ(-1,10,3,false,true);q.id='code';q.signature=coreSig(q);l.item=item(q);render();if(l.example.signature===q.signature||!app.innerHTML.includes('i3b-slots')||!app.innerHTML.includes('i3-example'))throw Error('example');current().draft='1000';check();if(!app.innerHTML.includes('repetidas'))throw Error('feedback');giveHint();giveHint();state.lang='en';render();if(!app.innerHTML.includes('How many remain'))throw Error('hint');giveHint();let old=q.signature;retryLesson();return current().q.signature!==old&&!current().finished&&!record('code').auto.length&&validState(state)})()"
  ],
  [
    "Desafío numérico y análisis de error: sin dibujo previo, organizador no penaliza",
    "(()=>{state=fresh();state.onboard=true;start(1,'auto');let s=state.work[state.active];let q=pairQ(-1,true,6,true);q.id='double';q.signature=coreSig(q);s.items[0]=item(q);render();if(app.innerHTML.includes('i3b-pair-table')||app.innerHTML.includes('data-act=\"hint\"'))throw Error('revealed');let x=current();x.organizer='6 × 5';x.draft=String(q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct)));check();return x.ok&&record('double').auto.length===1&&x.hints===0&&app.innerHTML.includes('i3b-pair-table')&&validState(state)})()"
  ],
  [
    "Tabla: 12 elecciones ordenadas frente a 6 parejas, diagonal excluida",
    "(()=>{let p=pairQ(-1,false,4,false);p.id='pairs';let d=pairQ(-1,true,4,false);d.id='double';let a=seqPairVisual(p,true),b=seqPairVisual(d,true);return (a.match(/class=\"i3b-included\"/g)||[]).length===6&&(b.match(/class=\"i3b-included\"/g)||[]).length===12&&(a.match(/class=\"i3b-excluded\"/g)||[]).length===4})()"
  ],
  [
    "Novedad entre análisis y recuento con los mismos participantes",
    "(()=>{state=fresh();state.onboard=true;start(1,'auto');let w=state.work[state.active];let a=pairQ(-1,true,6,true),b=pairQ(-1,true,6,false);for(let q of [a,b]){q.id='double';q.signature=coreSig(q)}w.items=[item(a),item(b)];render();current().draft=String(a.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(a.correct)));check();if(record('double').auto.length!==1||!avoidFor('double').includes(b.signature))throw Error('alias');w.index=1;render();current().draft='30';check();if(!current().ok||!current().seenBefore||record('double').auto.length!==1)return false;teaching('pairs');let l=state.lessons.pairs,q=pairQ(-1,false,4,true),e=pairQ(-1,false,4,false);for(let p of [q,e]){p.id='pairs';p.signature=coreSig(p)}l.item=item(q);l.example=e;render();return sequencePairData(l.example).n!==4&&validState(state)})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
