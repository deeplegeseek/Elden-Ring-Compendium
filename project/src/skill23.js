
// Source of the scalar and per-channel overrides: local ReinforceParamWeapon and AttackElementCorrectParam.
function skillAttack(c,r,z,e,boost=1){
 const [h,aid,mv,base,at,rate,flat,bullet]=z
 const [override,add,one,source]=B.attackRules[aid]
 const [,sa,p1,p2]=B.items[c.weapon].weaponFields
 const w=r.w,lv=Math.min(c.up,DB.reg.reinforceTypes[w.reinforceTypeId].length-1)
 const stage=DB.reg.reinforceTypes[w.reinforceTypeId][lv],rate0=B.baseRates[w.reinforceTypeId][lv]
 const correction=override<0?w.attackElementCorrectId:override
 const grid=B.element[correction],coef=Object.fromEntries(w.attributeScaling)
 const type=[2,1,3,0][at===253?p1:at===252?p2:at]
 const direct=base.some(Boolean)&&!!(bullet||add)
 const stats=r.stats.slice(3)
 if(c.two&&!one&&!w.paired)stats[0]=Math.floor(stats[0]*1.5)
 const hand=one&&c.two?compute({...c,two:false,action:-1}):r
 const power=base.map((n,i)=>{
  if(!direct||!n)return 0
  const graph=DB.reg.calcCorrectGraphs[w.calcCorrectGraphIds?.[i]??0]
  let scale=1
  for(const [j,replace,influence] of grid?.[i]||[]){
   const k=keys[j]
   if(stats[j]<(w.requirements[k]||0)){scale=.6;break}
   scale+=(replace<0?coef[k]||0:replace/100)*stage.attributeScaling[k]*interpolate(stats[j],graph)*influence/100
  }
  return n*rate0*scale
 })
 const vec=mv.map((m,i)=>(hand.dmg[i]*m*.01+power[i]*r.atk[i])*boost)
 const note=!direct?'':!grid?'补正缺行，按无额外补正预览':source===1?'特殊来源，补正为估算':w.reinforceTypeId===8600?'本机强化曲线异常':''
 const valid=(!vec[0]||type!=null)&&(!direct||rate0>0)&&vec.some(x=>x>0)
 return {power,rate0,correction,note,hit:valid?sumHits([damage(e,vec,type??0)]):null,stance:round((sa*rate*.01+flat)*(r.mul.saAttackPowerRate||1))}
}

