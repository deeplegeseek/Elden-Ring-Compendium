
function cycle43(){return B.cycle43[F.cycle-2]||Array(8).fill(1)}
function stance43(v){return v==null?null:round(v*cycle43()[0])}
function resist43(e,k){
 if(F.cycle<=1)return 1
 if(!e.res43)return null
 return cycle43()[1+k]*e.res43[k+1]
}
function cycleHint43(e){
 const t=tx30
 if(F.cycle===1)return ''
 const x=cycle43()
 return '<p data-native>'+t('本周目削韧承伤 ×','Stance taken ×')+x[0]+' · '+t('出血抗性 ','Blood resistance ')+(e.res43?'×'+e.res43[3]+' ×'+x[3]+' (#'+e.res43[0]+')':t('目标周目记录缺失，异常阈值停算','No target scaling, thresholds unavailable'))+'<br><small>'+t('先按目标游戏通关效果与周目表换算首次阈值，后加各档抗性。取整顺序待核。','Target and journey rates applied before later flat increases. Rounding is provisional.')+'</small></p>'
}
function coverage43(){
 const t=tx30,[n,a,b,d,f,m]=B.stats43
 return '<details data-native><summary>'+t('数据覆盖与未匹配项','Data coverage and gaps')+'</summary><p>'+t('攻击编号 ','Attack IDs ')+n+t('。常规补正非 100% 的有 ',' · normal rates other than 100% ')+a+t('，byPoint 非 100% 的有 ',' · byPoint other than 100% ')+b+t('，两列不同 ',' · differing ')+d+t('。固定异常已关联 ',' · fixed buildup ')+f+t(' 个编号，另有按弹号区分的记录 ',' · projectile-specific ')+m+'</p><p>'+t('有阶段资料的 Boss 记录 23 / 245，自动切换只覆盖有事件依据的部分。独立蹲击记录 94 / 457，沿用翻滚攻击的条目为估算。5 把镰刀副手第 5 击、咒剑士圆刃刀倒地刺击未匹配。1181 只有文本。','Boss phase records 23 / 245. Only event-supported transitions are automatic. Dedicated crouch records 94 / 457. Roll proxies are estimates. Unmatched: fifth offhand strike of five reapers, Curseblade’s Cirque ground stab. 1181 is text only.')+'</p></details>'
}
function source43(track){
 const x=B.sources43[track?.[0]]
 return x?.bullets?.[track?.[3]]||x?.base
}
function assignProc43(e,k,id,max,at){
 const p=B.proc43[id]
 if(!p||[2,5,6,260][k]!==p[0])return null
 const rate=k>=2?(e.burst43?.[k-2]??1):1
 return {at,k,id,rate,unit:Math.floor(max*p[1]*rate/100+1e-7)+p[2],duration:p[3],period:p[4],end:at+p[3]}
}
function procTotals43(events,end){
 let dot=0,burst=0
 for(const ev of events){
  const n=ev.k<2?Math.floor((Math.min(end,ev.end)-ev.at+1e-7)/ev.period):1
  ev.count=Math.max(0,n);ev.damage=ev.unit*ev.count
  if(ev.k<2)dot+=ev.damage;else burst+=ev.damage
 }
 return {dot,burst,events}
}
function summary43(a){
 const t=tx30,p=a.proc43
 let h='<div data-native class="scope42"><label><input type="checkbox" '+(F.proc43?'checked':'')+' onchange="F.proc43=this.checked;fight()"> '+t('另算异常爆发与持续伤害（实验）','Estimate proc and periodic damage separately (experimental)')+'</label>'
 if(!F.proc43)return h+'<small>'+t('默认仅统计直伤和异常累积。','Direct damage and buildup only by default.')+'</small></div>'
 h+=table([t('直伤','Direct'),t('出血 / 冻伤爆发','Bleed / frost'),t('毒 / 腐败持续伤害','Poison / rot'),t('含已知异常的理论合计','Theoretical sum')],[[a.missing?'—':a.hp,p.burst,p.dot,a.missing?'—':a.hp+p.burst+p.dot]])
 if(p.events.length)h+=table(['s',t('异常','Status'),t('效果编号','Effect'),t('百分比修正','HP rate factor'),t('单次','Each'),t('次数','Ticks'),t('伤害','Damage')],p.events.map(v=>[v.at,t(elements[v.k+5],names33[v.k]),v.id,v.rate,v.unit,v.count,v.damage]))
 return h+'<small>'+t('按起手时点和当前血条上限试算。持续伤害从第一个完整间隔起计至组合结束、到期或换血条。中毒、腐败和冻伤期间暂停同类累积。未计火焰解冻、冻伤易伤、过量扣血截断及事件免疫。缺参数不计，不改变直伤时间轴的转阶段或剩余生命。','Uses action starts and max HP of the current bar. Full ticks only until expiry, new bar or sequence end. Poison, rot and frost block reapplication while active. Thaw, vulnerability, overkill and scripted immunity excluded. Missing effects omitted. Direct-only HP and phase timing unchanged.')+'</small></div>'
}
function preview43(){
 if(!draft31)return ''
 const t=tx30,e=target(),a=calculate31([{...draft31,reps:1}],e)
 const out=a.built43.map((v,k)=>{
  if(!v)return ''
  const lim=limit33(e,k,0)
  return t(elements[k+5],names33[k])+' '+round(v)+' / '+(lim??'—')+(lim?t(' · 约 ',' · ~')+Math.ceil(lim/v)+t(' 次',' actions'):'')
 }).filter(Boolean)
 return '<small data-native>'+t('单次累积 / 首阈值（忽略衰减）','Buildup / first threshold (before decay)')+' · '+(out.join('　')||t('无已识别累积','No identified buildup'))+'</small>'
}
function key43(k){return k?.replace(/^Left 2H · /,'').replace(/^[12]h Crouch R1$/,'Crouch R1')}
function result43(g,e){
 const c={...panel40(g),aim42:!!F.aim42},t=tx30
 const fail=why=>({why})
 if(F.mode==='weapon'){
  const base=available(b),chosen=base.find(m=>m[0]===F.move)||base[0]
  if(!chosen)return fail(t('请先选择动作','Choose an action'))
  const list=available(c),m=list.find(x=>x[0]===chosen[0])||list.find(x=>key43(x[0])===key43(chosen[0]))
  if(!m||m.parry41)return fail(t('缺少该动作或无直伤','Move unavailable or no direct damage'))
  if(chosen.ammo&&m.ammo!==chosen.ammo)return fail(t('弹药种类不符','Different ammo'))
  const skip=mask42(chosen)
  if(skip.length&&chosen.hands39!==m.hands39)return fail(t('左右段序不符','Different hit sequence'))
  const sub=partial42(m,skip)
  if(!sub)return fail(t('未选命中段','No hits'))
  const v=calcWeapon(c,e,sub)
  return {values:[sumHits(v.hits),v.st,v.r.lack.length,uncertain32(c,sub)]}
 }
 if(F.mode==='spell'){
  const v=castSpell(c,e)
  return v.hits.length?{values:[sumHits(v.hits),v.st,v.lack,true]}:fail(t('无独立直伤','No direct damage'))
 }
 if(F.mode!=='skill'||draft31?.kind!=='skill'||!draft31.parts?.length)return fail(t('请先选择战技命中段','Select skill hits first'))
 const from=draft31
 const side=leftGrip42(c)||(!c.two&&from.side41==='L')
 const hand=side?left39(c):c
 if(!hand.weapon||art41(hand)!==from.art33)return fail(t('当前出手武器战技不符','Different equipped skill'))
 const x=B.items[hand.weapon],v=x.weaponFields?.[0]
 if(from.ammo&&B.ammo29[from.ammo]?.[0]!==x.ammo29)return fail(t('弹药种类不符','Different ammo'))
 if(from.art33===103&&from.parts.some(([z])=>z[0]===301811901))return fail(t('旧版龙戟专属段','Legacy exclusive hit'))
 if(hand.weapon!==from.weapon&&from.parts.some(([z])=>!from.ammo&&!allows43(from.art33,x,v,z[0])))return fail(t('派生或攻击编号不兼容','Incompatible branch or hit'))
 const s={...from,...copy39(hand),two:side?leftGrip42(c)||!shield39(hand.weapon):c.two,side41:side?'L':'R',left39:copy39(side?c:left39(c)),spares:side?leftBuild39(c).spares:c.spares}
 const old=b
 try{b=c;const v=roll31(s,e,c.time||0);return {values:[v[0],v[1],v[2],v[3]||hand.weapon!==from.weapon||s.two!==from.two]}}finally{b=old}
}
function allows43(id,weapon,v,h){
 return [1165,1166,8000,4990,5590].includes(id)?true:id===305?h===2140||h===2141:weapon.typ===89?Math.floor(h/1000)%10000===v:[0,v,Math.floor(v/100)*100].includes(Math.floor(h/1000)%10000)
}
function compareResult42(g,e){return result43(g,e).values||null}
let search43=null
function artIndex43(){
 if(search43)return search43
 const groups={},en={}
 for(const [key,v]of Object.entries(DB.dict30))en[v]??=key
 for(const o of all)if(o.w||o.t==='战灰')(groups[B.items[o.id]?.skillId]??=[]).push(o)
 return search43=Object.entries(B.skills).map(([id,v])=>{
  const gear=groups[id]||[],name=en[v[0]]||''
  return {id,v,gear,en:name,key:[id,name,v[0],...gear.flatMap(o=>[o.n,o.en])].join(' ').toLowerCase()}
 })
}

function skillSide43(){
 return F.mode==='skill'?draft31?.side41==='L':F.move?.startsWith('Left')
}
function recommend43(left=!!skillSide43()){
 const t=tx30,e=target41(target(),F),slot=left?left39(b):b,isSkill=F.mode==='skill'
 const pool=all.filter(o=>o.w&&(F.full32||fav.includes(o.id)||o.id===slot.weapon))
 ranked=[]
 for(const o of pool){
  const g=bare39(o.id)
  g.ash=''
  if(isSkill&&art41(g)!==draft31?.art33){
   const found=ashes(o).find(z=>B.items[z.id].skillId===draft31?.art33)
   if(!found)continue
   g.ash=found.id
  }
  for(const w of aff39(g)){
   const a={...g,aff:w.affinityId,up:Math.min(F.full32?99:slot.up,DB.reg.reinforceTypes[w.reinforceTypeId].length-1)}
   const c=left?{...b,left39:a,spares:b.spares.map((k,j)=>j===2?o.id:k)}:{...b,...a}
   if(compute(c).ratio>=.7)continue
   const v=compareResult42(c,e)
   if(v&&v[0]>0&&!v[2])ranked.push({c,hand:a,hit:v[0],st:v[1],estimate:v[3]})
  }
 }
 ranked.sort((a,b)=>b.hit-a.hit)
 pop('<div data-native><h2>'+t(left?'左手候选':'右手候选',left?'Left candidates':'Right candidates')+'</h2><p>'+t('固定另一手和当前动作。默认当前武器与收藏，全库按满强化。候选不带临时附魔，战技须兼容，负重低于 70%。','Other hand and action fixed. Favorites or full database at maximum level. No temporary coatings. Compatible skills only. Load below 70%.')+'</p>'+(ranked.length?table([t('装备','Equipment'),t('直伤','Direct'),t('削韧','Stance'),''],ranked.slice(0,10).map((v,i)=>[gear42(v.hand),v.hit+(v.estimate?' ≈':''),v.st??'—',btn(t('采用','Use'),'b=ranked['+i+'].c;dlg.close();fight()')])):t('无符合条件的候选','No matching candidates'))+'</div>')
}
function candidateButtons43(){
 if(F.mode==='spell')return ''
 if(F.mode==='weapon'&&motion33(draft31||{})?.hands39)return btn(tx30('比较右手候选','Compare right'),'recommend43(false)')+btn(tx30('比较左手候选','Compare left'),'recommend43(true)')
 return btn(tx30('比较候选武器','Compare weapons'),'recommend43()')
}

