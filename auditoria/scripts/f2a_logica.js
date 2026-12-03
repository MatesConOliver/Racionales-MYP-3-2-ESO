'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const {run} = require('./f1a_logica');

test('F2-01: las fracciones mostradas determinan una única respuesta en ambos idiomas', () => {
  assert.equal(run(() => {
    for (const mode of ['invert','both']) {
      for (const a of [F(-3,4),F(4,3),F(5)]) {
        const b=F(17,3), q=i6bQuestion(-1,'diverror',mode,'f',a,b);
        const right=mode==='invert'?['Solo el dividendo','Only the dividend']:['Las dos fracciones','Both fractions'];
        if (!validQuestion(q)||!q.ask[0].includes('¿Qué fracciones')||!q.ask[1].includes('Which fractions')) return false;
        const expression=fs(F(a[1],a[0]))+' × ('+fs(mode==='both'?F(3,17):b)+')';
        if (!q.ask.every(prompt=>prompt.includes(expression))) return false;
        if (!q.choices.some(c=>c[0]==='Solo el divisor')||right.some((t,i)=>q.correct[i]!==t)) return false;
        for (const lang of ['es','en']) {
          state.lang=lang;
          for (const [i,c] of q.choices.entries())
            if (assess(q,{draft:String(i)}).ok!==(c[0]===right[0])) return false;
        }
        if (!i6bWorked(q).steps.some(step=>step[0].includes('Conserva el dividendo'))) return false;
      }
    }
    for (const [mode,a,b] of [['opposite',F(2),F(1)],['sign',F(-2),F(-3)],['effect',F(3),F(1,2)]]) {
      const q=i6bQuestion(-1,'diverror',mode,'f',a,b);
      if (!validQuestion(q)||!q.ask[0].includes('¿Qué debes corregir?')) return false;
    }
    return true;
  }),true);
});

test('F2-01: matriz sintética de partidas antiguas, 2 variantes × 3 sesiones × 6 estados', () => {
  assert.equal(run(() => {
    const labels=[['Ha invertido el dividendo','They inverted the dividend'],['Ha invertido las dos fracciones','They inverted both fractions'],['El procedimiento es correcto','The method is correct']];
    for (const mode of ['invert','both']) for (const sessionMode of ['practice','auto','global'])
      for (const stage of ['empty','selected','ambiguous','retry','closedWrong','closedRight']) {
        state=fresh(); state.onboard=true; state.plain=true;
        if (sessionMode==='global') startGlobal(); else start(16,sessionMode);
        const session=state.work[state.active];
        const at=sessionMode==='global'?session.items.findIndex(x=>spOf(owner(x.q.id))===4):0;
        const q=i6bQuestion(-1,'diverror',mode,'f',F(4,3),F(17,3));
        const rotation=24%3; // |4+17+3|, as in the audited version
        q.choices=labels.slice(rotation).concat(labels.slice(0,rotation));q.correct=labels[mode==='both'?1:0];
        q.ask=[q.ask[0].split('. ¿')[0]+'. ¿Qué debes corregir?',q.ask[1].split('. Which')[0]+'. What should you correct?'];
        const x=item(q);session.items[at]=x;session.index=at;
        if (stage!=='empty') x.draft=stage==='ambiguous'?'0':'1';
        if (stage==='retry'||stage.startsWith('closed')) {
          x.checked=true;x.attempts=1;x.hints=stage==='retry'?1:0;
          x.finished=stage.startsWith('closed');x.ok=stage==='closedRight';
          x.draft=x.ok?String(q.choices.indexOf(q.correct)):'2';
          x.feedback=x.ok?['Correcto','Correct']:['Revisa','Check again'];
          if(x.finished)evidence(x,sessionMode);
        }
        if (!validItem(x)||!validState(state)) throw Error('fixture '+sessionMode+' '+stage);
        const raw=JSON.stringify(state),s=migrateSave(JSON.parse(raw)),y=s.work[state.active].items[at];
        if (!validItem(y)||!validState(s)||y.q.signature!==q.signature) return false;
        for (const field of ['attempts','hints','recorded','seenBefore','assisted','finished','ok'])
          if(y[field]!==x[field])return false;
        for(const field of ['records','errors','reflections','globalDone','globalBest','reviewed','explored','publicId','rewardConfig'])
          if(JSON.stringify(s[field])!==JSON.stringify(state[field]))return false;
        if(x.finished){if(JSON.stringify(y)!==JSON.stringify(x))return false}
        else {
          if(!y.q.ask[0].includes('¿Qué fracciones')||y.checked||y.feedback!==null)return false;
          if(stage==='selected'){if(y.q.choices[Number(y.draft)][0]!=='Las dos fracciones')return false}
          else if(y.draft!=='')return false;
        }
        if(JSON.stringify(migrateSave(JSON.parse(JSON.stringify(s))))!==JSON.stringify(s))return false;
        const bad=JSON.parse(raw);bad.work[state.active].items[at].q.correct=['inventada','invented'];
        try {migrateSave(bad);return false} catch {}
      }
    return true;
  }),true);
});

test('F2-04/08: repetición, migración demostrable y separación de logros y recuerdo', () => {
  assert.equal(run(() => {
    state=fresh();state.onboard=true;
    const rewards=()=>JSON.stringify([achievements.map(a=>a[5]()),rewardKeys.map(rewardEligible),dueSkills(),record('equiv').auto,record('reduce').auto]);
    const initial=rewards();
    const z=state.equivInvestigation=newI4aInvest();
    Object.assign(z,{step:4,n:2,d:3,rule:1,pred:1,draft:'6'});
    i4aInvestAction('i4a-appcheck',0);
    if(z.step!==5||!visiblyStudied(6)||studied(6)||mastered(6)||rewards()!==initial)return false;
    const old=JSON.parse(JSON.stringify(state));delete old.equivInvestigationCompleted;
    if(!migrateSave(old).equivInvestigationCompleted)return false;
    i4aInvestAction('i4a-new',0);
    state=migrateSave(JSON.parse(JSON.stringify(state)));
    if(state.equivInvestigation.step!==0||!visiblyStudied(6)||rewards()!==initial)return false;
    progress();if(!app.innerHTML.includes('Objetivos que he trabajado 1/21')||!app.innerHTML.includes('¡Ya sé hacerlo! 0/21'))return false;
    state.lang='en';progress();if(!app.innerHTML.includes('Objectives I’ve worked on 1/21'))return false;
    delete state.equivInvestigationCompleted;
    return !migrateSave(state).equivInvestigationCompleted&&!visiblyStudied(6);
  }),true);
});

test('F2-06: dirección en suma y resta con cambio positivo, negativo o cero', () => {
  assert.equal(run(() => {
    for(const id of ['signadd','signsub'])for(const n of [-5,0,5]){
      const q=i5dQuestion(-1,id,'direction','ff',F(2),F(n)),h=i5dHints(q);
      if(h.length!==2||h[0].text[0].includes('derecha')||h[0].text[0].includes('izquierda'))return false;
      const delta=id==='signadd'?n:-n, expected=delta===0?'se queda':delta<0?'izquierda':'derecha';
      if(!h[0].text[0].includes(id==='signadd'?'sumando':'opuesto')||!h[1].text[0].includes(expected))return false;
      if(!h[1].text[1].includes(delta===0?'stays':delta<0?'left':'right'))return false;
      for(const lang of ['es','en']){
        state.lang=lang;
        const x=item(q);x.hints=1;if(guidanceHTML(q,x).includes('<svg'))return false;
        x.hints=2;if(!guidanceHTML(q,x).includes('<svg')||!i5dHintPicture(q).includes('4'))return false;
      }
    }
    for(const mode of ['calc','undo','rewrite','interpret','diagnose']){
      const q=i5dQuestion(-1,'signsub',mode,'ff',F(3),F(2));
      if(!i5dHints(q)[0].text[0].startsWith('Decide si')||i5dHintPicture(q)!==i5dPicture(q,['calc','undo'].includes(mode),true))return false;
    }
    return true;
  }),true);
});

test('F2-02/05/07/09 y errata: etiquetas, mínimos con condiciones y sensor ES/EN', () => {
  assert.equal(run(() => {
    state=fresh();record('equiv').auto=['a','b','c'];
    if(mastered(6)||visibleGoal(6,goalDetails(6),true)!=='3/3 aciertos mínimos · Faltan destrezas'||!visibleGoal(6).includes('equivalencias'))return false;
    const q=i4cQuestion(9,'uptriangle',3,8,18,'tri6','continuous');
    if(!q.ask[0].startsWith('En el diseño de un sensor,')||!q.ask[1].startsWith('In a sensor design,'))return false;
    for(const lang of ['es','en']){
      state.lang=lang;
      if(titleOf('zero')!==(lang==='es'?'Casos especiales de las potencias':'Special cases of powers')||titleOf('powererror')!==(lang==='es'?'Elijo y compruebo propiedades':'Choosing and checking power rules'))return false;
      for(let g=0;g<6;g++)if(areaRef(spaces[g][5][0])!==spaceLabel(g))return false;
      pkm();const [student,teacher]=app.innerHTML.split('<details>');
      if(student.includes('Activity ID')||!teacher.includes('Activity ID'))return false;
    }
    return objectives.length===21&&spaces.length===6&&Object.keys(family).length===67&&investigations.length===9;
  }),true);
});

test('F2-04: completar solo Equivalencias en el sexto espacio pendiente no otorga Paso a paso', () => {
  assert.equal(run(() => {
    state=fresh();state.onboard=true;
    for (const [g,space] of spaces.entries()) if(g!==1){
      const id=objectives[space[5][0]][2][0];
      record(id).practiced.push(make(id,-1).signature);
    }
    const before=achievements.map(a=>a[5]());
    const z=state.equivInvestigation=newI4aInvest();
    Object.assign(z,{step:4,n:2,d:3,rule:1,pred:1,draft:'6'});
    i4aInvestAction('i4a-appcheck',0);
    if(!spaces.every(space=>space[5].some(visiblyStudied))||before[5]||achievements[5][5]())return false;
    return validState(state)&&JSON.stringify(before)===JSON.stringify(achievements.map(a=>a[5]()));
  }),true);
});

test('El bloque PKM coincide byte por byte con el HTML auditado', () => {
  const {execFileSync}=require('node:child_process');
  const fs=require('node:fs'),path=require('node:path');
  const cwd=path.resolve(__dirname,'../..');
  const previous=execFileSync('git',['show','95671d1d8ea8cdaae2619712e6553e219cb896c9:racionalesMYP3.html'],{cwd,maxBuffer:5000000});
  function block(buffer){
    const from=buffer.indexOf('function pkmCrc8'),end=buffer.indexOf('const mascot',from);
    assert.ok(from>=0&&end>from);
    return buffer.subarray(from,end);
  }
  const bytes=block(fs.readFileSync(path.join(cwd,'racionalesMYP3.html')));
  assert.equal(bytes.length,1082);
  assert.deepEqual(bytes,block(previous));
});
