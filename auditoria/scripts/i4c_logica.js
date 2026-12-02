// node --test auditoria/scripts/i4c_logica.js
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
    "Banco exhaustivo: cuatro familias y compatibilidad histórica; oráculo racional independiente",
    "(()=>{\n let counts={},types=new Set();\n for(let id of ['upbar','uparea','uptriangle','uptarget','uptransfer']){\n let bank=i4cBank(id),keys=new Set();for(let p of bank){let [a,b,g,shape,cond,c,d]=p,q=i4cQuestion(-1,id,...p),z=i4cData(q),x=item(q);\n if(!validQuestion(q)||!z||q.answer[0]*a*d!==g*b*c*q.answer[1])throw Error(JSON.stringify(q));\n if(z.area){x.cells=z.transform?Array.from({length:val(z.target)},(_,i)=>i):i4cModelCells(z);x.draft=String(x.cells.length)}else{if(z.transform)x.subdivision=z.target[1];x.draft=String(z.target[0]);}\n if(!assess(q,x).ok||!validItem(x))throw Error(JSON.stringify({q,x}));\n if(z.cells&&new Set(z.cells).size!==g)throw Error('area');\n if(z.id==='uptriangle'&&Number(shape.slice(3))**2!==2*g)throw Error('triangle');\n types.add(id+':'+cond+':'+(a<b?'proper':'improper'));keys.add(q.signature);\n }counts[id]=[bank.length,keys.size];\n }return Object.values(counts).every(([rows,unique])=>rows>=unique&&unique>30)&&types.size>=12;\n})()"
  ],
  [
    "Generador real: cuatro familias × 13 mundos × 80 muestras; representaciones ES/EN",
    "(()=>{\n let n=0;for(let id of activeSkills(5))for(let w=-1;w<12;w++)for(let i=0;i<80;i++){\n let q=make(id,w),z=i4cData(q);if(!z||!validQuestion(q)||q.world!==w||!pedagogyFor(q)||!q.ask.every(Boolean)||q.answer[0]*z.a*z.d!==z.g*z.b*z.c*q.answer[1])throw Error(JSON.stringify(q));\n for(let lang of ['es','en']){state.lang=lang;if(/NaN|undefined/.test(i4cGiven(q,item(q))))throw Error(id+' '+lang)}\n n++;\n }return n===4160;\n})()"
  ],
  [
    "La figura importa: misma fracción con magnitudes distintas, misma magnitud con fracciones distintas",
    "(()=>{\n let a=i4cQuestion(-1,'upbar',3,4,6,'strip','length'),b=i4cQuestion(-1,'upbar',3,4,9,'strip','length'),c=i4cQuestion(-1,'upbar',3,5,6,'strip','length');\n return [a,b,c].map(q=>q.answer[0]).join()==='8,12,10'&&new Set([a,b,c].map(q=>q.signature)).size===3&&!assess(b,{draft:'4'}).ok;\n})()"
  ],
  [
    "Particiones de área y triángulos: áreas reales y grupos numerados",
    "(()=>{\n for(let id of ['uparea','uptriangle'])for(let p of i4cBank(id)){\n let z=i4cData(i4cQuestion(-1,id,...p)),svg=i4cAreaPartition(z),groups=[...svg.matchAll(/dominant-baseline=\"central\"[^>]*>(\\d+)<\\/text>/g)].map(m=>Number(m[1])),unit=id==='uptriangle'?2:1;\n if(/NaN|undefined/.test(svg)||groups.length!==z.g*unit||new Set(groups).size!==z.a||groups.some(v=>groups.filter(w=>w===v).length!==z.k*unit))throw Error(JSON.stringify(z));\n if(id==='uptriangle'){let sum=[...svg.matchAll(/<polygon points=\"([^\"]+)\"/g)].reduce((n,m)=>{let p=m[1].split(' ').map(v=>v.split(',').map(Number));return n+Math.abs(p.reduce((a,[x,y],j)=>a+x*p[(j+1)%3][1]-y*p[(j+1)%3][0],0))/2;},0);if(sum!==z.g*1600)return false;}\n }return true;\n})()"
  ],
  [
    "Área libre y continuidad: formas distintas válidas, casillas aisladas solo si se permite",
    "(()=>{\n let q=i4cQuestion(-1,'uparea',3,4,6,'T6','area'),x={draft:'8',cells:[0,2,4,6,16,18,20,22]};\n if(!assess(q,x).ok||!assess(q,{draft:'8'}).ok||assess(q,{draft:'7'}).ok)return false;\n q=i4cQuestion(-1,'uparea',3,4,6,'T6','continuous');\n if(assess(q,x).ok||!i4cFeedback(q,x)[0].includes('Une todas')||!assess(q,{draft:'8'}).invalid)return false;\n x.cells=[0,1,2,3,4,5,6,7];return assess(q,x).ok&&!i4cConnected([7,8])&&i4cConnected([7,15,14]);\n})()"
  ],
  [
    "Inclusión y reducción: área correcta pero posición errónea",
    "(()=>{\n let q=i4cQuestion(-1,'uparea',3,4,6,'T6','include'),z=i4cData(q),x={draft:'8',cells:[0,1,2,3,4,5,6,7]};\n if(assess(q,x).ok||!i4cFeedback(q,x)[0].includes('conservar'))return false;\n x.cells=i4cModelCells(z);if(!assess(q,x).ok)return false;\n q=i4cQuestion(-1,'uparea',7,3,14,'L14','inside');z=i4cData(q);x={draft:'6',cells:[0,1,2,3,4,5]};\n if(assess(q,x).ok||!i4cFeedback(q,x)[0].includes('fuera'))return false;\n x.cells=z.cells.slice(-6);return assess(q,x).ok;\n})()"
  ],
  [
    "Subdivisión exacta: 5/3 → 3/4, particiones equivalentes y conservación de longitud",
    "(()=>{\n let q=i4cQuestion(-1,'uptarget',5,3,5,'strip','length',3,4);\n if(q.answer.join()!=='9,4'||assess(q,{draft:'2'}).ok||assess(q,{draft:'9/4'}).ok||!assess(q,{draft:'9',subdivision:4}).ok)return false;\n q=i4cQuestion(-1,'uptarget',3,5,6,'strip','length',1,4);for(let s of [2,4,6])if(!assess(q,{draft:String(5*s/2),subdivision:s}).ok)return false;\n state=fresh();state.onboard=true;start(5,'practice','uptarget');state.work[state.active].items[0]=item(q);let x=current();x.draft='2';i4cAction('i4c-sub',2);\n if(x.draft!=='4'||x.subdivision!==2||!validItem(x))return false;\n x.draft='5';i4cAction('i4c-sub',4);if(x.draft!=='10'||!assess(q,x).ok)return false;\n i4cAction('i4c-sub',3);return x.draft===''&&x.subdivision===3;\n})()"
  ],
  [
    "Transformación de áreas y décimos: no confundir unidad con objetivo; integrar quinta familia",
    "(()=>{\n let a=i4cQuestion(-1,'uptarget',7,5,14,'L14','area',3,10),b=i4cQuestion(-1,'uptarget',3,5,12,'T12','area',3,10);\n if(a.answer[0]!==3||b.answer[0]!==6||!assess(a,{draft:'3'}).ok||!assess(b,{draft:'6'}).ok||assess(b,{draft:'3'}).ok||assess(b,{draft:'20'}).ok)return false;\n let q=make('uptransfer',-1);return !!i4cData(q)?.transform&&i4cData(q).area&&validQuestion(q)&&owner('uptransfer')===5&&activeSkills(5).length===4&&i4cSolution(b).includes('Una construcción de la fracción buscada');\n})()"
  ],
  [
    "Feedback diferenciado: seis errores típicos",
    "(()=>{\n let q=i4cQuestion(-1,'uparea',7,5,14,'L14','area'),e=[14,2,5,12,9,16].map(n=>i4cFeedback(q,{draft:String(n)})[0]);\n return new Set(e).size===6&&e[0].includes('figura inicial')&&e[1].includes('1/5')&&e[2].includes('una casilla')&&e[3].includes('diferencia')&&e[4].includes('cerca')&&e[5].includes('menor');\n})()"
  ],
  [
    "Soluciones visuales: partición, segunda pista sin resultado, escala fija y subdivisión",
    "(()=>{\n let q=i4cQuestion(-1,'uparea',4,9,12,'T12','include'),h=i4cSolution(q,2),s=i4cSolution(q);\n if(!h.includes('grupos de igual área')||h.includes('Unidad completa')||!s.includes('Una construcción posible'))return false;\n q=i4cQuestion(-1,'uptarget',5,3,5,'strip','length',3,4);\n if(i4cHints(q).length!==2||i4cSolution(q,2).includes('Fracción buscada')||!i4cSolution(q).includes('Unidad subdividida'))return false;\n let a=i4cStripSVG(i4cData(q),5,1),b=i4cStripSVG(i4cData(q),5,4),width=s=>[...s.matchAll(/<rect x=\"[^\"]+\" y=\"[^\"]+\" width=\"([^\"]+)\"/g)].reduce((n,m)=>n+Number(m[1]),0);return Math.abs(width(a)-width(b))<1e-8;\n})()"
  ],
  [
    "Microlecciones: ejemplos independientes, pistas, solución y reintento sin dominio",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;\n for(let id of activeSkills(5)){teaching(id);let x=current(),l=state.lessons[id],z=i4cData(x.q),e=i4cData(l.example);\n if(!z||!e||x.q.signature===l.example.signature||z.condition!==e.condition||!app.innerHTML.includes('i2b-worked')||app.innerHTML.includes('data-act=\"hint\"'))throw Error('example '+id);\n x.draft='0';x.cells=[];check();if(x.ok||x.finished)return false;\n giveHint();giveHint();giveHint();if(!x.finished||x.ok||record(id).auto.length||!app.innerHTML.includes('i4c-model'))return false;\n let sig=x.q.signature;retryLesson();if(current().finished||current().q.signature===sig||!validState(state))return false;\n }return true;\n})()"
  ],
  [
    "Desafío: cuatro destrezas, geometría y subdivisión obligatorias; dominio sin ayuda",
    "(()=>{\n for(let round=0;round<12;round++){state=fresh();state.onboard=true;state.plain=true;start(5,'auto');let s=state.work[state.active];if(s.items.map(x=>x.q.id).join()!=='upbar,uparea,uptarget,uptriangle')return false;\n for(let j=0;j<4;j++){s.index=j;render();let x=current(),q=x.q,z=i4cData(q);\n if(!z||x.seenBefore||app.innerHTML.includes('data-act=\"hint\"')||!validState(state)||q.id==='uparea'&&z.condition==='area'||q.id==='uptarget'&&z.target[1]===1)return false;\n if(z.area){x.cells=i4cModelCells(z);x.draft=String(x.cells.length)}else{if(z.transform)x.subdivision=z.target[1];x.draft=String(z.target[0]);}\n if(round===0&&j===2)x.draft='0';check();\n if(round===0&&j===2){if(x.ok||!x.finished||record(q.id).auto.length)return false}else if(!x.ok||!x.finished)return false;\n if(j<3&&mastered(5)||!validState(state))return false;\n }if(mastered(5)!==(round!==0))return false;\n }return true;\n})()"
  ],
  [
    "Migración prospectiva: objetivo histórico de cinco familias y progreso parcial",
    "(()=>{\n state=fresh();for(let id of objectives[5][2])record(id).auto=['old-'+id];let legacy=JSON.parse(JSON.stringify(state));delete legacy.upMasteryV;delete legacy.upLegacyMastered;\n let partial=JSON.parse(JSON.stringify(legacy));partial.records.uptransfer.auto=[];state=migrateSave(partial);\n if(mastered(5)||state.upLegacyMastered||goalDetails(5).missing.join()!=='uparea,uptarget')return false;\n record('uparea').auto.push(i4cQuestion(-1,'uparea',3,4,6,'T6','area').signature);if(mastered(5)||goalDetails(5).missing.length!==2)return false;\n record('uparea').auto.push(i4cQuestion(-1,'uparea',3,4,6,'T6','include').signature);record('uptarget').auto.push(i4cQuestion(-1,'uptarget',5,3,5,'strip','length',3,4).signature);\n if(!mastered(5)||!validState(state))return false;\n state=migrateSave(legacy);return state.upLegacyMastered&&mastered(5)&&record('uptransfer').auto.join()==='old-uptransfer';\n})()"
  ],
  [
    "Identidad matemática y alias históricos, incluida transformación de áreas",
    "(()=>{\n state=fresh();let a=i4cQuestion(7,'uparea',3,4,6,'T6','area'),b=i4cQuestion(5,'uparea',3,4,6,'L6','area'),c=i4cQuestion(-1,'uparea',6,8,6,'T6','area');\n if(a.signature!==b.signature||a.signature!==c.signature)return false;\n record('uparea').practiced.push(JSON.stringify(['math2','uparea','build',[3,4,6,1,1]]));\n if(!item(a).seenBefore||!avoidFor('uparea').includes(a.signature)||item(i4cQuestion(-1,'uparea',3,4,6,'T6','include')).seenBefore)return false;\n let q=i4cQuestion(-1,'uptarget',7,5,14,'L14','area',3,10);record('uptransfer').auto.push(JSON.stringify(['math2','uptransfer','build',[7,5,14,3,10]]));\n return item(q).seenBefore&&avoidFor('uptarget').includes(q.signature);\n})()"
  ],
  [
    "Cuatro investigaciones: predicción, reintentos, reconstrucción, subdivisión, síntesis y transferencia",
    "(()=>{\n state=fresh();state.onboard=true;startExplore(5);\n for(let i=0;i<4;i++){let z=state.upLab,c=i4cLabCase(i),a=c.z;if(!validState(state)||z.sample!==i||z.step!==0||app.innerHTML.includes('i4c-lanswer'))return false;\n i4cLabAction('i4c-lpred',1);i4cLabAction('i4c-lcheck');z.draft='0';i4cLabAction('i4c-lcheck');if(z.step!==1||!z.tried)return false;\n z.draft=String(a.k);i4cLabAction('i4c-lcheck');z.draft=String(a.whole);i4cLabAction('i4c-lcheck');\n if(z.step!==3||!validState(state))return false;\n if(!a.area&&c.result[1]>1){z.draft=String(c.result[0]);i4cLabAction('i4c-lcheck');if(z.step!==3)return false;i4cLabAction('i4c-lsub',c.result[1]);}\n z.draft=String(c.result[0]);i4cLabAction('i4c-lcheck');i4cLabAction('i4c-lrule',2);i4cLabAction('i4c-lcheck');if(z.step!==4)return false;\n i4cLabAction('i4c-lrule',0);i4cLabAction('i4c-lcheck');z.draft=String(c.transferQ.answer[0]);i4cLabAction('i4c-lcheck');\n if(z.step!==6||!validState(state)||mastered(5)||!studied(5)||state.explored.filter(j=>j===5).length!==1||!seenInHistory(c.q))return false;\n if(i<3)i4cLabAction('i4c-lnew');\n }return true;\n})()"
  ],
  [
    "Cambio de gustos: conservar borrador, geometría y necesidad de subdividir",
    "(()=>{\n state=fresh();state.onboard=true;state.prefs=[7];start(5,'auto');let s=state.work[state.active],x=current();x.draft='2';let snap=JSON.stringify(x),cond=i4cData(s.items[1].q).condition;\n state.lang='en';state.prefs=[5];render();\n return JSON.stringify(current())===snap&&s.items.slice(1).every(x=>x.q.world===5)&&i4cData(s.items[1].q).condition===cond&&s.items[2].q.answer[1]>1&&validState(state);\n})()"
  ],
  [
    "Guardado anidado: rechazar fase, resultados, subdivisión, celdas y datos inválidos",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;start(5,'practice','uparea');let key=state.active;state.work[key].items[0]=item(i4cQuestion(-1,'uparea',3,4,6,'T6','include'));current().cells=[1,2];current().draft='2';startExplore(5);let snap=JSON.stringify(state);\n for(let code of ['s.upLab.step=6','s.upLab.sample=9','s.upLab.pred=4','s.upLab.results[0]=[1,1]','s.upLab.sub=4','s.upLegacyMastered=true','delete s.upMasteryV','s.work[key].items[0].q.answer=[3,1]','s.work[key].items[0].cells=[48,2]','s.work[key].items[0].draft=\"3\"','s.work[key].items[0].subdivision=2']){\n let s=JSON.parse(snap);eval(code);try{migrateSave(s);return false}catch{}\n }return JSON.stringify(state)===snap&&validState(state);\n})()"
  ],
  [
    "Exploración histórica a medias: recuperar sin sustituir sus preguntas",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;let items=exploreItems(5);state.work['explore:5']={mode:'explore',objective:5,items,index:0,created:Date.now()};items[0].draft='2';let snap=JSON.stringify(items);startExplore(5);\n return state.screen==='exercise'&&state.active==='explore:5'&&JSON.stringify(state.work['explore:5'].items)===snap&&validState(state);\n})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));

test('Arranque simulado desde el almacenamiento: investigación I4c, idioma, partición, borrador e independencia de I4a/I4b',()=>{
 const store=new Map(), first=boot(html,store);
 first(`(()=>{state=fresh();state.onboard=true;state.plain=true;start(5,'practice','upbar');current().draft='3';state.equivInvestigation=newI4aInvest(0);state.unitLab=newI4bLab(0);startExplore(5);i4cLabAction('i4c-lpred',2);i4cLabAction('i4c-lcheck');state.upLab.draft='1';i4cLabAction('i4c-lcheck');state.upLab.draft='3';i4cLabAction('i4c-lcheck');i4cLabAction('i4c-lsub',4);state.upLab.draft='8';state.lang='en';render();return validState(state)})()`);
 const before=first("JSON.stringify([state.upLab,state.upLabSeen,state.equivInvestigation,state.unitLab,state.work['practice:family:upbar']])"), restarted=boot(html,store);
 assert.equal(restarted("state.screen"),"uplab");
 assert.equal(restarted("state.lang"),"en");
 assert.equal(restarted("JSON.stringify([state.upLab,state.upLabSeen,state.equivInvestigation,state.unitLab,state.work['practice:family:upbar']])"),before);
 assert.equal(restarted("app.innerHTML.includes('Build another fraction') && screenName()==='Explore: rebuild a whole' && validState(state)"),true);
});

for(const [name,code] of [
  [
    "Presentación de longitud: escala basada en dato público, límites originales y respuesta única",
    "(()=>{\n let q=i4cQuestion(-1,'uptarget',5,3,5,'strip','length',3,4),z=i4cData(q),x=item(q);\n let first=i4cStripSVG(z,5,1),sub=i4cStripSVG(z,5,4),answer=i4cStripSVG(z,9/4,4);\n let widths=h=>[...h.matchAll(/<rect x=\"[^\"]+\" y=\"[^\"]+\" width=\"([^\"]+)\"/g)].map(m=>Number(m[1]));\n let w=widths(first)[0];\n if(widths(first).length!==5||widths(sub).length!==20||widths(answer).length!==9||widths(sub).some(n=>Math.abs(n*4-w)>1e-8)||widths(answer).some(n=>Math.abs(n*4-w)>1e-8))return false;\n if((sub.match(/class=\"i4c-original-line\"/g)||[]).length!==6)return false;\n let solution=i4cSolution(q),input=i4cInput(q,x);\n if(widths(solution)[0]!==w||!solution.includes('Unidad subdividida')||(input.match(/id=\"i4c-preview\"/g)||[]).length!==1||input.includes('data-act=\"i4c-end\"')||!input.includes('id=\"buildrange\"'))return false;\n return i4cLengthScale(z)===i4cLengthScale({...z,whole:24,target:[19,1]})&&i4cStripSVG(z,0,1).includes('>0</text>');\n})()"
  ],
  [
    "Investigación y triángulo: modelo compacto, sin duplicados ni resultado prematuro",
    "(()=>{\n state=fresh();state.onboard=true;startExplore(5);let l=state.upLab;\n i4cLabAction('i4c-lpred',2);i4cLabAction('i4c-lcheck');l.draft='1';i4cLabAction('i4c-lcheck');l.draft='3';i4cLabAction('i4c-lcheck');i4cLabAction('i4c-lsub',4);l.draft='9';\n let h=i4cLabHTML(),z=i4cLabCase(0).z,unit=i4cSolution(i4cLabCase(0).q,3,4);\n let widths=h=>[...h.matchAll(/<rect x=\"[^\"]+\" y=\"[^\"]+\" width=\"([^\"]+)\"/g)].map(m=>Number(m[1]));\n if((h.match(/class=\"i4c-model\"/g)||[]).length!==1||(h.match(/class=\"i4c-length-svg\"/g)||[]).length!==2||widths(unit).some(w=>Math.abs(w-i4cLengthScale(z)/4)>1e-8)||h.includes('Fracción buscada'))return false;\n let q=i4cQuestion(-1,'uptriangle',2,3,8,'tri4','area'),s=i4cSolution(q);\n return s.includes('i4c-partition')&&!s.includes('i4c-length-svg')&&s.includes('Una construcción posible')&&(s.match(/<polygon /g)||[]).length===16&&validState(state);\n})()"
  ]
])test(name,()=>assert.equal(boot(html)(code),true));
