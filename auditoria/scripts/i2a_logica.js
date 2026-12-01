// Desde la raíz: node --test auditoria/scripts/i2a_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){let nodes=new Map(),listeners={};function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,s){this.innerHTML+=s}});return nodes.get(id)}
const window={scrollTo(){},addEventListener(k,fn){listeners[k]=fn}};
let stack=[null],idx=0;const history={get state(){return stack[idx]},pushState(s){stack.splice(++idx);stack[idx]=s},replaceState(s){stack[idx]=s},back(){if(idx>0){idx--;listeners.popstate?.({state:stack[idx]})}},forward(){if(idx<stack.length-1){idx++;listeners.popstate?.({state:stack[idx]})}}};
const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')};const localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}};
return new Function("document","localStorage","window","history","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,history,{log(){}})}
const cases=[
  [
    "Modo inicial mixto y selección explícita",
    "(()=>{let a=worldSelection();if(a.mode!=='mixed'||!app.innerHTML.includes('Modo mixto'))throw Error('initial');selectWorldMode('chosen');if(!app.innerHTML.includes('disabled')||worldSelection().picks.length)throw Error('empty');applyWorldSelection();if(state.screen!=='worlds')throw Error('empty applied');toggleWorldChoice(7);selectWorldMode('direct');selectWorldMode('chosen');if(worldSelection().picks.join()!=='7'||state.prefs.length)throw Error('draft');applyWorldSelection();return state.screen==='home'&&state.prefs.join()==='7'&&!state.plain})()"
  ],
  [
    "Matemáticas directas, idioma y cancelación",
    "(()=>{go('worlds');selectWorldMode('direct');state.lang='en';render();if(worldSelection().mode!=='direct'||!app.innerHTML.includes('Direct maths'))throw Error('language');go('home');if(state.prefs.join()!=='7')throw Error('cancel');go('worlds');selectWorldMode('direct');applyWorldSelection();return state.plain&&state.prefs.length===0&&preferredWorlds().length===0})()"
  ],
  [
    "Cantidad y tipos pendientes",
    "(()=>{state=fresh();record('equiv').auto=['one','two','three'];let d=goalDetails(6);if(d.total!==3||d.minimum!==3||d.remaining!==2||d.missing.join()!=='reduce'||!d.conceptMissing||mastered(6))throw Error('false mastery');record('reduce').auto=['four'];if(mastered(6)||goalDetails(6).remaining!==1)throw Error('missing understanding');record('equiv').auto.push(i4aConceptQuestion(-1,'construct',2,3,3).signature);if(!mastered(6)||goalDetails(6).remaining!==0)throw Error('mastery');return goalDetails(19).minimum===6&&goalDetails(16).minimum===5})()"
  ],
  [
    "Nova prioriza trabajo iniciado y conserva borrador",
    "(()=>{state=fresh();state.onboard=true;state.plain=true;teaching('equiv');state.lessons.equiv.item.draft='7/';start(0,'practice','tree');go('home');if(!app.innerHTML.includes('data-id=\"equiv\"')||!app.innerHTML.includes('Retoma la microlección'))throw Error('untouched queue priority');go('exercise','practice:family:tree');current().draft='2';go('home');if(!app.innerHTML.includes('data-key=\"practice:family:tree\"'))throw Error('started work priority');return state.lessons.equiv.item.draft==='7/'&&state.work['practice:family:tree'].items[0].draft==='2'&&validState(state)})()"
  ],
  [
    "Navegación interna y borradores",
    "(()=>{state=fresh();state.onboard=true;go('home');go('space',1);go('objective',6);start(6,'practice','equiv');current().draft='7/';let key=state.active;save();history.back();if(state.screen!=='objective'||state.active!==6)throw Error('back objective');history.forward();if(state.screen!=='exercise'||state.active!==key||current().draft!=='7/')throw Error('forward draft');return validState(state)})()"
  ]
];
test('I2a · secuencia de preferencias, progreso y navegación',()=>{const run=boot(html);for(const [name,code] of cases)assert.equal(run(code),true,name)});
