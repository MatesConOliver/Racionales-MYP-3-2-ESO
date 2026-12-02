// node --test auditoria/scripts/i4d_logica.js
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
    "Banco completo: cuatro familias, oráculo racional y redondeo por enteros",
    "(()=>{\n let counts={},expectedFactors=[60,60,100,1000,1000,1000,100];\n for(let id of ['decimal','unit','percent','recurring']){\n  let bank=i4dBank(id),keys=new Set();for(let p of bank){let [m,n,d,k=0,r=0]=p,q=i4dQuestion(-1,id,...p),z=i4dData(q),x=item(q);if(!z||!validQuestion(q)||!validItem(x))throw Error(JSON.stringify(q));\n  if(id==='recurring'){let remainder=n%d,seen=new Set();while(remainder&&!seen.has(remainder)){seen.add(remainder);remainder=remainder*10%d}let exact=m==='classify'?remainder===0:n*10**r===k*d;if(m==='compare'&&Math.abs(n*10**r-k*d)*2>d)throw Error('rounding');if(z.exact!==exact||JSON.stringify(q.correct)!==JSON.stringify(i4dChoice(z)[exact?0:1]))throw Error('choice');x.draft=String(q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct)))}\n  else {let [an,ad]=q.answer;let correct=id==='unit'?(m==='small'?an*expectedFactors[k]===n*ad:an*d===n*expectedFactors[k]*ad):id==='percent'?(q.percentPoints?an*d===100*n*ad:an*d===n*ad):m==='build'?an===n&&ad===1:an*d===n*ad;if(!correct)throw Error(JSON.stringify(q));x.draft=q.irreducible?an+'/'+ad:q.decimal?i4dDec(q.answer):q.percentPoints?i4dDec(q.answer)+' %':m==='build'?String(an):an+'/'+ad;}\n  if(!assess(q,x).ok)throw Error(JSON.stringify({q,x}));if(z.skill&&i4dSkill(id,q.signature)!==z.skill)throw Error('skill '+q.signature);keys.add(q.signature);}\n  counts[id]=[bank.length,keys.size];}\n return counts.decimal[0]>2000&&counts.unit[0]>1000&&counts.percent[0]>counts.percent[1]&&counts.recurring[0]>1800;\n})()"
  ],
  [
    "Generación real: 4 familias × 13 mundos × 20 muestras, identidad y traducción",
    "(()=>{\n let n=0;for(let id of ['decimal','unit','percent','recurring'])for(let w=-1;w<12;w++)for(let j=0;j<20;j++){\n let q=make(id,w),z=i4dData(q);if(!z||!validQuestion(q)||q.world!==w||!pedagogyFor(q)||!q.ask.every(Boolean)||!q.solution.every(Boolean))throw Error(JSON.stringify(q));\n let direct=i4dQuestion(-1,id,...q.mathData.slice(1));if(direct.signature!==q.signature)throw Error('world signature');\n for(let lang of ['es','en']){state.lang=lang;let html=i4dPicture(q,true)+workedHTML(q);if(/NaN|undefined/.test(html)||!html.includes('i2b-worked'))throw Error(id+' '+lang);}\n n++;}return n===1040;\n})()"
  ],
  [
    "Decimales exactos: signo, ceros, cuatro cifras, propios, impropios y enteros",
    "(()=>{\n let a=i4dQuestion(-1,'decimal','df',-45,100),b=i4dQuestion(-1,'decimal','fd',7,8),c=i4dQuestion(-1,'decimal','df',54,10000),d=i4dQuestion(-1,'decimal','df',20,10),e=i4dQuestion(-1,'decimal','df',0,10);\n return assess(a,{draft:'1/-2'}).ok===false&&assess(a,{draft:'9/-20'}).ok&&assess(a,{draft:'-0,45'}).format&&assess(a,{draft:'-45/100'}).reason==='simplify'&&assess(b,{draft:'0.875'}).ok&&assess(b,{draft:'0,8750'}).ok&&assess(b,{draft:'7/8'}).reason==='decimal'&&assess(c,{draft:'27/5000'}).ok&&assess(d,{draft:'2/1'}).ok&&assess(e,{draft:'0/1'}).ok&&!assess(e,{draft:'0/10'}).ok&&i4dWorked(c).formulas[0].includes('0,0054');\n})()"
  ],
  [
    "Representar décimas y centésimas: lectura de positivos y negativos, construcción y control alternativo",
    "(()=>{\n let a=i4dQuestion(-1,'decimal','read',135,100),b=i4dQuestion(-1,'decimal','read',-47,100),c=i4dQuestion(-1,'decimal','build',63,100);\n let pic=i4dPicture(a),line=i4dPicture(b),input=i4dBuildInput(c,item(c));\n return pic.includes('2 unidades de 100 partes iguales; 135 partes coloreadas')&&line.includes('1/100')&&line.includes('P</text>')&&assess(a,{draft:'1,35'}).ok&&assess(b,{draft:'−0,47'}).ok&&input.includes('id=\"buildrange\"')&&input.includes('id=\"answer\"')&&assess(c,{draft:'63'}).ok&&!assess(c,{draft:'62'}).ok&&assess(c,{draft:'101'}).invalid&&assess(c,{draft:'0,63'}).invalid;\n})()"
  ],
  [
    "Siete relaciones de unidades, ambos sentidos y valores respecto de una unidad",
    "(()=>{\n for(let k=0;k<7;k++){let factor=[60,60,100,1000,1000,1000,100][k];for(let n of [factor/2,factor,2*factor]){\n let q=i4dQuestion(-1,'unit','small',n,1,k);if(!assess(q,{draft:n+'/'+factor}).ok||q.answer[1]!==1&&assess(q,{draft:String(n/factor)}).reason!=='fractionForm')return false;}\n let q=i4dQuestion(-1,'unit','large',3,2,k);if(!assess(q,{draft:String(3*factor/2)}).ok||assess(q,{draft:3*factor+'/2'}).reason!=='decimal')return false;\n }\n let a=i4dQuestion(-1,'unit','small',36,1,0),b=i4dQuestion(-1,'unit','large',3,8,4);\n return assess(a,{draft:'3/5'}).ok&&assess(a,{draft:'36/60'}).ok&&assess(b,{draft:'375'}).ok&&i4dPicture(a).includes('1 min = 60 s');\n})()"
  ],
  [
    "Porcentaje: cuatro direcciones, interpretación de parte y total, más del 100 y fracciones de centésima",
    "(()=>{\n let a=i4dQuestion(-1,'percent','fp',1,4),b=i4dQuestion(-1,'percent','pf',1,4),c=i4dQuestion(-1,'percent','dp',5,4),d=i4dQuestion(-1,'percent','pd',1,200),e=i4dQuestion(3,'percent','ratio',150,200),f=i4dQuestion(-1,'percent','fp',1,200);\n return assess(a,{draft:'25%'}).ok&&assess(a,{draft:'25 %'}).ok&&assess(a,{draft:'25'}).ok&&!assess(a,{draft:'0,25'}).ok&&assess(b,{draft:'1/4'}).ok&&assess(b,{draft:'0,25'}).reason==='fraction'&&assess(c,{draft:'125 %'}).ok&&assess(d,{draft:'0,005'}).ok&&assess(e,{draft:'75%'}).ok&&e.ask[0].includes('200 bloques')&&e.ask[0].includes('150')&&i4dPicture(f,true).includes('0,5 partes coloreadas')&&assess(f,{draft:'0.5 %'}).ok;\n})()"
  ],
  [
    "Exactitud: 3/8, 5/6, 7/16, aproximaciones de divisiones que terminan y restos repetidos",
    "(()=>{\n let pairs=[[3,8,375,3,true],[5,6,833,3,false],[7,16,4375,4,true],[2,3,6667,4,false],[3,8,38,2,false],[7,20,35,2,true]];\n for(let [n,d,k,p,exact] of pairs){let q=i4dQuestion(-1,'recurring','compare',n,d,k,p),z=i4dData(q);if(z.exact!==exact||!i4dWorked(q).formula.includes('×')||!i4dPicture(q,true).includes('restos'))return false;}\n let a=i4dDivision(5,6),b=i4dDivision(7,16);return a.repeat===1&&a.rows.at(-1).r===2&&!a.terminates&&b.terminates&&b.rows.at(-1).r===0&&i4dData(i4dQuestion(-1,'recurring','classify',3,8)).exact;\n})()"
  ],
  [
    "Generación de exactitud equilibrada sin resolver por longitud del decimal",
    "(()=>{\n let c=[0,0,0];for(let i=0;i<180;i++){let q=i4dGenerate(-1,'recurring',[],p=>p[0]==='compare'),z=i4dData(q);c[z.exact?0:z.places>=0?1:2]++}\n return c[0]>=45&&c[0]<=135&&c[1]>=15&&c[2]>=15;\n})()"
  ],
  [
    "Feedback específico de errores de signo, inversa, coma, unidad y porcentaje",
    "(()=>{\n let a=i4dQuestion(-1,'decimal','df',83,100),b=i4dQuestion(-1,'decimal','df',-45,100),c=i4dQuestion(-1,'unit','small',24,1,0),d=i4dQuestion(-1,'percent','pf',1,4);\n return i4dFeedback(a,{draft:'100/83'})[0].includes('invertido')&&i4dFeedback(a,{draft:'183/100'})[0].includes('unidad completa')&&i4dFeedback(a,{draft:'83/10'})[0].includes('coma')&&i4dFeedback(b,{draft:'9/20'})[0].includes('signo')&&i4dFeedback(c,{draft:'1440'})[0].includes('contraria')&&i4dFeedback(d,{draft:'1/25'})[0].includes('cien partes')&&i4dHints(a).length===2;\n})()"
  ],
  [
    "Identidad y novedad: cambio de tema, fracciones equivalentes, cantidades escaladas y alias históricos en ambos sentidos",
    "(()=>{\n state=fresh();let a=i4dQuestion(0,'decimal','df',75,100),b=i4dQuestion(5,'decimal','df',750,1000),c=i4dQuestion(-1,'decimal','fd',3,4),r=i4dQuestion(3,'percent','ratio',150,200),s=i4dQuestion(7,'percent','ratio',15,20);\n if(a.signature!==b.signature||a.signature===c.signature||r.signature!==s.signature)return false;\n let old=JSON.stringify(['math2','decimal','num',['toFraction',[3,4]]]);record('decimal').auto.push(old);if(!item(a).seenBefore||!avoidFor('decimal').includes(a.signature))return false;\n let oldq={...a,mathData:['toFraction',[3,4]],signature:old};record('decimal').auto=[a.signature];if(!validQuestion(oldq)||!item(oldq).seenBefore)return false;\n let u=i4dQuestion(-1,'unit','small',36,1,0),v=i4dQuestion(-1,'unit','small',36,1,1);record('unit').practiced.push(JSON.stringify(['math2','unit','num',['secToMinutes',36]]));\n return item(u).seenBefore&&!item(v).seenBefore&&i4dKey('recurring','compare',3,8,375,3)===i4dKey('recurring','compare',3,8,3750,4);\n})()"
  ],
  [
    "Desafío: dos rondas de tres, seis destrezas, primer intento y nuevas estructuras",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;let done=[];\n for(let round=0;round<2;round++){start(7,'auto');let s=state.work[state.active];if(s.items.length!==3)return false;for(let j=0;j<3;j++){s.index=j;render();let x=current(),q=x.q,z=i4dData(q);if(!z.skill||done.includes(z.skill)||x.seenBefore||app.innerHTML.includes('data-act=\"hint\"'))return false;\n x.draft=q.type==='choice'?String(q.choices.findIndex(c=>JSON.stringify(c)===JSON.stringify(q.correct))):q.irreducible?q.answer.join('/'):q.decimal||q.percentPoints?i4dDec(q.answer):q.answer.join('/');check();if(!x.ok||!x.finished||!validState(state))return false;done.push(z.skill);if(mastered(7)!==(done.length===6))return false;}\n s.index=s.items.length;render();if(round===0&&!app.innerHTML.includes('Siguiente ronda'))return false;\n }return i4dGoal().remaining===0&&i4dGoal().minimum===6&&i4dGoal().total===6;\n})()"
  ],
  [
    "Error y ayuda: ni un acierto repetido ni la práctica completan una dirección",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;start(7,'auto');let s=state.work[state.active],x=current();x.draft='999';check();if(x.ok||!x.finished||record('decimal').auto.length)return false;\n s.index=1;let y=current();y.assisted=true;y.draft=i4dDec(y.q.answer);check();if(!y.ok||record('decimal').auto.length)return false;\n s.index=2;let z=current();z.draft=z.q.answer.join('/');check();if(!z.ok||i4dGoal().remaining!==5)return false;\n s.index=3;start(7,'auto');if(state.work[state.active].items.map(x=>i4dData(x.q).skill).join()!=='df,fd,large')return false;\n start(7,'practice');let items=state.work[state.active].items;if(items.length!==8||items.slice(-2).map(x=>i4dData(x.q).m).join()!=='read,build')return false;\n let q=items[0].q;current().draft=q.answer.join('/');check();return current().ok&&i4dGoal().remaining===5;\n})()"
  ],
  [
    "Migración prospectiva: conservar objetivo histórico y reconocer direcciones históricas verificables",
    "(()=>{\n state=fresh();for(let id of ['decimal','unit','percent','recurring'])record(id).auto=['old-'+id];let old=JSON.parse(JSON.stringify(state));delete old.conversionMasteryV;delete old.conversionLegacyMastered;\n let partial=JSON.parse(JSON.stringify(old));partial.records.decimal.auto=[JSON.stringify(['math2','decimal','num',['toFraction',[3,4]]])];partial.records.unit.auto=[JSON.stringify(['math2','unit','num',['secToMinutes',36]])];partial.records.percent.auto=[];partial.records.recurring.auto=[];\n state=migrateSave(partial);if(mastered(7)||state.conversionLegacyMastered||i4dGoal().missingSkills.join()!=='fd,large,percent,recurring')return false;\n state=migrateSave(old);return state.conversionLegacyMastered&&mastered(7)&&i4dGoal().remaining===0&&validState(state)&&record('unit').auto[0]==='old-unit';\n})()"
  ],
  [
    "Microlecciones: ejemplo independiente de la misma modalidad, ayuda, solución y reintento",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;\n for(let id of ['decimal','unit','percent','recurring']){teaching(id);let x=current(),l=state.lessons[id],z=i4dData(x.q);if(!z||i4dData(l.example).m!==z.m||l.example.signature===x.q.signature||!app.innerHTML.includes('i2b-worked')||app.innerHTML.includes('data-act=\"hint\"'))return false;\n x.draft=x.q.type==='choice'?String(x.q.choices.findIndex(c=>JSON.stringify(c)!==JSON.stringify(x.q.correct))):x.q.type==='build'?String(x.q.answer[0]===0?1:0):'99999';check();if(x.ok||x.finished)return false;\n giveHint();giveHint();giveHint();if(!x.finished||x.ok||record(id).auto.length)return false;\n let sig=x.q.signature;retryLesson();if(current().finished||current().q.signature===sig||i4dData(current().q).m!==z.m||!validState(state))return false;\n }return true\n})()"
  ],
  [
    "Cambio de gustos e idioma: conservar trabajo empezado y dirección exigida",
    "(()=>{\n state=fresh();state.onboard=true;state.prefs=[7];start(7,'auto');let s=state.work[state.active];current().draft='3/';let snap=JSON.stringify(current()),directions=s.items.map(x=>i4dData(x.q).m);state.prefs=[5];state.lang='en';render();\n return JSON.stringify(current())===snap&&s.items.slice(1).every(x=>x.q.world===5||x.q.world===-1)&&s.items.map(x=>i4dData(x.q).m).join()===directions.join()&&validState(state);\n})()"
  ],
  [
    "Investigación: cuatro casos, predicción, partición, nueva unidad, transferencia y síntesis",
    "(()=>{\n state=fresh();state.onboard=true;startExplore(7);\n for(let i=0;i<4;i++){let z=state.conversionLab,c=i4dLabCase(i);if(z.sample!==i||z.step!==0||!validState(state))return false;\n i4dLabAction('i4d-pred',0);i4dLabAction('i4d-check');z.draft='1';i4dLabAction('i4d-check');if(z.verified||!z.tried)return false;\n z.draft=String(c.amount);i4dLabAction('i4d-check');i4dLabAction('i4d-next');if(z.step!==1)return false;\n i4dLabAction('i4d-part',c.a[1]);if(Number(z.draft)!==c.a[0])return false;i4dLabAction('i4d-next');z.changeDraft='999%';i4dLabAction('i4d-check');if(z.step!==2)return false;\n z.changeDraft=i4dDec(c.pct)+'%';i4dLabAction('i4d-check');if(z.step!==3)return false;\n z.transferDraft=c.t.decimal?i4dDec(c.t.answer):c.t.answer.join('/');i4dLabAction('i4d-rule',2);i4dLabAction('i4d-check');if(z.step!==3)return false;\n i4dLabAction('i4d-rule',0);i4dLabAction('i4d-check');if(z.step!==4||!validState(state)||mastered(7)||!studied(7)||state.explored.filter(j=>j===7).length!==1||!seenInHistory(c.t))return false;\n if(i<3)i4dLabAction('i4d-new');\n }return true\n})()"
  ],
  [
    "Validación de datos: rechazar respuestas y estados alterados sin perder borradores",
    "(()=>{\n state=fresh();state.onboard=true;state.plain=true;start(7,'practice');let key=state.active;current().draft='-3/';startExplore(7);let snap=JSON.stringify(state);\n for(let code of ['s.conversionLab.step=4','s.conversionLab.part=5','s.conversionLab.pred=8','s.conversionLab.verified=true','delete s.conversionLabSeen','s.conversionLegacyMastered=true','delete s.conversionMasteryV','s.work[key].items[0].q.answer=[3,1]','s.work[key].items[0].q.mathData[2]=100001']){\n let s=JSON.parse(snap);eval(code);try{migrateSave(s);return false}catch{}\n }return JSON.stringify(state)===snap&&validState(state)\n})()"
  ],
  [
    "Fuentes anteriores conservadas, sin alterar la identidad matemática",
    "(()=>{\n let a=i4dQuestion(4,'decimal','df',4,10),before=a.signature,b=i4dSourced(a),c=i4dSourced(i4dQuestion(1,'unit','small',200,1,0)),d=i4dSourced(i4dQuestion(0,'decimal','df',75,10));\n return b.signature===before&&b.src.includes('pokedex/pikachu')&&!b.sim&&b.ask[0].includes('0,4 m')&&c.src.includes('spotify')&&d.src.includes('sephora')&&[b,c,d].every(validQuestion)\n})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));

test('Arranque simulado: investigación I4d, borrador, particiones y tres investigaciones anteriores independientes',()=>{
 const store=new Map(), first=boot(html,store);
 first(`(()=>{state=fresh();state.onboard=true;state.plain=true;start(7,'practice');current().draft='3/';state.equivInvestigation=newI4aInvest(0);state.unitLab=newI4bLab(0);state.upLab=i4cNewLab();startExplore(7);i4dLabAction('i4d-pred',3);i4dLabAction('i4d-check');state.conversionLab.draft='75';i4dLabAction('i4d-check');i4dLabAction('i4d-part',4);i4dLabAction('i4d-next');state.conversionLab.changeDraft='15';state.lang='en';render();return validState(state)})()`);
 const before=first("JSON.stringify([state.conversionLab,state.conversionLabSeen,state.equivInvestigation,state.unitLab,state.upLab,state.work['practice:7']])"), restarted=boot(html,store);
 assert.equal(restarted("state.screen"),"conversionlab");
 assert.equal(restarted("state.lang"),"en");
 assert.equal(restarted("JSON.stringify([state.conversionLab,state.conversionLabSeen,state.equivInvestigation,state.unitLab,state.upLab,state.work['practice:7']])"),before);
 assert.equal(restarted("app.innerHTML.includes('Change the whole') && screenName()==='Explore: one amount, three languages' && validState(state)"),true);
});

test('Revisión de capturas: la partición conserva tamaño, posición y región coloreada',()=>{
 assert.equal(boot(html)(`(()=>{
  for(let i=0;i<4;i++){let c=i4dLabCase(i),d=c.a[1],fine=i4dLabRegions(100,d),coarse=i4dLabRegions(d,d);
   if(new Set(fine.map(r=>r.index)).size!==100||new Set(coarse.map(r=>r.index)).size!==d)return false;
   for(let r of fine){let owner=coarse.filter(s=>r.x>=s.x&&r.y>=s.y&&r.x+r.w<=s.x+s.w&&r.y+r.h<=s.y+s.h);
    if(owner.length!==1||owner[0].index!==Math.floor(r.index/(100/d))||(r.index<c.amount)!==(owner[0].index<c.a[0]))return false;}
   if(fine.reduce((n,r)=>n+r.w*r.h,0)!==25600||coarse.reduce((n,r)=>n+r.w*r.h,0)!==25600)return false;
   if(!i4dLabPartition(c.amount,100,d).includes('viewBox="0 0 360 176"')||!i4dLabPartition(c.a[0],d,d).includes('viewBox="0 0 360 176"'))return false;
  }return true
 })()`),true);
});
test('Revisión de capturas: simplificación explicada, orden de modelos y recta ampliada',()=>{
 assert.equal(boot(html)(`(()=>{
  let df=i4dQuestion(-1,'decimal','df',6,10),fd=i4dQuestion(-1,'decimal','fd',3,5),r=i4dQuestion(-1,'decimal','read',-47,100);
  let pic=i4dPicture(df,true),rev=i4dPicture(fd,true);
  return i4dWorked(df).steps[0][0].includes('1 cifra decimal')&&i4dWorked(df).steps[1][0].includes('6 ÷ 2 = 3')&&pic.indexOf('Partes decimales')<pic.indexOf('Fracción irreducible')&&rev.indexOf('Fracción irreducible')<rev.indexOf('Partes decimales')&&i4dWorked(fd).steps[0][0].includes('por 2')&&i4dWorked(r).steps[1][0].includes('Desde −0,5, avanza 3 intervalos')&&r.hint[0].includes('extremos');
 })()`),true);
});
test('Revisión de capturas: sentido de la centésima, período explícito y contexto',()=>{
 assert.equal(boot(html)(`(()=>{
 let p=i4dQuestion(-1,'percent','fp',1,200),q=i4dQuestion(-1,'recurring','compare',5,6,833,3),v=i4dQuestion(3,'percent','ratio',150,200),pic=i4dPicture(q,true);
 return i4dPicture(p,true).includes('Cada casilla representa el 1 %')&&pic.includes('0,833…')&&pic.includes('Se repite el bloque de cifras 3')&&i4dFeedback(q,{ok:true})[0].includes('aproximación')&&v.ask[0].includes('colocado 150')&&i4dWorked(v).formulas[0].startsWith('150/200 = 3/4')&&i4dGrid(63,100).includes('x="100" y="8" width="160" height="160"');
 })()`),true);
});
