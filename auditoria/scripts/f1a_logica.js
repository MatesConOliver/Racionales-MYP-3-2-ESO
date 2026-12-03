'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const test = require('node:test');
const {execFileSync} = require('node:child_process');
const root = path.resolve(__dirname, '../..');
const file = 'racionalesMYP3.html';
const html = fs.readFileSync(path.join(root, file), 'utf8');
const source = html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1];

function boot(seed=1029) {
  const elements=new Map(),storage=new Map();
  function node(id){
    if(!elements.has(id))elements.set(id,{textContent:id==='embedded-art'?'{}':'',
      innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},
      querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});
    return elements.get(id);
  }
  const random=Object.create(Math);
  random.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  return new Function('document','localStorage','window','Math',source+'\nreturn code=>eval(code)')(
    {getElementById:node,addEventListener(){},documentElement:{},body:node('body')},
    {getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},
    {scrollTo(){},addEventListener(){}},random);
}

function auditBanks(){
  state=fresh();state.plain=true;masteryPool=true;
  const summary=[];
  for(const id of Object.keys(family)){
    const i=owner(id),rows=new Map();
    let method='Enumeración del generador', sample=false;
    function put(skill,key,qualifies,identity=key,reserved=reservedForMastery(key)){
      if(!rows.has(skill))rows.set(skill,{all:new Set(),eligible:new Set(),reserved:new Set()});
      const r=rows.get(skill);r.all.add(identity);
      if(qualifies){r.eligible.add(identity);if(reserved)r.reserved.add(identity)}
    }
    function sampleQuestion(q){
      const k=q.signature;
      let skill=id,eligible=true,identity=k;
      if(i===18||i===20){
        const z=i===18?i7aData(q):i7cData(q);skill=z.skill||'exploración';
        eligible=i===18||i7cCredit(z);identity=i===18&&z.skill==='sign'?JSON.stringify(['sign',z.a,z.n]):powerIdentity(k).task;
      }else if(i===19){eligible=!['judge','verify'].includes(i7bData(q).m);identity=i7bNovel(k)}
      else if(i===17)identity=i6cNovel(id,k);
      else if(i===16)identity=i6bNovelKey(id,k);
      else if(id==='equiv')skill=i4aKeyIsConcept(k)?'concepto':'amplificación';
      else if(i===4)eligible=id!=='meaning'||i4bKey(k);
      put(skill,k,eligible,identity);
    }
    if(i<=3){
      for(const row of countingRows(id)){
        const q=countingQuestion(id,-1,row);
        put(id,q.signature,true,JSON.stringify(row),countingReserve(id,row));
      }
    }else if(i===18||i===20){
      const params=i===18?i7aRows(id):i7cRows(id);
      for(const row of params)sampleQuestion(i===18?i7aQuestion(-1,id,...row):i7cQuestion(-1,id,...row));
    }else if(i===4||i===6||i>=13){
      sample=true;method='Muestra determinista (128 selecciones por familia)';
      for(let j=0;j<128;j++){
        const w=j%13-1;state.plain=w<0;state.prefs=w<0?[]:[w];
        if(i===6&&id==='equiv'&&j%2)sampleQuestion(makeI4aConcept([]));
        else if(i===19)sampleQuestion(i7bGenerate(w,id,[]));
        else sampleQuestion(make(id,w));
      }
      for(const q of recoveryQuestions(id,-1))sampleQuestion(q);
      if([...i5fIds,...i6aIds,...i6bIds,...i6cIds,...i7bIds].includes(id))method+=' + catálogo de recuperación';
    }else if(i===5){
      for(const row of i4cBank(id)){
        const key=i4cSig(id,row),eligible=!['uptarget','uparea'].includes(id)||i4cNewKey(id,key);
        put(id,key,eligible);
      }
    }else if(i===7){
      for(const row of i4dBank(id)){
        const z=i4dSpec(id,...row);put(z.skill||z.m,i4dBank.keys.get(row),!!z.skill);
      }
    }else if(i===8){
      for(const row of i5aBank(id)){
        const {key,group}=i5aBank.meta.get(row),m=row[0];
        put(m,key,m==='read'||m==='place');
        if(m==='read'||m==='place')put('transferencia · '+group,key,true);
      }
    }else if(i===9){
      for(const row of i5bBank(id))put(id,i5bBank.meta.get(row).key,id!=='compare'||row[0]==='cmp');
    }else if(i===10){
      for(const row of i5cBank(id)){
        const z=i5cBank.meta.get(row),skill=i5cSkillOfQuestion(z);
        put(skill||'práctica',z.key,!!skill&&!['diagnose','reciprocal'].includes(z.m));
      }
    }else if(i===11){
      for(const z of i5dBank(id)){
        const key=i5dKey(id,z.m,z.fmt,z.a,z.b);
        put(z.skill,key,z.m!=='diagnose',JSON.stringify([z.a,z.b]));
      }
    }else if(i===12){
      for(const z of i5eBank(id))put(z.skill,i5eKey(id,z.op,'calc',z.a,z.b),true);
    }
    for(const [skill,r] of rows){
      summary.push({id,i,skill,method,sample,total:r.all.size,eligible:r.eligible.size,reserved:r.reserved.size});
    }
  }
  return summary;
}
function run(fn){return boot()('('+fn.toString()+')()')}

if(require.main!==module){module.exports={run}}else if(process.argv.includes('--bancos')){
  process.stdout.write(JSON.stringify(run(auditBanks),null,2)+'\n');
}else{
  test('Cuadrículas completas, comprobación por enumeración de palabras y rotación',()=>{
    const grids=run(()=>countingRows('routes').map(row=>{
      const q=countingQuestion('routes',-1,row);
      return [row,q.answer[0],validQuestion(q),routeCounts(...row).at(-1).at(-1)];
    }));
    assert.equal(new Set(grids.map(([r])=>r.join(','))).size,grids.length);
    for(const [[a,b],value,valid,last] of grids){
      let count=0;
      for(let mask=0;mask<2**(a+b);mask++)if(mask.toString(2).replaceAll('0','').length===b)count++;
      assert.ok(valid);assert.equal(value,count);assert.equal(last,count);
    }
    assert.ok(run(()=>{const q=countingQuestion('routes',-1,[8,3]);record('routes').practiced.push(q.signature);
      return seenInHistory(countingQuestion('routes',-1,[3,8]))&&!seenInHistory(countingQuestion('routes',-1,[6,4]))}));
  });
  test('Los bancos de conteo conservan reserva después de la práctica y tras un fallo',()=>{
    const checks=run(()=>{
      const out=[];
      for(const id of objectives.slice(0,4).flatMap(o=>o[2])){
        state=fresh();state.onboard=true;state.plain=true;
        const rows=countingRows(id);
        const ordinary=rows.filter(row=>!countingReserve(id,row));
        record(id).practiced.push(...ordinary.map(row=>countingQuestion(id,-1,row).signature));
        const repeat=make(id,-1,avoidFor(id));
        const draw=()=>inQuestionPool('auto',()=>make(id,-1,avoidFor(id)));
        const first=draw(),x=item(first);Object.assign(x,{finished:true,ok:false,attempts:1});evidence(x,'auto');
        const next=draw(),y=item(next);Object.assign(y,{finished:true,ok:true,attempts:1});evidence(y,'auto');
        out.push([id,seenInHistory(repeat),!x.seenBefore,!y.seenBefore,record(id).auto.length]);
      }
      return out;
    });
    for(const [id,...values] of checks)assert.deepEqual(values,[true,true,true,1],id);
  });
  test('Agotamiento real de la destreza pendiente: se informa y se puede seguir practicando',()=>{
    assert.ok(run(()=>{
      state=fresh();state.onboard=true;state.plain=true;
      for(const row of countingRows('routes'))record('routes').practiced.push(countingQuestion('routes',-1,row).signature);
      for(const n of [10,11,12])record('pairrule').auto.push(countingQuestion('pairrule',-1,[n]).signature);
      start(3,'auto');
      if(!app.innerHTML.includes('ejercicios inéditos')||mastered(3)||state.work['auto:3'])return false;
      start(3,'practice','routes');return current().seenBefore&&state.screen==='exercise'&&validState(state);
    }));
  });
  test('Cálculo equivalente, formatos, historial y crédito en los dos sentidos',()=>{
    assert.ok(run(()=>{
      for(const reverse of [false,true])for(const format of ['f','d']){
        state=fresh();
        const q=i7aQuestion(-1,'power','calc',F(2,4),4,0,format);
        const p=i7cQuestion(-1,'pattern','term',F(3,6),4,'f');
        const order=reverse?[p,q]:[q,p];
        const pending=item(order[1]);
        for(const [index,question] of order.entries()){
          const x=index?pending:item(question);
          if(!assess(question,{draft:'1/16'}).ok)return false;
          Object.assign(x,{finished:true,attempts:1,ok:true});evidence(x,'auto');
          if(x.seenBefore!==!!index||record(question.id).auto.length!==1-index)return false;
        }
      }
      const historic=JSON.stringify(['math2','power','num',[[2,4],4]]);
      return powerIdentity(historic).task===powerIdentity(i7cQuestion(-1,'pattern','term',F(1,2),4).signature).task;
    }));
  });
  test('Una tabla expone sus potencias y conserva demandas diferentes, incluso con igual resultado',()=>{
    assert.ok(run(()=>{
      state=fresh();const a=F(1,2),prediction=i7cQuestion(-1,'pattern','predict',a);
      const calc=(a,n)=>i7aQuestion(-1,'power','calc',a,n);
      record('power').auto.push(calc(a,4).signature);
      if(seenInHistory(prediction)||seenInHistory(calc(F(1,4),2)))return false;
      const x=item(prediction);Object.assign(x,{finished:true,attempts:1,ok:true});evidence(x,'auto');
      if(!record('pattern').auto.length||!seenInHistory(calc(a,2))||!seenInHistory(calc(a,3)))return false;
      const other=i7aQuestion(-1,'powerneg','compare',a,4);return !seenInHistory(other);
    }));
  });
  test('Ejemplo retirado, cola pendiente y ejercicio equivalente en otra sesión',()=>{
    assert.ok(run(()=>{
      state=fresh();state.plain=true;state.onboard=true;
      const q=i7aQuestion(-1,'power','calc',F(2,3),3),p=i7cQuestion(-1,'pattern','predict',F(2,3));
      const x=item(q);state.work['auto:18']={mode:'auto',objective:18,items:[x],index:0,created:1};
      if(!pendingPowers().has(powerIdentity(q.signature).task)||seenInHistory(q,x))return false;
      teaching('pattern');state.lessons.pattern.retiredExamples=[p.signature];
      Object.assign(x,{finished:true,ok:true,attempts:1});evidence(x,'auto');
      return x.seenBefore&&!record('power').auto.length;
    }));
  });
  test('Parejas y saludos comparten el recuento; ida y vuelta sigue disponible',()=>{
    assert.ok(run(()=>{
      const q=countingQuestion('pairs',-1,[13]),p=countingQuestion('pairrule',-1,[13]);
      for(const [a,b] of [[q,p],[p,q]]){state=fresh();record(a.id).auto.push(a.signature);
        if(!seenInHistory(b)||!avoidFor(b.id).includes(b.signature)||seenInHistory(countingQuestion('double',-1,[13])))return false}
      return true;
    }));
  });
  test('Recuperación acotada de generadores aleatorios: esquemas válidos y dos casos distintos por familia',()=>{
    const rows=run(()=>[...i5fIds,...i6aIds,...i6bIds,...i6cIds,...i7bIds].map(id=>{
      const pool=[...recoveryQuestions(id,-1)];
      return [id,new Set(pool.map(q=>q.signature)).size,pool.every(validQuestion)];
    }));
    for(const [id,n,valid] of rows)assert.ok(n>=2&&valid,id);
  });
  test('Las 67 familias tienen práctica y microlección fuera de la reserva',()=>{
    const errors=run(()=>{
      const errors=[];
      for(const id of Object.keys(family)){
        state=fresh();state.onboard=true;state.plain=true;
        const ordinary=q=>{
          if(owner(q.id)>3)return !reservedForMastery(q.signature);
          const data=q.mathData;
          const row=['routes','rect'].includes(q.id)?[Math.max(...data),Math.min(...data)]:data;
          return !countingReserve(q.id,row);
        };
        start(owner(id),'practice',id);
        if(!ordinary(current().q))errors.push(id+' práctica');
        teaching(id);
        const lesson=state.lessons[id];
        if(!ordinary(lesson.item.q)||!ordinary(lesson.example))errors.push(id+' microlección');
        if(!validState(state))errors.push(id+' partida');
      }
      return errors;
    });
    assert.deepEqual(errors,[]);
  });
  test('Objetivo incompleto de patrones tras agotar la práctica de predicción',()=>{
    assert.ok(run(()=>{
      state=fresh();state.onboard=true;state.plain=true;
      const r=record('pattern'),seen=new Set();
      for(const args of i7cRows('pattern',['predict'])){
        const q=i7cQuestion(-1,'pattern',...args);
        if(!reservedForMastery(q.signature))seen.add(q.signature);
      }
      r.practiced=[...seen];
      for(let j=0;j<3;j++){
        const x=inQuestionPool('auto',()=>i7cRound('auto')).find(x=>i7cData(x.q).skill==='predict');
        if(!x||x.seenBefore||!reservedForMastery(x.q.signature))return false;
        Object.assign(x,{finished:true,ok:j===2,attempts:1});evidence(x,'auto');
      }
      return !i7cGoal().missingSkills.includes('predict');
    }));
  });
  test('Producto de factores iguales y verificación de una ley exponen el valor exacto',()=>{
    assert.ok(run(()=>{
      const a=F(2,3),square=i7aQuestion(-1,'power','calc',a,2);
      const product=i6aQuestion(-1,'multiply','f',a,a,F(1),2);
      for(const [first,second] of [[square,product],[product,square]]){
        state=fresh();record(first.id).practiced.push(first.signature);
        if(!seenInHistory(second))return false;
      }
      state=fresh();
      const verified=i7bQuestion(-1,'samebase','verify',a,F(1),2,3,'samebase',0,'f');
      record('samebase').practiced.push(verified.signature);
      return seenInHistory(square)&&seenInHistory(i7aQuestion(-1,'power','calc',a,5));
    }));
  });
  test('Un borrador de predicción no muestra la tabla de la solución',()=>{
    assert.ok(run(()=>{
      state=fresh();
      const prediction=item(i7cQuestion(-1,'pattern','predict',F(2,3)));
      prediction.draft='0';
      state.work['auto:20']={mode:'auto',objective:20,items:[prediction],index:0,created:1};
      const cube=i7aQuestion(-1,'power','calc',F(2,3),3);
      if(seenInHistory(cube))return false;
      prediction.finished=true;return seenInHistory(cube);
    }));
  });
  test('R1: la exposición de 2/3 a la cuarta depende de lo que se muestra',()=>{
    const result=run(()=>{
      state=fresh();state.onboard=true;state.plain=true;
      const a=F(2,3),sign=i7aQuestion(-1,'powerneg','compare',a,4);
      const calc=i7aQuestion(-1,'power','calc',a,4);
      const x=item(sign),reserved=item(calc);
      state.work['practice:18']={mode:'practice',objective:18,items:[x],index:0,created:1};
      state.work['auto:18']={mode:'auto',objective:18,items:[reserved],index:0,created:1};
      go('exercise','practice:18');
      const stages=[];
      function observe(){stages.push([seenInHistory(calc,reserved),app.innerHTML.includes(i7aPicture(sign))])}
      observe();
      x.draft=String(sign.choices.findIndex(c=>c[0]===sign.correct[0]));render();observe();
      giveHint();observe();giveHint();observe();giveHint();observe();
      go('exercise','auto:18');reserved.draft='16/81';check();
      return {stages,correct:reserved.ok,credits:record('power').auto.length,
        both:[a,neg(a)].map(b=>powerIdentity(sign.signature).reveals.includes(powerCalculation(b,4))),
        other:seenInHistory(i7aQuestion(-1,'power','calc',a,3))};
    });
    assert.deepEqual(result,{stages:[[false,false],[false,false],[false,false],[false,false],[true,true]],
      correct:true,credits:0,both:[true,true],other:false});
  });
  test('R1: resolver la comparación bloquea el cálculo, y el orden inverso acredita signos',()=>{
    const scores=run(()=>{
      const a=F(2,3),calc=i7aQuestion(-1,'power','calc',a,4),sign=i7aQuestion(-1,'powerneg','compare',a,4);
      return [[sign,calc],[calc,sign]].map(order=>{
        state=fresh();state.onboard=true;state.plain=true;
        for(const q of order){
          const x=item(q);
          state.work['auto:18']={mode:'auto',objective:18,items:[x],index:0,created:1};
          go('exercise','auto:18');
          x.draft=q.type==='num'?'16/81':String(q.choices.findIndex(c=>c[0]===q.correct[0]));
          check();
        }
        return [record('power').auto.length,record('powerneg').auto.length];
      });
    });
    assert.deepEqual(scores,[[0,1],[1,1]]);
  });
  test('R2: las conversiones pendientes con variantes inéditas ocupan las plazas disponibles',()=>{
    const rows=run(()=>{
      const skills=i4dSkills().map(s=>s[0]);
      return [1,3,6].map(count=>{
        state=fresh();state.onboard=true;state.plain=true;
        for(const [,id] of i4dSkills()){
          const bank=i4dBank(id);
          record(id).practiced=[...new Set(bank.filter(row=>skills.slice(0,count).includes(i4dSpec(id,...row).skill))
            .map(row=>i4dBank.keys.get(row)))];
        }
        const valid=validState(state),pending=i4dGoal().missingSkills.length;
        start(7,'auto');
        const session=state.work['auto:7'],items=session?.items||[];
        if(count===3&&session){
          for(let index=0;index<items.length;index++){
            session.index=index;
            const x=current(),q=x.q;
            x.draft=q.type==='choice'?String(q.choices.findIndex(c=>c[0]===q.correct[0])):
              q.decimal||q.percentPoints?i4dDec(q.answer):q.answer.join('/');
            check();
          }
        }
        return {valid:valid&&validState(state),pending,remaining:i4dGoal().missingSkills,
          skills:items.map(x=>i4dData(x.q).skill),fresh:items.every(x=>!x.seenBefore),
          notice:app.innerHTML.includes('Esta ronda no tiene ejercicios inéditos')};
      });
    });
    for(const row of rows){assert.equal(row.valid,true);assert.equal(row.pending,6);assert.equal(row.fresh,true)}
    assert.deepEqual(rows.map(row=>row.skills),[['fd','small','large'],['large','percent','recurring'],[]]);
    assert.deepEqual(rows.map(row=>row.notice),[false,false,true]);
    assert.deepEqual(rows[1].remaining,['df','fd','small']);
  });
  test('El generador PKM es idéntico al de main auditado',()=>{
    const block=bytes=>bytes.subarray(bytes.indexOf('function pkmCrc8'),bytes.indexOf('const mascot',bytes.indexOf('function pkmCrc8')));
    const old=execFileSync('git',['show','6d7f459958c2aee7f9f968bd27e1e44efa5ad07c:'+file],{cwd:root,maxBuffer:4e6});
    const result=block(Buffer.from(html));assert.equal(result.length,1082);assert.deepEqual(result,block(old));
  });
}
