const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const F=(n,d)=>{let g=gcd(n,d)||1;return [n/g*Math.sign(d),Math.abs(d/g)]};
const val=a=>a[0]/a[1];
let bad=0,tot=0;
const ext=[];for(let k=-10;k<=10;k++)ext.push([F(k,10),F(k+1,10)]);
for(const [lo,hi] of ext){
 for(let t=0;t<300000;t++){
  const d=1+Math.floor(Math.random()*1e7); const near=Math.random()<.5?lo:hi;
  const n=Math.round(near[0]/near[1]*d)+Math.floor(Math.random()*5)-2; if(Math.abs(n)>1e7)continue;
  const p=F(n,d); tot++;
  const fl=val(p)>val(lo)&&val(p)<val(hi);
  const ex=BigInt(p[0])*BigInt(lo[1])>BigInt(lo[0])*BigInt(p[1])&&BigInt(p[0])*BigInt(hi[1])<BigInt(hi[0])*BigInt(p[1]);
  if(fl!==ex)bad++;
 }}
console.log({tot,bad});
