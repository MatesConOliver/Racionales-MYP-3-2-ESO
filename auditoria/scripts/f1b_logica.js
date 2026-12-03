'use strict';
const {run}=require('./f1a_logica');
const test=require('node:test');
const assert=require('node:assert/strict');

test('Los 21 objetivos comparten progreso inicial, parcial y completo',()=>{
  const counts=run(()=>{
    const counts=[];
    for(let i=0;i<objectives.length;i++){
      state=fresh();state.onboard=true;state.plain=true;
      let states=0;
      for(let attempt=0;attempt<24;attempt++){
        const d=goalDetails(i),summary=visibleGoal(i,d);
        spaceScreen(spOf(i));if(!app.innerHTML.includes(esc(visibleGoal(i,d,true))))throw Error('space '+i);
        for(const draw of [()=>objectiveScreen(i),progress]){
          draw();if(!app.innerHTML.includes(esc(summary)))throw Error(i+' '+summary);
        }
        states++;
        if(mastered(i))break;
        start(i,'auto');
        const session=state.work[state.active];
        for(let index=0;index<session.items.length;index++){
          session.index=index;
          const x=current();
          Object.assign(x,{checked:true,finished:true,ok:true,attempts:1});evidence(x,'auto');
          if(!mastered(i)){
            const partial=esc(visibleGoal(i));
            spaceScreen(spOf(i));if(!app.innerHTML.includes(esc(visibleGoal(i,goalDetails(i),true))))throw Error('partial space '+i);
            for(const draw of [()=>objectiveScreen(i),progress]){
              draw();if(!app.innerHTML.includes(partial))throw Error('partial '+i);
            }
          }
        }
        delete state.work[state.active];
      }
      counts.push(mastered(i)&&states>=2);
    }
    return counts;
  });
  assert.deepEqual(counts,Array(21).fill(true));
});

test('Reconocimiento histórico y requisitos adicionales',()=>{
  assert.ok(run(()=>{
    for(const [i,key] of [[4,'meaning'],[5,'up'],[6,'equiv'],[7,'conversion'],[8,'line'],[10,'symmetry'],[11,'sign'],[12,'additive'],[18,'power']]){
      state=fresh();state[key+'LegacyMastered']=true;
      objectiveScreen(i);
      if(!mastered(i)||!app.innerHTML.includes('Objetivo conseguido en una versión anterior')||app.innerHTML.includes('i2-goal-conditions'))return false;
    }
    state=fresh();
    for(const id of i7cIds)record(id).auto.push('historical');
    if(!historicGoal(20,goalDetails(20)))return false;
    state=fresh();record('equiv').auto=['one','two','three'];
    return !mastered(6)&&visibleGoal(6).includes('3/3')&&visibleGoal(6).includes('equivalencias');
  }));
});

test('Nueve investigaciones: inicializar, interactuar, continuar y terminar',()=>{
  const visited=run(()=>investigations.map(i=>{
    state=fresh();state.onboard=true;state.plain=true;
    const lab=investigationLabs[i];
    if(lab)state[lab[0]]=lab[2](0);else startExplore(i);
    if(investigationPending(i))return false;
    if(lab)state[lab[0]][i===4?'p1':'pred']=0;else current().draft='0';
    if(!investigationPending(i))return false;
    objectiveScreen(i);if(!app.innerHTML.includes('Continuar investigación'))return false;
    home();if(!app.innerHTML.includes('Retoma la investigación'))return false;
    if(lab)state[lab[0]].step=lab[1];else state.work['explore:'+i].index=state.work['explore:'+i].items.length;
    return !investigationPending(i);
  }));
  assert.deepEqual(visited,Array(9).fill(true));
});

test('Nova conserva las colas y prioriza ejercicio, lección, investigación, error y sesión preparada',()=>{
  assert.ok(run(()=>{
    state=fresh();state.onboard=true;state.plain=true;
    start(0,'practice');const x=current();state.errors.tree={};
    const card=()=>{home();return app.innerHTML.split('class="i2-section"')[0]};
    if(!card().includes('Vamos a reforzar'))return false;
    delete state.errors.tree;if(!card().includes('data-key="practice:0"'))return false;
    state.upLab=i4cNewLab();state.upLab.pred=0;state.unitLab=newI4bLab();state.unitLab.p1=0;
    if(!card().includes('i4b-lab'))return false;
    teaching('equiv');state.lessons.equiv.item.draft='1/';
    if(!card().includes('Retoma la microlección'))return false;
    x.draft='1';return card().includes('data-key="practice:0"')&&state.upLab.pred===0&&state.unitLab.p1===0;
  }));
});

test('Las funciones de dominio, migración, evidencia y recompensa proceden de F1a',()=>{
  const base=require('node:child_process').execFileSync('git',['show',
    '48d57a0e3bc01c5ce638e70405727f7bc6f12830:racionalesMYP3.html'],
    {cwd:require('node:path').resolve(__dirname,'../..'),encoding:'utf8',maxBuffer:4000000});
  const bodies=run(()=>[mastered,consolidated,doneCount,spaceDone,goalDetails,evidence,
    i4aGoal,i4bGoal,i4cGoal,i4dGoal,i5aGoal,i5cGoal,i5dGoal,i5eGoal,i5fGoal,
    i6bGoal,i6cGoal,i7aGoal,i7bGoal,i7cGoal,migrateSave,validState,...achievements.map(a=>a[5])]
    .map(fn=>fn.toString()));
  for(const body of bodies){
    // F2a adds one validated flag and one post-validation compatibility pass.
    // Keep the byte comparison for the entire remainder of both functions.
    const historical=body.replace("&&optional(s,'equivInvestigationCompleted',flag)",'')
      .replace('  updateF2aSave(s);\n','');
    assert.ok(base.includes(historical),body.slice(0,60));
  }
});
