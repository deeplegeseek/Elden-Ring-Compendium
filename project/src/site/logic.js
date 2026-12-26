const series36={A2080:[3,5,10],A2081:[6,8,13],A1250:[4,6,11],G11013:[9,13,20]}
'use strict';
const attributes=['生命力','集中力','耐力','力气','灵巧','智力','信仰','感应'],keys=['str','dex','int','fai','arc'];
const affinities=['标准','厚重','锋利','优质','火焰','焰术','雷电','神圣','魔力','寒冷','毒','血','神秘'];
const elements=['物理','魔力','火','雷','圣','毒','猩红腐败','出血','冻伤','睡眠','发狂','咒死'];
const origins=['流浪骑士','剑士','勇者','盗贼','观星者','预言家','密探','武士','囚犯','无用之人'];
const moves=['轻击首段','重击首段','蓄满重击','跳跃轻击','跳跃重击','防御反击'];
const round=n=>Math.round(n*100)/100;
const init=()=>({origin:9,stats:Array(8).fill(10),weapon:'W11010000',aff:0,up:0,two:false,armor:['','','',''],tal:['','','',''],mix:['',''],aura:'',body:'',time:0,action:0,full:false});
function interpolate(x,stages){
 let i=1;while(i<stages.length-1&&x>stages[i].maxVal)i++;
 const a=stages[i-1],b=stages[i],p=a.adjPt;
 let t=Math.min(1,Math.max(0,(x-a.maxVal)/(b.maxVal-a.maxVal||1)));
 t=p>0?t**p:p<0?1-(1-t)**-p:t;
 return a.maxGrowVal+t*(b.maxGrowVal-a.maxGrowVal)
}
function variants(o){return DB.reg.weapons.filter(w=>w.key===o.w)}
function weaponStats(w,up,stats,two){
 const r=DB.reg,levels=r.reinforceTypes[w.reinforceTypeId],lv=levels[Math.min(up,levels.length-1)];
 const a=Object.fromEntries(keys.map((k,i)=>[k,stats[i+3]]));
 if((two&&!w.paired)||[50,51,53,56].includes(w.weaponType))a.str=Math.floor(a.str*1.5);
 const lack=keys.filter(k=>a[k]<(w.requirements[k]||0));
 const scaling=Object.fromEntries(w.attributeScaling),attack=Object.fromEntries(w.attack);
 w.statusSpEffectParamIds?.forEach((id,j)=>{if(id)Object.assign(attack,r.statusSpEffectParams[id+(lv['statusSpEffectId'+(j+1)]||0)])});
 const data=[],spell=[],coeff=keys.map(k=>(scaling[k]||0)*lv.attributeScaling[k]);
 for(let i=0;i<12;i++){
  const base=(attack[i]||0)*(lv.attack[i]??1);
  const corr=i<5?r.attackElementCorrects[w.attackElementCorrectId][i]||{}:[5,7,9,10].includes(i)?{arc:true}:{};
  const graph=r.calcCorrectGraphs[w.calcCorrectGraphIds?.[i]??(i<5?0:6)];
  let multi=1;
  for(const k of keys)if(corr[k]){
   if(lack.includes(k)){multi=.6;break}
   const v=(corr[k]===true?scaling[k]||0:corr[k])*lv.attributeScaling[k];
   if(v)multi+=v*interpolate(a[k],graph)
  }
  data.push(base*multi);
  if(i<5&&(w.sorceryTool||w.incantationTool))spell.push(Math.floor(100*multi))
 }
 return {data,spell,lack,coeff,max:levels.length-1,ar:Math.floor(data.slice(0,5).reduce((a,b)=>a+b,0))}
}
const conditions={A2130:2,G11014:2,A2180:3,A2200:5,A8040:'two',A2050:'full'};
const unconditional=new Set(['A2000','A2010','A2020','A2030','G11028','G11029','G11030','G11031','G2011050','G6600','G6050','G1210','A2160','A2170']);
function castDex101(c,stats,hands){
 const ids=new Set([...c.tal,...(hands||[c.weapon,c.spares?.[2]])])
 return Math.min(70,stats[4]+[...ids].reduce((n,id)=>n+(B.dex101[id]||0),0))
}
function defensePanel101(c,r){
 const curve=(id,x)=>{
  const row=B.defenseCurves101[id]
  let j=1;while(j<4&&x>row[j])j++
  return row[j+4]+(row[j+5]-row[j+4])*(Math.min(row[j],Math.max(row[j-1],x))-row[j-1])/(row[j]-row[j-1])
 }
 const base=curve(102,r.level+79),s=r.stats
 const flat=[curve(130,s[3]),curve(132,s[5]),curve(133,s[0]),0,curve(135,s[7])].map(n=>Math.floor(base+n+1e-6))
 // Resident resistance effects stay active on the back. Reserve slots only
 // contribute weight. Count a given effect once even with matching weapons.
 const bonuses=new Map()
 for(const id of [c.weapon,c.spares?.[2],...c.mix]){
  const fx=B.resistGear102?.[id]
  if(fx&&(fx.duration<0||c.time<fx.duration))bonuses.set(fx.id,fx.res)
 }
 // Use the same activation and duration checks as the rest of compute().
 const body=r.active101.includes(c.body)?B.buffCatalog[c.body]:null
 const res=[s[0],s[2],s[1],s[7]].map((v,j)=>{
  const i=[0,2,4,6][j]
  const equipped=c.armor.reduce((n,id)=>n+(DB.items[id]?.res?.[i]||0),0)+c.tal.reduce((n,id)=>n+(B.resistance101[id]?.[j]||0),0)
  let bonus=body?.res[j]||0
  for(const points of bonuses.values())bonus+=points[j]
  return Math.floor(curve(j===3?116:110,r.level+79)+curve(j===3?126:120,v)+1e-6)+equipped+bonus
 })
 return {flat,res,dex:castDex101(c,s)}
}
function compute(b){
 const item=DB.items[b.weapon],w=variants(item).find(v=>v.affinityId===b.aff)||variants(item)[0];
 let stats=b.stats.slice(),weight=item.weight,poise=0,def=Array(8).fill(1),atk=Array(5).fill(1),extra=Array(5).fill(1),mul={},warnings=[],regen=0;
 let coat=Array(12).fill(0)
 if(typeof B!=='undefined'&&B){
  for(const id of b.spares||[])if(id)weight+=DB.items[id].weight
 }
 if(b.oath41)stats=stats.map(v=>v+b.oath41)
 if(b.rune30==='G191')stats=stats.map(v=>v+5)
 if(b.rune30==='G192')Object.assign(mul,{maxHpRate:1.15,maxMpRate:1.15,maxStaminaRate:1.15})
 if(b.rune30==='G193')mul.maxHpRate=1.25
 if(b.rune30==='G190')mul.maxHpRate=DB.items.G190.arcRate101
 const post101=[1,1,1,1,1],active101=[]
 let holy101=0
 for(const group of ['aura','body']){
  const id=b[group],u=typeof B!=='undefined'&&B?.buffCatalog?.[id]
  if(!u||u.group!==group)continue
  const o=DB.items[id],duration=u.duration*(b.tal.includes('A3060')&&o.spell?1.3:1)
  if(+b.time>=duration){warnings.push(o.n+' 已结束');continue}
  active101.push(id)
  for(let j=0;j<5;j++)post101[j]*=u.post[j]
  def=def.map((x,j)=>x*u.taken[j<5?j:0]*(b.perfume101&&u.bubble?u.bubble[j<5?j:0]:1))
  holy101+=u.holy||0
  if(u.sp!==1)mul.maxStaminaRate=(mul.maxStaminaRate||1)*u.sp
  regen+=u.regen
 }
 const ids=[...b.armor,...b.tal,...b.mix].filter(Boolean)
 for(const id of ids){
  const o=DB.items[id],e={...o.effect};
  if(o.slot!=null||o.t==='护符')weight+=o.weight;
  if(id==='A8050'&&!b.kill||id==='A8060'&&!b.madness||id==='A8100'&&!b.spirit){warnings.push(o.n+' 未触发');continue}
  if(id==='A8230'&&!b.mercy41||id==='P680000'){
   if(!(id==='A8230'?b.crit:b.blood))warnings.push(o.n+' 未触发')
   else if(b.time>=20)warnings.push(o.n+' 已结束')
  }
  if(!b.segment41&&id==='A8230'&&(b.mercy41||b.crit&&b.time<20))atk=atk.map(x=>x*1.2)
  if(id==='A8160'){
   if(b.segment41||b.casting49)continue
   if(!b.sleep){warnings.push('托莉娜的微笑 未触发');continue}
   e.effectEndurance=30;for(let i=0;i<5;i++)e['atk'+i]=1.2
  }
  if(id==='P680000'&&b.blood&&b.time<20)atk=atk.map(v=>v*1.1)
  const series=series36[id]
  if(series&&b.stack&&(id!=='G11013'||b.time<180))atk=atk.map(v=>v*(1+series[b.stack-1]/100))
  if(id==='A2040'&&b.low)atk=atk.map(v=>v*1.2)
  
  
  if(o.cuts){poise+=o.poise;o.cuts.forEach((v,i)=>def[i]*=v)}
  if(id==='A8190'){def=def.map((x,j)=>x*B.equipment101[20381901].taken[j<5?j:0]);continue}
  if(id==='P2010000'||id==='P2020000'){
   const rot=id==='P2010000',u=B.equipment101[rot?6201001:6202001]
   if(!(rot?b.rot:b.madness))warnings.push(o.n+' 未触发')
   else if(b.time>=u.duration)warnings.push(o.n+' 已结束')
   else for(let j=0;j<5;j++)post101[j]*=u.post[j]
   continue
  }
  if(id==='P5000100'||id==='P5320000'||id==='P1120000'||id==='A8220'||id==='A3070'||B.resistance101[id]||spellblade101(id))continue
  if((id==='A2160'&&!b.blood)||(id==='A2170'&&!b.rot)){warnings.push(o.n+' 未触发');continue}
  if(id==='G11016'||id==='G11017')continue
  if(e.effectEndurance&&b.time>=e.effectEndurance*(b.tal.includes('A3060')&&o.spell?1.3:1)){warnings.push(o.n+' 已结束');continue}
  if(id==='A6020'||b.segment41&&B.fx41[id])continue
  if(!Object.keys(e).length){if(o.detail29||series||['A2110','A8210','A8230','P680000'].includes(id))continue;if(o.slot==null||o.info.includes('提升'))warnings.push(o.n+' 特效未计入');continue}
  const c=conditions[id],ok=c==='two'?b.two&&!w.paired&&w.weaponType<50:c==='full'?b.full:c===3?[3,4].includes(b.action):c===b.action;
  if(c!==undefined&&!ok)warnings.push(o.n+' 条件未满足')
  for(const [k,v] of Object.entries(e)){
   if(/^s\d$/.test(k))stats[+k[1]]+=v;
   if(k.startsWith('def')){
    const j=+k[3]
    if(id==='A4060'||id==='A4080'&&!b.low||id==='A4090'&&!b.full||id==='G11008'&&!b.bubble){warnings.push(o.n+' 条件减伤未计入');continue}
    def[j]*=v;if(!j)for(let n=5;n<=7;n++)def[n]*=v
   }
   if(k.startsWith('atk')){
    if(unconditional.has(id)||['A8050','A8060','A8100','A8160'].includes(id)||id.startsWith('P5160'))atk[+k[3]]*=v
    else if(ok)extra[+k[3]]*=v
    else if(c===undefined&&!B.armorSpellPassives?.[id]&&!B.attackPassives102?.[id]&&!['A3000','A3001','A3040','A3050','A3090'].includes(id)&&!['P930100','P5230100','A1230','A1231'].includes(id)&&!(id==='A2040'&&b.low))warnings.push(o.n+' 特殊攻击加成未计入')
   }
   if(k==='staminaRecoverChangeSpeed')regen+=v
   if(Number.isFinite(v)&&v>0&&['maxHpRate','maxMpRate','maxStaminaRate','equipWeightChangeRate','toughnessDamageCutRate','saAttackPowerRate'].includes(k))mul[k]=(mul[k]||1)*v
  }
 }
 if(!b.segment41&&[3,4].includes(b.action)&&['P930100','P5230100'].includes(b.armor[1]))extra=extra.map(x=>x*(DB.items[b.armor[1]].effect.atk0||1.1))
 if(b.action===5&&b.mix.includes('G2011070')&&b.time<300)extra=extra.map(x=>x*(1+.2*(b.guard||0)))
 stats=stats.map(x=>Math.min(99,x))
 if(typeof B!=='undefined'&&B&&!b.over41&&b.coat)coat=coatValues(b,warnings,stats)||coat
 const derived=DB.curves.map((values,i)=>interpolate(stats[Math.min(i,2)],Array.from({length:5},(_,j)=>({maxVal:values[j],maxGrowVal:values[j+5],adjPt:values[j+10]}))))
 const [hp,fp,sp,capacity]=derived.map((v,j)=>{const m=mul[['maxHpRate','maxMpRate','maxStaminaRate','equipWeightChangeRate'][j]]||1;return j===3?Math.round(v*m*10)/10:Math.floor((j===2?Math.round(v):Math.floor(v))*m+1e-6)})
 if(b.tal.includes('A2110'))atk[0]*=weight<8?1.15-weight*.001875:weight<16?1.135-(weight-8)*.005625:weight<20?1.09-(weight-16)*.013125:weight<30?1.0375-(weight-20)*.00375:1
 if(b.tal.includes('A8210'))def=def.map(v=>v*(weight>=capacity ? .8 : weight>=.7*capacity ? .9 : 1))
 if(b.oil&&b.mix.includes('G2011040')&&b.time<30)atk[2]*=1.2
 if(b.zone)atk[1]*=1.225
 const result=weaponStats(w,b.up,stats,b.two)
 result.data=result.data.map((v,i)=>v+coat[i])
 if(b.holy41||holy101)result.data[4]+=b.holy41||holy101
 if(b.buffData41)result.data=apply41(result.data,b.buffData41,mul)
 result.post101=post101;result.active101=active101
 const dmg=result.data.slice(0,5).map((v,i)=>v*atk[i]),power=Math.floor(dmg.reduce((a,v,i)=>a+v*post101[i],0)),actionPower=Math.floor(dmg.reduce((a,v,i)=>a+v*extra[i]*post101[i],0));
 const p=item.pose?.[b.action+(b.two?6:0)],stance=p&&Number.isFinite(+p)?round(+p*(mul.saAttackPowerRate||1)):p||'—'
 const ratio=round(weight)/(derived[3]*(mul.equipWeightChangeRate||1))
 return {...result,capacityRaw101:derived[3]*(mul.equipWeightChangeRate||1),coating41:b.buffData41,atk,extra,mul,stats,w,hp,fp,sp,capacity,level:b.stats.reduce((a,b)=>a+b)-79,weight:round(weight),roll:ratio<.3?'轻':ratio<.7?'中':ratio<1?'重':'超重',ratio,regen,poise:Math.floor(poise/(mul.toughnessDamageCutRate||1)+.00001),def:def.map(x=>round((1-x)*100)),power,actionPower,dmg,stance,warnings:[...new Set(warnings)]}
}
function spellblade101(id){return ['P130000','P130100','P130200','P130300','P131100'].includes(id)}
