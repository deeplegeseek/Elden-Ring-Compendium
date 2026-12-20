
// Independent, read-only lookup. No changes to the current action or combo.
function advanced44(key){
 const t=tx30,keys=Object.keys(B.dlcEvents)
 if(!keys.includes(key))key=keys.find(k=>B.eventNames[k][0]===art41(leftSkill41()?left39(b):b))||keys[0]
 const name=k=>{const n=EN30?B.skills[B.eventNames[k][0]]?.[0]||B.eventNames[k][1]:B.eventNames[k][1];return (EN30?Object.keys(DB.dict30).find(x=>DB.dict30[x]===n)||n:n)+' · '+k}
 pop('<div data-native><h2>'+t('高级数据查询 · DLC 动画参数','Advanced data · DLC animation events')+'</h2>'+sel(t('战技与动画编号','Skill and animation'),keys.map(k=>opt(k,name(k),key)).join(''),'advanced44(this.value)')+'<p>'+t('仅供查阅，不改变当前组合。相同攻击编号可能重复引用，不能直接相加。','Read only. Repeated attack IDs do not imply multiple hits.')+'</p>'+table([t('帧','Frame'),t('行为','Behavior'),t('攻击','Attack'),t('倍率 %','Motion %'),t('基础值','Base')],B.dlcEvents[key].map(z=>[z[9],z[0],z[1],z[2].join('/'),z[3].join('/')]))+((B.eventNames[key][0]===art41(b))?poise31(b.weapon,'',null,key):'')+'</div>')
}
function throw44(c,e,key){
 const g=B.goods44[key],r=compute({...c,action:-1,segment41:true,two:false,buffData41:null,over41:true})
 const [tag,base]=B.main44.A2210,[,tag2,extra]=B.resident43.A2210
 const jar=c.tal.includes('A2210')?(g.cats.includes(tag)?base:g.cats.includes(tag2)?extra:1):1
 const vec=g.vec.map((x,j)=>x*jar*r.atk[j]*r.extra[j]*(1+g.scales[j].reduce((a,[i,m,k])=>a+m*interpolate(r.stats[i],DB.reg.calcCorrectGraphs[k]),0)))
 const hit=damage(e,vec,g.type)
 return {hp:sumHits([hit]),st:stance43(g.sa*(r.mul.saAttackPowerRate||1),e),r,jar,fire:hit[2]>0}
}
function goodsUI44(e){
 const t=tx30,key=F.goods44,g=B.goods44[key],v=throw44(b,e,key)
 return '<div data-native>'+sel(t('消耗道具','Consumable'),Object.keys(B.goods44).map(k=>opt(k,item31(k),key)).join(''),'F.goods44=this.value;fight()')+
 '<div class="metrics">'+metric(t('单次直伤','Hit damage'),v.hp)+metric(t('削韧','Stance damage'),v.st)+metric('FP',fp33({kind:'goods',goods44:key}))+metric(t('友好壶倍率','Companion Jar'), '×'+v.jar)+'</div><small>'+t('一次投掷按一个代表命中段估算。烟雾只计一次接触，多弹和后续爆炸不自动叠加。未计库存、精力、自身异常和特殊种族加成。','One representative hit per throw. Clouds count once. Extra projectiles, follow-ups, supply, stamina, self-buildup and special target bonuses excluded.')+'</small><details><summary>'+t('本机参数','Local parameters')+'</summary>Bullet '+g.bullet+' · Atk '+g.id+' · '+t('基础物 / 魔 / 火 / 雷 / 圣 ','Base physical / magic / fire / lightning / holy ')+g.vec.join(' / ')+'</details></div>'
}


