// node --test auditoria/scripts/i2c_logica.js
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync('racionalesMYP3.html','utf8');
function boot(s,store=new Map()){
 let nodes=new Map();function node(id){if(!nodes.has(id))nodes.set(id,{textContent:id==='embedded-art'?'{}':id==='remote-default'?'true':'',innerHTML:'',classList:{toggle(){}},addEventListener(){},focus(){},setAttribute(){},querySelector(){return null},insertAdjacentHTML(_,v){this.innerHTML+=v}});return nodes.get(id)}
 const document={getElementById:node,addEventListener(){},documentElement:{},body:node('body')},localStorage={getItem(k){return store.get(k)??null},setItem(k,v){store.set(k,v)}},window={scrollTo(){},addEventListener(){}};
 return new Function("document","localStorage","window","console",s.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1]+"\nreturn code=>eval(code);")(document,localStorage,window,{log(){}});
}
const cases=[
  [
    "Entradas según el tipo sin restringir equivalencias",
    "(()=>{let q=make('tree',-1),e=explicitEquiv(3,5,4,true);return integerResponse(q)&&integerResponse(e)&&responseKeys(q).length===0&&responseKeys(e).length===0&&assess(e,{draft:'24/2'}).ok&&responseKeys({id:'percent',type:'num',percentPoints:true}).includes('%')&&responseKeys({id:'add',type:'num'}).includes('/')})()"
  ],
  [
    "Recta: descripción distingue posición, no da fracción resuelta",
    "(()=>{state.lang='es';let a=lineDescription(3,-2),b=lineDescription(3,2),c=lineDescription(3,0);state.lang='en';return a.includes('2 marcas pequeñas a la izquierda')&&b.includes('2 marcas pequeñas a la derecha')&&c.includes('cero')&&a!==b&&lineDescription(3,null).includes('No point marked')&&!a.includes('-2/3')})()"
  ],
  [
    "Error de formato sin intento y título localizado",
    "(()=>{state=fresh();state.onboard=true;teaching('equiv');current().draft='1 2';check();let ok=current().attempts===0&&app.innerHTML.includes('Escribe el número que falta')&&document.title.includes('Aprende con Nova')&&app.innerHTML.includes('id=\"i2c-feedback\"');state.lang='en';render();return ok&&document.title.includes('Learn with Nova')&&validState(state)})()"
  ],
  [
    "Feedback, ayuda y dominio preservados",
    "(()=>{state=fresh();state.onboard=true;start(6,'practice','equiv');current().draft='999';check();let x=current();if(x.attempts!==1||!app.innerHTML.includes('tabindex=\"-1\" class=\"i2c-feedback-text\"'))throw Error('feedback');giveHint();if(x.hints!==1||!app.innerHTML.includes('i2b-hint-title'))throw Error('hint');return !x.finished&&!record('equiv').auto.length&&validState(state)})()"
  ]
];
for(const [name,code] of cases)test(name,()=>assert.equal(boot(html)(code),true));
