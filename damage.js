'use strict';
function mitigate(a,d){
 if(a<=0)return 0
 const r=a/d
 if(r<.125)return .1*a
 if(r<1)return a*(.1+.3*((r-.125)/.875)**2)
 if(r<2.5)return a*(.7-.3*((r-2.5)/1.5)**2)
 return a*(.9-.2*(Math.max(0,8-r)/5.5)**2)
}
function damage(e,vec,kind){
 return vec.map((v,i)=>{
  const k=i?i+3:kind
  return mitigate(v*e.bless,e.d[k])*(1-e.cut[k]/100)*(e.factor41||1)*([1,4].includes(i)?e.magic41||1:1)
 })
}
if(typeof module!=='undefined')module.exports={mitigate,damage}
