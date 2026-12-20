
// 3.9 — action metadata lives on reconstructed moves, never on imported steps.
function art41(c){return (B.items[c.ash]||B.items[c.weapon])?.skillId}
function artName41(c){const n=B.skills[art41(c)]?.[0];return n?(EN30?Object.keys(DB.dict30).find(k=>DB.dict30[k]===n)||book[c.ash]?.en||n:n):'—'}
function label41(k){
 if(EN30)return k
 return k.replace('Left 2H · ','左手双手握持 · ').replace('Left · ','左手 · ').replace('Right · ','右手 · ').replace('Offhand L1','副手轻击').replace('1h Weak-Point Riposte','弱点处决').replace('Riposte','正面处决').replace('Backstab (Ground Stab, PvE)','倒地刺击').replace('Backstab','背刺').replace('Shieldpoke','举盾刺击').replace('Parry','弹反').replace('Mounted','骑乘').replace('Feint','变招').replace('Crouch R1','蹲击 / 蹲戳').replace('Crouching L1','双持蹲击').replace('Rolling','翻滚').replace('Running','跑动').replace('Backstep','后撤').replace('Jumping','跳跃').replace('Guard Counter','防御反击').replace('Charged','蓄满').replace('R1','轻击').replace('R2','重击').replace('1h ','单手 ').replace('2h ','双手 ')
}
function extras41(c){
 const out=[],l=left39(c)
 for(const left of [false,true]){
  const g=left?l:c,x=B.items[g.weapon];if(!x)continue
  const ex=x.extra41||{},prefix=left?'Left · ':''
  function add(m,key=prefix+m[0],two=false,fallback=false){
   const a=[...m];a[0]=key
   Object.assign(a,{special41:true,left41:left,two41:two,fallback41:fallback,crit41:/Riposte|Backstab/.test(key)?x.critical41:0})
   out.push(a);return a
  }
  const id=art41(g)
  if([302,303,305,306,307].includes(id))add(['Parry',[],'standard',null,null,null,['',[]],[],[]],(left?prefix:'Right · ')+'Parry').parry41=id
  if(!x.extra41)continue
  const two=left||c.two,side=two?'2h':'1h',base=B.moves[x.mv]?.[side]||[]
  if(left)for(const m of base)add(m,'Left 2H · '+m[0],true)
  for(const [k,m]of Object.entries(ex)){
   if(k.startsWith('Offhand')){if(left&&!c.two&&!shield39(g.weapon)&&!partner39(c.weapon,g.weapon))add(m);continue}
   if(k==='Shieldpoke'){if(!left&&!two&&shield39(l.weapon))add(m);continue}
   if(/Riposte|Backstab/.test(k)){add(m);continue}
   if(k.startsWith('Mounted')){if(!left)add(m);continue}
   if(k.startsWith(side))add(m,(left?'Left 2H · ':'')+k,two)
  }
  const roll=base.find(m=>m[0]==='Rolling R1')
  if(roll&&!ex[side+' Crouch R1'])add(roll,(left?'Left 2H · ':'')+side+' Crouch R1',two,true)
 }
 return out
}
function bonus41(c,e,m,z){
 const ids=[],cats=B.tags41[z?.[0]]||[]
 let pre=(m.crit41||100)/100,post=1
 for(const id of new Set([...c.tal,...c.mix,...c.armor])){
  const f=B.fx41[id];if(!f||id==='A8230'||f[0]===112||id==='G11014'&&c.time>=180)continue
  if(!(id==='A2090'?m.crit41:id==='A2060'?e.state41==='counter'&&!m.crit41&&z?.[3]==='pierce':cats.includes(f[0])))continue
  if(f[2])post*=f[1];else pre*=f[1]
  ids.push(item31(id)+' ×'+f[1])
 }
 return {pre,post,ids}
}
function strike41(c,e,m,r,j,ammo=0){
 const z=m[6]?.[1]?.[j],f=bonus41(c,e,m,z)
 const u=r.coating41
 if(u?.once&&(m.crit41||j===(m.hands39?m.hands39.indexOf(m.hands39[j]):0)))f.post*=u.once*(m.crit41?u.crit:1)
 f.post*=u?.post||1
 const vec=r.dmg.map((v,i)=>(v+(ammo?book[ammo].base[i]*r.atk[i]:0))*(z?.[1][i]??m[1][j])*.01*r.extra[i]*f.pre*(c.factors36?.[j]??1))
 return damage(m.crit41?{...e,factor41:e.auraPost41||1}:e,vec,phys(z?.[3]??m[2])).map(x=>x*f.post)
}
function info41(m,e){
 const t=tx30
 if(m.parry41)return '<p data-native>'+t('弹反只记录动作，不计直接伤害和削韧。须自行确认敌人可弹反、次数足够，再加入处决。反射弹另选战技。','Parry only. Confirm eligibility and count before adding a riposte. Select reflected projectiles separately.')+'</p>'
 const notes=m[6]?.[1]?.map((z,j)=>{const f=bonus41(b,e,m,z);return f.ids.length?'#'+(j+1)+' '+f.ids.join(' · '):''}).filter(Boolean)||[]
 if(m.crit41)notes.unshift(t('假设处决条件成立，致命一击 ','Assumes an available critical, rating ')+m.crit41+'%')
 if(m.fallback41)notes.push(t('缺独立蹲击记录，按翻滚攻击试算，触发类别待核。','Rolling attack used as a proxy. Triggers uncertain.'))
 if(m.left41)notes.unshift(item31(left39(b).weapon))
 return '<p data-native>'+notes.map(esc).join('<br>')+'</p>'
}
function target41(e,s){return {...e,state41:s.state41,factor41:s.state41==='stagger'?Math.min(10,Math.max(.01,+s.factor41||1)):1}}
function stateUI41(){
 const t=tx30
 return sel(t('本步敌人状态','Target this step'),['normal','stagger','counter'].map((k,i)=>opt(k,[t('常态','Normal'),t('可处决硬直 · 普通攻击','Staggered · regular hit'),t('突刺反击窗口','Pierce counter window')][i],F.state41||'normal')).join(''),'F.state41=this.value;fight()')+(F.state41==='stagger'?'<label data-native>'+t('直伤倍率假设（默认原伤，处决另算）','Assumed damage factor (excludes criticals)')+'<input type="number" step=".01" min=".01" max="10" value="'+target41({},F).factor41+'" onchange="F.factor41=+this.value;fight()"></label>':F.state41==='counter'?'<small data-native>'+t('仅测试矛护符的突刺增伤，敌方反击防御变化待核。','Spear Talisman only. Counter defenses unverified.')+'</small>':'')
}
function leftSkill41(){return ['skill','events'].includes(F.mode)&&F.leftSkill41&&!!left39(b).weapon}
function withSkill41(fn){
 if(!leftSkill41())return fn()
 const old=b
 try{b={...leftBuild39(old),left39:copy39(old)};return fn()}finally{b=old}
}
function skillOptions41(){
 return [b,left39(b)].map((g,i)=>g.weapon&&(B.skills[art41(g)]||B.items[g.weapon]?.gem)?opt('@'+i,tx30(i?'左手战技':'右手战技',i?'Left skill':'Right skill')+' · '+artName41(g),''):'').join('')
}
function pick41(k){
 if(k.startsWith('@')){F.leftSkill41=k==='@1';F.mode='skill';F.move=''}
 F.buff41=false;simulationKey='';fight()
}
function buffUI41(){
 const id=art41(b),u=B.buffs41[id],t=tx30
 if(F.mode!=='skill'||!u||skill31?.low)return ''
 const tip=({201:t('圣','Holy')+' +90',214:t('火','Fire')+' +90',217:t('雷','Lightning')+' +85',227:t('冻伤基础','Base frost')+' +60',228:t('毒基础','Base poison')+' +60',606:t('物理 +30、出血基础 +30，自伤另计','Physical +30, base bleed +30, self-damage excluded'),607:t('物理 ×1.15、削韧 ×1.10','Physical ×1.15, stance ×1.10')})[id]||[u.value?['PHY','MAG','FIRE','LIT','HOLY'][u.channel]+' +'+u.value:'',u.frost?'Frost +'+u.frost:'',u.sleep?'Sleep +'+u.sleep:'',u.magic?t('魔力、圣承伤 ×1.1','Magic and holy taken ×1.1'):'',u.stats?t('全能力 +5','All stats +5'):'',u.once?t('下一击 ×','Next hit ×')+u.once+t('，致命 ×',', critical ×')+round(u.once*u.crit):'',u.post?t('伤害 ×','Damage ×')+u.post:'',u.holy?'HOLY +'+u.holy:'',u.phys!==1?t('物理 ×','Physical ×')+u.phys+t('，咆哮重击变招未计',' (alternate heavies excluded)'):''].filter(Boolean).join(' · ')
 return '<label data-native>'+t(id===214?'已完成炎击重攻击派生':'本步施加战技增益',id===214?'Completed heavy follow-up':'Apply skill buff')+'<input type="checkbox" '+(F.buff41?'checked':'')+' onchange="F.buff41=this.checked;fight()"></label><small data-native>'+tip+' · '+u.duration+'s · #'+u.id+'<br>'+(u.group==='shield'?t('须持续持盾','Requires active shield'):['mist','debuff'].includes(u.group)?t('假定目标处于范围内','Assumed in range'):u.group?t('作用于后续动作，同类光环覆盖。仅算攻击效果。','Applies after this step. Replaces matching aura. Offense only.'):t('从本步后作用于同手武器，覆盖原附魔。只加附魔可将命中数留空。异常补正与同招命中时点待核。','Affects subsequent hits on this hand, replacing coatings. Leave hit counts at zero for buff only. Status scaling and timing uncertain.'))+'</small>'
}
function apply41(data,u,mul){
 if(!u)return data
 const d=[...data];d[0]*=u.phys;d[u.channel]+=u.status||u.value;d[7]+=u.bleed;d[8]+=u.frost||0;d[9]+=u.sleep||0
 mul.saAttackPowerRate=(mul.saAttackPowerRate||1)*u.stance
 return d
}

function ashUI41(){
 const t=tx30,left=!!leftSkill41(),g=left?left39(b):b,opts=ashes(book[g.weapon])
 if(!opts.length)return ''
 return sel(t('更换当前战灰','Change Ash of War'),opt('',t('原配战技','Default skill'),g.ash)+opts.map(o=>opt(o.id,name39(o.id),g.ash)).join(''),"changeAsh41('"+(left?'L':'R')+"',this.value)")
}
function changeAsh41(side,value){
 const g=copy39(side==='L'?left39(b):b)
 g.ash=value;g.coat=''
 const variants=aff39(g)
 if(!variants.length)return
 if(!variants.some(w=>w.affinityId===g.aff))g.aff=variants[0].affinityId
 g.up=Math.min(g.up,max39(g));assign39(side,g);F.buff41=false;simulationKey='';syncGear();store();fight()
}

