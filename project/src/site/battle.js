'use strict'
let B,F,targets
const physical=['普通','打击','斩击','突刺'],channels=[...physical,'魔力','火','雷','圣']
const combo={A2080:'3 / 5 / 10%',A2081:'6 / 8 / 13%',A1250:'4 / 6 / 11%',G11013:'9 / 13 / 20%'}
const specials={
 A8160:'周围触发睡眠或永眠时，PvE 攻击提高 20%，PvP 提高 12%，持续 30 秒。仅累积量表不触发，沉睡中不会因为时间经过而自动刷新。',
 W2510000:'永眠基础累积 42。共用睡眠抗性，部分敌人会一直沉睡，部分只短暂失衡或免疫。不能把永眠当作对每个 Boss 生效的永久控制。',
 W21500000:'基础永眠累积 42。触发后能激活托莉娜的微笑。',G2001450:'永眠累积 +28，持续 60 秒（本机效果 102311）。',G2001550:'永眠累积 +37，持续 25 秒。',
 P680000:'附近发生出血时 PvE 攻击提高 10%，持续 20 秒。',
 G2011050:'攻击提高 20%，持续 180 秒。每秒扣除最大生命的 0.2% 加 20 点。',G2011070:'瞬防后的防御反击每层提高 20%，上限 80%。层数需手动设置。',
 G11008:'减伤只对保护期间的首次受击生效。',G11002:'立即恢复最大生命的 50%。',G11003:'立即恢复最大生命的 50%。',G11004:'立即恢复最大专注的 50%。',G11005:'立即恢复最大专注的 50%。',
 G6320:'火攻击附加信仰补正的 40%，命中后 2 秒累积 40 出血。持续 60 秒。',G6250:'附加信仰补正的 65% 火攻击，持续 7 秒。黑焰后续灼烧另计。',
 G4710:'每颗岩石的物理倍率为 102%，削韧 9.5。三颗全中为 28.5，官网约写 29。',
 G4620:'普通与蓄满的魔力倍率分别为 230% 与 276%。',W33250000:'重力魔法伤害提高 30%。',W33280000:'黑夜彗星与黑夜魔砾等隐形魔法提高 30%。',
 A2160:'附近出血后 20 秒，PvE 攻击提高 20%。',A2170:'附近中毒或腐败后 20 秒，PvE 攻击提高 20%。',
 A2040:'生命低于 20% 时提高攻击。',A4080:'生命低于 20% 时提高减伤。'
}
const eternal=id=>['W2510000','W21500000','G2001450','G2001550','G2000740'].includes(id)
const amount=(v,id)=>v.map((x,j)=>x?(j===9&&eternal(id)?'永眠':elements[j])+' '+round(x):'').filter(Boolean).join('　')
const bodyIds=['G6050','G820','G1210','G6060','G6260','G6330','G6340','G6450','G6460','G6470','G6480','G6490','G7903']
function prepare(){
 for(const u of Object.values(B.buffCatalog))if(u.skill){
  B.buffs41[u.skill]={...B.buffs41[u.skill],id:u.id,group:u.group,post:u.post[0],duration:u.duration,holy:u.holy||0,phys:1}
 }
 for(const id of bodyIds.slice(3)){
  const e=Object.values(B.items[id].effects||{}).find(e=>Object.keys(e).some(k=>k.endsWith('承伤')))
  if(!e)continue
  book[id].effect={effectEndurance:e['时长（秒）']}
  Array.from('物魔火雷圣').forEach((x,j)=>{if(e[x+'承伤'])book[id].effect['def'+j]=1+parseFloat(e[x+'承伤'])/100})
 }
 const initial35={target:defaultTarget38(),cycle:1,bless:0,spell:'G4000',cast:'W33000000',up:0,mode:'weapon',part:0,count:1,move:'',gap:1,stat:10};F=load('combat2',null)??{...initial35,targetKey36:B.enemies[initial35.target].key36}
 targets=B.enemies.map((e,i)=>({...e,i,place:tx30(e.place30,e.place),search:fmt(e.n+e.z+e.place+e.place30+e.id+' '+(e.chara||''))}))
 if(!resolve35(F)){
  try{localStorage.setItem('desk.invalid35',JSON.stringify(F))}catch{}
  F=initial35;toast(tx30('旧目标或战斗设置无效，已恢复默认','Invalid combat state. Defaults restored.'))
 }
 for(const o of all){
  const x=B.items[o.id]||{}
  if(['G11006','G11013','G11016','G11017'].includes(o.id))o.effect={effectEndurance:o.id==='G11016'?2.7:o.id==='G11017'?2.9:180}
  if(o.id==='A8160')o.effect={effectEndurance:30,atk0:1.2,atk1:1.2,atk2:1.2,atk3:1.2,atk4:1.2}
  if(x.status&&o.w)o.search+=fmt(amount([0,0,0,0,0,...x.status],o.id))
 }
}
function infoValues(v){
 return Object.entries(v||{}).filter(([k])=>!k.includes('反向值')&&!k.includes('间隔')).map(([k,n])=>esc(k)+' '+esc(n)).join('　')
}
function details(o){
 const id=o.id,x=B.items[id]||{},v=x.status?[0,0,0,0,0,...x.status]:x.values||[]
 let h=[o.alias29,o.detail29].filter(Boolean).map(t=>'<p class="gold">'+esc(t)+'</p>').join('')+Object.entries(x.check29||{}).map(([a,t])=>'<p>'+esc(friendly(a)+' · '+t)+'</p>').join('')
 if(x.types){
   const ok=ashes(book[b.weapon]).some(y=>y.id===id)
   h+='<p>质变范围　'+x.affs.map(i=>affinities[i]).filter(Boolean).join(' / ')+'</p>'+(ok?btn('为当前右手武器装入战灰','b.ash=selected;b.aff=affList(book[b.weapon])[0].affinityId;clearCoat101(b);go("build")'):'<small>当前主手不匹配该战灰。</small>')
  }
 if(x.localMax)h+='<p>满强化基础攻击　'+amount(x.localMax,id)+'</p>'
 if(x.procs)h+='<p class="gold">命中效果包（每段）　'+x.procs.map(v=>amount(v,id)).join(' / ')+'</p>'
 if(healing(o).length)h+='<p>恢复系数　'+healing(o).join('% / ')+'% × 信仰部分补正</p>'
 if(v.some(Boolean))h+='<p class="gold">基础数值　'+amount(v,id)+'</p>'
 h+=note28(x.audit28)+Object.values(x.moves28||{}).map(note28).join('')
 if(x.guard25)h+='<p class="gold">'+esc(x.guard25)+'</p>'
 if(id==='G11016'||id==='G11017')h+='<p>两份合用时延迟 2.9 秒，圣基础攻击 1750。单用为 800。弹道寿命均为 0.3 秒，不计入触发延迟。</p>'
 if(specials[id])h+='<p class="gold">'+specials[id]+'</p>'
 if(combo[id])h+='<p data-native>'+tx30('连击点 17 / 30 / 45 对应加成 +','Bonuses at 17 / 30 / 45 points +')+combo[id]+tx30('。60 点倍率与 45 点相同。',' · Same multiplier at 60 and 45 points.')+'</p>'
 if(o.w){
  h+='<p>'+btn('用这件武器模拟',"setWeapon(selected);F.mode='weapon';F.move='';go('fight')")+'</p>'
  h+='<h3>动作特征　·　'+esc(EN30?x.class||'Local move group':(classes30[x.class]||'本机动作组'))+'</h3><p>'+esc(x.special||'未确认专属动作')+'</p>'
  h+='<small>动作组 / 单手 / 双手　'+x.motion.join(' / ')+'</small>'
  if(x.animDiff?.length)h+='<p>与同类多数武器的动画编号不同　'+x.animDiff.map(v=>esc(friendly(v))).join('、')+'</p><small>按同动作有记录的武器比较，超过半数使用同一编号才设为参照。编号差异不代表该武器独占。</small>'
  if(x.diff?.length)h+='<p>与同类常见序列不同的段落　'+x.diff.map(v=>esc(friendly(v))).join('、')+'</p><small>比较段数、倍率和物理属性。差异不一定代表独有动画。</small>'
  if(B.skills[x.skillId])h+=btn('查看当前战技与派生',"setWeapon(selected);F.mode='skill';go('fight')")
  if(x.mv!=null)h+=summaryPoise31(id,x)+'<details><summary>展开单手、双手逐段攻击倍率</summary>'+table(['握持','动作','各段倍率 %','属性','基础削韧','动画','依据'],['1h','2h'].flatMap(side=>(B.moves[x.mv][side]||[]).map(a=>[side==='1h'?'单手':'双手',friendly(a[0]),a[1].join(' + '),a[6][1].map(z=>physical[phys(z[3])]).join(' / '),a[6][1].map(z=>z[2]).join(' + '),a[6][0]||'待核',a[6][2]])))+'</details>'
 }
 if(o.spell){
  h+='<p>'+btn(x.segments.length?'模拟施法伤害':'查看施法与效果',"chooseSpell(selected);go('fight')")+'</p>'
  if(x.segments.length)h+=segments(x)
  if(x.enchant)h+='<p>附魔持续 '+x.duration+' 秒　'+x.enchant.map((v,j)=>v?elements[j]+' '+v+(j<5?'% 单属性施法补正':''):'').join(' ')+'</p>'
  if(x.fpText)h+='<p>官网耗蓝（括号含追加消耗） '+esc(x.fpText)+'</p>'
 }
 if(x.effects||x.raw){
  const text=[...new Set([['G11006','G11016','G11017'].includes(id)?null:x.raw,...Object.values(x.effects||{})].map(infoValues).filter(Boolean))]
  if(text.length)h+='<details><summary>本机效果参数（可能含施法、命中及后续阶段）</summary>'+text.map(v=>'<p>'+v+'</p>').join('')+'</details>'
 }
 if(x.wiki){
  const [src,label,a,status]=x.wiki
  h+='<small class="audit"><a href="https://eldenring.wiki.fextralife.com/'+src+'" target="_blank" rel="noopener">Fextralife ↗</a>　'+label+'　'+esc(a.join(' / '))+'　'+status+'</small>'
  if(x.individual){
   const [url,label,val]=x.individual
   h+='<p><a target="_blank" rel="noopener" href="'+esc(url)+'">Fextralife 单页 ↗</a>　'+esc(label)+'　'+esc(val)+'</p>'
  }
  if(x.review){
   const [diff,note,versions]=x.review
   h+='<p>网站 → 本机 1.17.3　'+esc(diff)+'</p><small>'+esc(note)+'　'+versions.map(v=>'<a href="'+B.patches[v]+'" target="_blank" rel="noopener">公告 '+v+' ↗</a>').join('　')+'</small>'
  }
 }
 return h
}
function segments(x){return x.segments.map(z=>B.localDiff[z[0]]?'<small>#'+z[0]+' 削韧显示精度差　社区表 '+B.localDiff[z[0]][0][1]+'，本机 '+z[2]+'</small>':'').join('')+table(['攻击编号','物','魔','火','雷','圣','削韧'],x.segments.map(a=>[a[0],...a[1],a[2]]))+'<small>各属性为单段倍率 %。不同编号可能对应蓄力、爆炸或持续段，不能直接相加。</small>'}
function syncGear(){
 b.spares??=Array(5).fill('');sync39()
 b.stack??=0;b.ash??='';b.coat??='';normalizeCoats102(b)
 if(b.ash&&!ashes(book[b.weapon]).some(o=>o.id===b.ash))b.ash=''
}
function ashes(o){
 const x=B.items[o.id]
 return x.gem?all.filter(y=>y.t==='战灰'&&B.items[y.id].types.includes(x.typ)&&variants(o).some(w=>B.items[y.id].affs.includes(w.affinityId===-1&&[50,51,53,89].includes(B.items[o.id].typ)?0:w.affinityId))):[]
}
function affList(o){return variants(o).filter(w=>!b.ash||B.items[b.ash].affs.includes(w.affinityId===-1&&[50,51,53,89].includes(B.items[o.id].typ)?0:w.affinityId))}
function coatScale101(c,stats,warnings=[]){
 const o=book[c.coat],cast=book[c.coatCast101],channel=B.items[c.coat]?.enchant?.slice(0,5).findIndex(v=>v>0)
 if(!o?.spell||!cast?.w||!(channel>=0))return c.correction||100
 const w=variants(cast)[0],magic=o.t==='魔法'
 if(!w?.[magic?'sorceryTool':'incantationTool'])return c.correction||100
 const stat=magic?2:3,tool=weaponStats(w,c.coatLevel101||0,stats,false)
 if(tool.lack.length||o.spell.slice(0,3).some((v,i)=>v>stats[i+5]))warnings.push(tx30('附魔需求不足，按施放成功预览','Coating requirements unmet, assuming success'))
 return Math.floor(100*(1+tool.coeff[stat]*interpolate(stats[stat+3],DB.reg.calcCorrectGraphs[w.calcCorrectGraphIds?.[channel]??0])))
}
function coatValues(c,warnings,stats=c.stats){
 const x=B.items[c.coat],id=c.coat
 if(!x||!B.items[c.weapon].enh.includes(Math.max(0,c.aff)))return
 const time=(x.duration||x.raw?.['时长（秒）']||0)*(x.enchant&&c.tal.includes('A3060')?1.3:1)
 if(c.time>=time){warnings.push('附魔已结束');return}
 const scale=x.enchant?coatScale101(c,stats,warnings):100
 const vals=x.enchant?x.enchant.map((v,i)=>i<5?v*scale/100:v):x.values
 warnings.push('附魔 '+amount(vals,id)+' · 剩余 '+round(time-c.time)+' 秒')
 return vals
}
function buffExtra(){
 return tear25(b.mix,b.time)+triggerChecks()+'<label>低血量条件<input type="checkbox" '+(b.low?'checked':'')+' onchange="b.low=this.checked;if(b.low)b.full=false;update()"></label><label>附近睡眠 / 永眠已触发<input type="checkbox" '+(b.sleep?'checked':'')+' onchange="b.sleep=this.checked;update()"></label>'
}
const phys=t=>({standard:0,strike:1,slash:2,pierce:3})[t]??0
function saveFight(){try{F.targetKey36=targets[F.target].key36;F.targetKey35=targets[F.target].key35;localStorage.setItem('desk.combat2',JSON.stringify(F));store()}catch{toast(tx30('战斗设置未保存','Combat not saved'))}}
function target(){
 const e=targets[F.target],ng=F.cycle===1?null:e.ng,c=B.ng[F.cycle-2]
 const scaled={...e,...(e.phase29?stage29(e,ng?ng[0]*c[0]:1):{hp:ng?Math.floor(e.hp*ng[0]*c[0]):e.hp}),d:e.d.map(v=>ng?Math.round(v*ng[1]*c[1]):v),bless:e.place.includes('[DLC]')?B.bless[F.bless]:1};return phase32(scaled,scaled.hp)
}
function pickTarget(i){F.target=i;saveFight();go(page)}
function enemy(){
 app.innerHTML='<div class="library"><section class="catalog"><div class="search"><h2>敌人图鉴</h2><input id="q" type="search" placeholder="'+tx30('敌人、地区或编号','Enemy, area or ID')+'"  value="'+esc(F.q||'')+'"><label><input id="boss" type="checkbox" '+(F.boss?'checked':'')+'> 只看标为 Boss 的记录</label><small id="count"></small></div><div id="results"></div></section><section id="detail"></section></div>'
 function listEnemies(){
  F.q=$('#q').value;F.boss=$('#boss').checked
  const a=targets.filter(e=>(!safe32||F.q||!e.n.includes('[Boss]'))&&e.search.includes(fmt(F.q))&&(!F.boss||/\[boss\]/i.test(e.n)))
  if(F.q)a.sort((l,r)=>Number(r.z?.endsWith(F.q))-Number(l.z?.endsWith(F.q))||Number(r.n.includes('[Boss]'))-Number(l.n.includes('[Boss]')))
  $('#count').textContent=a.length+' 条地区及阶段记录'
  $('#results').innerHTML=a.map(e=>'<button id="enemy101-'+e.i+'" onclick="selectEnemy('+e.i+')">'+esc(tx30(e.z||e.n,e.n))+'<small>'+esc(e.place)+' · HP '+esc(e.hp)+' · #'+e.id+'</small></button>').join('')
  if(a.length)selectEnemy(document.activeElement===$('#q')?a[0].i:a.some(e=>e.i===F.target)?F.target:a[0].i)
  else $('#detail').textContent='未找到匹配记录'
  locate101($('#results .on'))
 }
 $('#q').oninput=listEnemies;$('#boss').onchange=listEnemies;listEnemies()
}
function selectEnemy(i){
 F.target=i;saveFight()
 const e=target()
 $('#results .on')?.classList.remove('on');$('#enemy101-'+i)?.classList.add('on')
 $('#detail').innerHTML=enemyPanel(e);$('#detail').scrollTop=0
}
function enemyPanel(e,compact=false,info=false){
 const stats51= sel('周目',Array.from({length:8},(_,i)=>opt(i+1,'第 '+(i+1)+' 周目',F.cycle)).join(''),'F.cycle=+this.value;go(page)',true)+ (e.place.includes('[DLC]')?sel('幽影树庇佑',B.bless.map((v,i)=>opt(i,i+' 级 ×'+v,F.bless)).join(''),'F.bless=+this.value;go(page)',true):'')+ (F.cycle>1&&!e.ng?'<p class="warn">未匹配周目系数，显示一周目基准。</p>':'')+ '<div class="metrics">'+metric(e.phase29?'试算生命':'生命',e.hp)+metric('失衡阈值',e.saLabel??e.poise??'未知')+metric('恢复延迟（秒）',e.delay||'—')+'</div>'
 if(compact)return (e.part32?'<small>'+tx30('当前阶段 ','Current phase ')+e.part32+'</small>':'')+stats51
 return (info?'':'<div class="between"><h2 data-native>'+esc(tx30(e.z||e.n,e.n))+'</h2>'+btn(tx30('用此敌人模拟','Simulate against this enemy'),"go('fight')",'primary')+'</div><small data-native>'+esc(tx30(e.n,e.z))+' · '+esc(e.place)+' · #'+e.id+'</small>')+
 (info?'':stats51)+



 enemyTables101(e)
}
function mitigate(a,d){
 if(a<=0)return 0
 const r=a/d
 if(r<.125)return .1*a
 if(r<1)return a*(.1+.3*((r-.125)/.875)**2)
 if(r<2.5)return a*(.7-.3*((r-2.5)/1.5)**2)
 return a*(.9-.2*(Math.max(0,8-r)/5.5)**2)
}
function damage(e,vec,kind,r){
 return vec.map((v,i)=>{
  const k=i?i+3:kind
  return mitigate(v*e.bless,e.d[k])*(1-e.cut[k]/100)*(e.factor41||1)*([1,4].includes(i)?e.magic41||1:1)*(r?.post101?.[i]??1)
 })
}
function friendly(n){if(/Left|Right|Crouch|Mounted|Shieldpoke|Riposte|Backstab|Feint/.test(n))return label41(n);if(n.includes('L1'))return EN30?'Dual · '+n:n===jump39?'双持跳劈 · 跳跃 L1':'双持 · '+n.replace('Running','跑动').replace('Rolling','翻滚').replace('Backstep','后撤');if(n==='Shot')return '射击 · 单发';return n.replace('1h ','单手 ').replace('2h ','双手 ').replace('Landing','落地判定').replace('Charged','蓄满').replace('Running','跑动').replace('Rolling','翻滚').replace('Backstep','后撤').replace('Jumping','跳跃').replace('Guard Counter','防御反击').replace('R1','轻击').replace('R2','重击')}
const labels=['R1 1','R2 1','Charged R2 1','Jumping R1','Jumping R2','Guard Counter']
function actionIndex(n){if(n===jump39)return 3;return n.startsWith('Charged')?2:n==='Jumping R1'?3:n.startsWith('Jumping R2')?4:n==='Guard Counter'?5:n.includes('R2')?1:0}
function available(c){return moves42(c)}
function calcWeapon(c,e,move){
 if(move.hands39)return pairCalc39(c,e,move)
 if(move.left41)c=leftBuild39(c)
 if(move.special41)c={...c,two:move.two41}
 const r=compute({...c,action:actionIndex(move[0].replace('Left 2H · ','')),segment41:true})
 if(move.parry41)return {hits:[[0,0,0,0,0]],st:0,r,parry41:true}
 const segments=move[6]?.[1]
 const hits=move[1].map((_,j)=>strike41(c,e,move,r,j,move.ammo))
 const st=segments?round(segments.reduce((s,z)=>s+z[2],0)*(r.mul.saAttackPowerRate||1)):labels.includes(move[0])&&Number(r.stance)>0?Number(r.stance):null
 return {hits,st:stance43(st,e),r}
}
function tools(o){
 const key=o.t==='魔法'?'sorceryTool':'incantationTool'
 const names=new Set(DB.reg.weapons.filter(w=>w[key]).map(w=>w.key))
 return all.filter(y=>names.has(y.w))
}
function chooseSpell(id){
 F.mode='spell';F.spell=id;F.part=0;F.count=id==='G4710'?3:1;F.charged=false
 const arr=tools(book[id])
 if(!arr.some(o=>o.id===F.cast)){
  const left=left39(b),gear=(leftGrip42(b)?[left,b]:[b,left]).find(g=>arr.some(o=>o.id===g.weapon))
  F.cast=gear?.weapon||(book[id].t==='魔法'?'W33000000':'W34000000');F.up=gear?.up||0
 }
}
function spellGrip101(c,cast){
 if(['R','L','both'].includes(cast.castHand101))return cast.castHand101
 if(leftGrip42(c)||c.two)return 'both'
 return c.weapon!==cast.cast&&left39(c).weapon===cast.cast?'L':'R'
}
function spellHands101(c,cast){
 const grip=spellGrip101(c,cast)
 return [cast.cast,grip==='both'?'':grip==='L'?c.weapon:left39(c).weapon]
}
function spellRate101(c,cast,hit){
 const tags=new Set([...(B.spellCategories[cast.spell]||[]),...(B.spellHitCategories[hit]||[])])
 const ids=[...spellHands101(c,cast),...c.armor]
 const applied=[]
 let rate=1
 for(const id of ids){
  const rules=B.catalystPassives[id]||B.armorSpellPassives[id]||[]
  for(const rule of rules)if(rule.tags.some(t=>tags.has(t))){
   rate*=rule.rate
   applied.push([id,rule.rate])
  }
 }
 return {rate,applied}
}
function spellCost101(g,cast){
 const index=book[cast.spell]?.t==='祷告'?1:0
 const gear=cast.kind==='spell'&&cast.weapon?cast:g
 return [...spellHands101(gear,cast),...g.tal,...g.armor].reduce((mult,id)=>mult*(B.spellFPCosts[id]?.[index]||1),1)
}
function spellPanel101(calc){
 const t=tx30,hands=spellHands101(b,F),grip=spellGrip101(b,F)
 const cost=book[F.spell].spell[3],model=fpModel45(cost,'spell',+b.time||0,b,null,F)
 const side=grip==='both'?t('双手共握','Two-handed'):grip==='L'?t('左手施法','Cast left'):t('右手施法','Cast right')
 const bonus=(calc.passive?.applied||[]).map(([id,rate])=>esc(item31(id))+' ×'+rate)
 const dex=castDex101(b,calc.r.stats,hands)
 return '<div data-native class="cast101"><small>'+side+(hands[1]?t(' · 另一手 ',' · Other hand ')+esc(item31(hands[1])):'')+'</small>'+
  '<div class="metrics">'+metric(t('预计消耗 FP','Est. FP'),cost===model.rounded?cost:cost+' → '+model.rounded)+metric(t('施法灵巧','Cast DEX'),dex)+
  (bonus.length?metric(t('装备法术增伤','Gear spell boost'),'×'+Number(calc.passive.rate.toFixed(5))):'')+'</div>'+
  (bonus.length?'<small>'+bonus.join(' · ')+'</small>':'')+
  (model.raw!==model.rounded?'<small>'+t('FP 按合并倍率向上取整试算','FP rounded up after combined modifiers (estimate)')+'</small>':'')+'</div>'
}
function castSpell(c,e,part=F.part,count=F.count,cast=F){
 const o=book[cast.spell],x=B.items[o.id],s=x.segments[part]
 const r=compute({...c,casting49:true}),tool=variants(book[cast.cast])[0],res=weaponStats(tool,cast.up,r.stats,spellGrip101(c,cast)==='both')
 const lack=o.spell.slice(0,3).some((v,i)=>v>r.stats[i+5])||res.lack.length
 if(!s)return {r,res,hits:[],lack}
 let factor=c.full&&c.tal.includes('A2050')?1.1:1
 for(const id of c.tal){
  if((o.t==='魔法'?['A3000','A3001']:['A3040','A3050']).includes(id))factor*=book[id].effect.atk0
  if(id==='A3090'&&cast.charged&&B.tags41[s[0]]?.includes(110))factor*=1.15
 }
 const passive=spellRate101(c,cast,s[0])
 factor*=passive.rate
 const fx=bonus41({...c,armor:c.armor.filter(id=>!B.armorSpellPassives[id]),tal:c.tal.filter(id=>!['A8230','A2060'].includes(id))},e,{spell42:true,spell:cast.spell},[s[0]])
 const vec=s[1].map((v,i)=>v*.01*(res.spell[i]||0)*r.atk[i]*factor*fx.pre)
 const hit=damage(e,vec,[3,1,2,0][s[3]]??0,r).map(v=>v*fx.post)
 return {hits:Array(count).fill(hit),st:stance43(s[2]*count*(r.mul.saAttackPowerRate||1),e),r,res,lack,factor,passive}
}
const sumHits=hits=>hits.reduce((sum,h)=>sum+Math.floor(h.reduce((s,x)=>s+x,0)),0)
function hitReport(e,calc){
 const {hits,st,r}=calc,total=sumHits(hits),n=total?Math.ceil(e.hp/total):0,k=e.poise&&st?Math.ceil(e.poise/st):0
 return '<small data-native>'+tx30('单次直伤估算','Parameter estimate, not playtested.')+(F.mode==='spell'||uncertain32(b,available(b).find(m=>m[0]===F.move))?tx30(' 含估算或待核段。',' Includes provisional segments.'):'')+'</small>'+(calc.lack?'<p class="warn">施法属性不足。以下只展示公式预览，当前配装不能正常施放。</p>':F.mode==='weapon'&&r.lack.length?'<p class="warn">武器需求不足，按惩罚补正模拟。</p>':'')+
 '<div class="metrics">'+metric('预计直伤',total)+metric(e.phase29?'耗尽试算生命所需次数':'预计击杀次数',F.cycle>1&&!e.ng?'待核':n||'—')+metric('削韧',st||'—')+metric('每次失衡所需动作',k||'—')+metric('直伤 / 秒',round(total/F.gap))+metric('削韧 / 秒',st?round(st/F.gap):'—')+'</div>'+
 table(['命中',...elements.slice(0,5)],hits.slice(0,10).map((h,j)=>[j+1,...h.map(round)]))+
 (hits.length>10?'<small>只展开前 10 段，合计按全部命中。</small>':'')+
 (k>1&&e.delay&&F.gap>=e.delay?'<p class="warn">动作间隔达到恢复延迟。实际可能无法连续打出失衡。</p>':'')+
 '<small>'+tx30('击杀次数仅按重复直伤估算，忽略恢复、阶段切换与增益到期。','Kill count uses repeated direct hits without recovery, phase changes or buff expiry.')+'</small>'
}
function fight(){
 skill31=null;let estimate51=''
 if(F.mode==='events')F.mode='skill'
 const goods=F.mode==='goods'
 if(goods&&!Object.hasOwn(B.goods44,F.goods44))F.goods44='G300'
 syncGear();b.aim42=!!F.aim42;saveFight()
 const e=target41(target(),F),magic=F.mode==='spell',o=book[F.spell],x=B.items[o.id]
 let input='',details='',calc
 const skills=F.mode==='skill'||F.mode==='events'
 if(goods){input=goodsUI44(e)}else if(skills){
  if(b.two)F.leftSkill41=false
  else if(leftGrip42(b))F.leftSkill41=true
  else if(!B.skills[art41(F.leftSkill41?left39(b):b)]&&B.skills[art41(F.leftSkill41?b:left39(b))])F.leftSkill41=!F.leftSkill41
  input=fightHands39()+sel(tx30('出手战技','Skill hand'),skillOptions41().replace('value="@'+(leftSkill41()?1:0)+'"','selected value="@'+(leftSkill41()?1:0)+'"'),'pick41(this.value)')
  details=withSkill41(()=>skillView(e))
  input+=ashUI41()+withSkill41(buffUI41)+btn(tx30('返回武器动作','Weapon moves'),"F.mode='weapon';F.buff41=false;fight()")
 }else if(magic){
  const arr=tools(o)
  if(!arr.some(y=>y.id===F.cast))chooseSpell(o.id)
  const w=variants(book[F.cast])[0],max=DB.reg.reinforceTypes[w.reinforceTypeId].length-1
  F.up=Math.min(max,F.up)
  input=sel('法术',choices(all.filter(o=>o.spell),F.spell,false),'chooseSpell(this.value);fight()')+
   sel('施法工具',choices(arr,F.cast,false),'F.cast=this.value;F.up=(b.weapon===F.cast?b.up:left39(b).weapon===F.cast?left39(b).up:F.up);fight()')+
   sel(tx30('施法手','Casting hand'),[['auto','自动识别','Auto'],['R','右手','Right'],['L','左手','Left'],['both','双手共握','Two-handed']].map(([key,zh,en])=>opt(key,tx30(zh,en),F.castHand101||'auto')).join(''),'F.castHand101=this.value;fight()')+
   sel('强化',Array.from({length:max+1},(_,i)=>opt(i,'+'+i,F.up)).join(''),'F.up=+this.value;fight()',true)
  if(x.segments.length)input+=sel('独立攻击段',x.segments.map((s,i)=>opt(i,'#'+s[0]+' · '+amount(s[1],o.id)+'%',F.part)).join(''),'F.part=+this.value;F.count=1;fight()')+
   '<label>该段命中数<input type="number" min="1" max="99" value="'+F.count+'" onchange="F.count=Math.max(1,Math.min(99,Math.trunc(+this.value)));fight()"></label><label>可蓄力且已蓄满（葛孚雷肖像）<input type="checkbox" '+(F.charged?'checked':'')+' onchange="F.charged=this.checked;fight()"></label>'
  calc=castSpell(b,e)
  input+=spellPanel101(calc)
  details=(healing(o).length?'<h3>信仰补正 '+round(faithScale(calc))+'</h3><p>恢复段预估　'+healing(o).map(v=>Math.floor(v*faithScale(calc)/100)+' HP').join(' / ')+'</p>':'')+'<p>'+esc(o.info)+'</p>'+table(['智','信','感',tx30('基础 FP','Base FP'),'普通精力','记忆格'],[o.spell])+'<p>施法补正（物 / 魔 / 火 / 雷 / 圣）　'+calc.res.spell.join(' / ')+'</p>'+
   (x.segments.length?segments(x):'<p>未解析到直接伤害段。请按效果说明使用，不以零伤害代替。</p>')+
   '<p>'+esc(specials[o.id]||'')+'</p>'+Object.values(x.effects||{}).map(e=>'<p>'+infoValues(e)+'</p>').join('')+
   '<small data-native>'+tx30('施法工具与握持可单独试算，不改变负重。命中数只计所选段。','Tool and grip are previewed without changing load. Hit count applies to the selected segment.')+'</small>'
 }else{
  const list=available(b)
  const selectedMove42=list.find(m=>m[0]===F.move)||list[0],move=partial42(selectedMove42,mask42(selectedMove42))||selectedMove42
  F.move=move?.[0]||'';if(move?.ammo)F.ammo=move.ammo
  input=fightHands39()
  if([...b.tal,...b.mix].some(id=>series36[id]))input+=sel(tx30('连击档位','Stack tier'),[0,1,2,3].map(n=>opt(n,n,b.stack)).join(''),'b.stack=+this.value;fight()')
  if(F.move==='Guard Counter'&&b.mix.includes('G2011070'))input+=sel(tx30('瞬防层数','Deflect stacks'),[0,1,2,3,4].map(n=>opt(n,n,b.guard||0)).join(''),'b.guard=+this.value;fight()')
  if(move){
   input+=sel('动作',options42(list),'F.move=this.value;pick41(this.value)')+gap48(b.weapon)+(left39(b).weapon===b.weapon?'':gap48(left39(b).weapon))
   input+=hitChoice42(selectedMove42)
   if(move.ammo)input+=sel('弹药',choices(move.options.map(k=>book[k]),move.ammo,false),'F.ammo=this.value;fight()')
   calc=calcWeapon(b,e,move)
   if(move.parry41)details=""
   else if(move.hands39)details=pairDetails39(move,calc)
   else{
   details='<p>'+[...new Set(move[6][1].map(z=>physical[phys(z[3])]))].join(' / ')+'　·　倍率 '+move[1].join(' + ')+'%　·　精力 '+(move[5]||'—')+'</p><p>面板异常　'+(amount(calc.r.data.map((v,i)=>i<5?0:v),b.weapon)||'无')+'</p>'
   if([33,57,61].includes(B.items[b.weapon].typ))details+='<p class="warn">仅估算近战挥击，实际触发分支待核。卡利亚权杖使用通用法杖组。施法请另选魔法与祷告。</p>';if(move.ammo)details+='<p class="warn">单发估算 · 武器攻击加弹药基础攻击。削韧按弹药参数试算。射距衰减、额外爆炸、连发、状态触发和弹药补正待核。上方异常仅为武器面板。</p>'
   if(!move.ammo)details+='<small data-native>'+rates36(move)+'</small>'+(move.special41?'':poise31(b.weapon,b.two?'2h':'1h',move))
   const audit=move.left41?null:B.items[b.weapon].check29?.[(b.two?'2h ':'1h ')+move[0]]
   if(audit)details+=EN30?'<details data-native><summary>Move discrepancy · '+(/待核/.test(audit)?'pending':'see comparison')+'</summary>'+esc(audit)+'</details>':'<p>'+esc(audit)+'</p>'
   details+=note28(B.items[b.weapon]?.moves28?.[(b.two?'2h ':'1h ')+move[0]])
   if(move[6]){
    const [anim,parts,note]=move[6]
    details+='<h3>逐段核验 · 规则 1.17.3</h3><small>'+note+'　'+anim+'　按全部命中估算，帧号取自动画事件。</small>'
    details+=table(['段','帧','属性','倍率 %','直伤','削韧','攻击 ID'],parts.map(([id,mv,sa,t,j,start,end],i)=>[i+1,start==null?'—':start+'–'+end,physical[phys(t)],new Set(mv).size===1?mv[0]:mv.join('/'),sumHits([calc.hits[i]]),stance43(sa*(calc.r.mul.saAttackPowerRate||1)),id]))
    if(parts.some(z=>new Set(z[1]).size>1))details+='<small>倍率顺序为物理、魔力、火、雷、圣。</small>'
   }else details+='<p class="warn">未唯一对应本机攻击段。此处使用社区倍率及可用的旧削韧记录，结果仅供参考。</p>'
   details+=extraHits(move,e,calc)+statusReport(e,calc.r);if(move[3])estimate51=btn(tx30('按衔接帧填入间隔','Use recovery frames'),'F.gap='+round(move[3]/30)+';fight()')
   }
   details+=info41(move,e)
  }else details='<p>当前装备没有可核对的普通攻击倍率，请换用有动作资料的武器。</p>'
 }
 if(!goods&&!magic&&b.tal.includes('A8150'))input+='<label data-native>'+tx30('本步精密瞄准（狙击弓护符）','Precision aim this step')+'<input type="checkbox" '+(F.aim42?'checked':'')+' onchange="F.aim42=this.checked;fight()"></label>'
 if(F.mode==='events')details+=poise31(leftSkill41()?left39(b).weapon:b.weapon,'',null,F.anim)
 if(magic&&x.charge25!=null)details+='<p class="gold">本次精力 '+(F.charged&&x.charge25?x.charge25:o.spell[4])+'</p><small>'+esc(x.review[1])+'</small>'
 if(magic)details+=note28(x.audit28)+cyclePanel(e,calc.r)+spellGroup(e,x)
 const t51=tx30
 const audit51='<details class="audit51" data-native onfocusout="if(event.relatedTarget&&!this.contains(event.relatedTarget))this.open=false" onkeydown="if(event.key===\'Escape\'){this.open=false;this.firstElementChild.focus()}"><summary>'+t51('参数与核验','Data & checks')+'</summary><div>'+btn(t51('查 DLC 动画参数','DLC animation lookup'),'advanced44()')+btn(t51('查看核验结果','View data audit'),'audit32()')+btn(t51('查看争议记录','Review disputed entries'),'audit28()')+btn(t51('对比历版规则','Compare patches'),'auditBook25()')+'</div></details>'
 app.innerHTML='<div class="between title"><h2>战斗模拟　<small>'+t51('PvE 单目标试算','PvE single target')+'</small></h2><div class="tools51">'+btn(t51('连招时间轴','Sequence')+' ('+steps31().length+')','document.getElementById("chain31").scrollIntoView()','timeline101')+btn(t51('调整配装','Edit build'),"go('build')")+btn(t51('浏览敌人图鉴','Browse enemies'),"go('enemy')")+audit51+'</div></div>'+warnings42()+'<div class="pair combat51"><section class="controls"><h3>'+t51('选择动作','Choose action')+'</h3>'+sel('攻击类型',opt('weapon','武器攻击',F.mode)+opt('skill',tx30('战技及派生','Skills and follow-ups'),F.mode)+opt('spell','魔法与祷告',F.mode)+opt('goods',tx30('消耗道具攻击','Consumable attacks'),F.mode),'F.mode=this.value;F.buff41=false;fight()')+(skills?skillHint42():'')+input+stateUI41()+withSkill41(()=>setup31(calc))+
 (details&&F.mode==='weapon'&&!calc?.parry41&&calc?.hits?.length&&!/class="warn"|<input|<select/.test(details)?'<details><summary>'+t51('动作倍率、削韧与命中段','Motion values, stance and hits')+'</summary>'+details+'</details>':details)+
 (goods||skills&&(!draft31?.parts?.length||F.mode==='events')||calc?.parry41?'':'<details><summary>'+t51('推荐加点与装备','Build suggestions')+'</summary>'+ownedFilter101()+'<label>追加点数<input type="number" min="1" max="80" value="'+F.stat+'" onchange="F.stat=Math.min(80,Math.max(1,Math.floor(+this.value)));saveFight()"></label>'+btn('按当前目标推荐加点','optimize()')+' '+btn('推荐护符与灵药','gearSuggest()')+' '+candidateButtons43()+
 '<small>'+t51('按当前目标的直伤逐点推荐。','Based on direct damage to this target.')+'</small></details>')+'</section><section class="controls"><h3>'+t51('目标与伤害','Target & damage')+'</h3>'+pick32(e)+enemyPanel(e,true)+
 (!calc?.parry41&&calc?.hits?.length?hitReport(e,calc)+ '<div class="repeat101"><label data-native>'+t51('重复同一动作的间隔（秒）','Repeat interval (s)')+'<input type="number" min=".05" step=".05" value="'+F.gap+'" onchange="F.gap=Math.max(.05,+this.value);fight()"></label>' +estimate51+'</div>'+encounter29(e):'')+'<details><summary>'+t51('敌人防御、抗性与阶段','Defenses, resistances and phases')+'</summary>'+enemyPanel(e,false,true)+'</details><details><summary>'+t51('试算范围与限制','Estimate assumptions')+'</summary>'+limits42()+'</details></section></div><section id="chain31" data-native></section>'
 render31()
}
let proposed,ranked
function optimize(){
 const c=structuredClone(b),magic=F.mode==='spell',skill=F.mode==='skill',move=available(c).find(a=>a[0]===F.move),e=target41(target(),F)
 const hand=skillSide43()?left39(c):c
 if(!compareResult42(c,e))return toast(tx30('请先选择攻击','Select an attack'))
 const w=magic?variants(book[F.cast])[0]:aff39(hand).find(w=>w.affinityId===hand.aff)
 const score=o=>compareResult42(o,e)?.[0]??0
 let left=F.stat
 const stats=compute(c).stats
 for(let j=0;j<5;j++){
  let v=w.requirements[keys[j]]||0
  if(!magic&&!skill&&!c.two&&left39(c).weapon&&(move?.hands39||!skillSide43()&&shield39(left39(c).weapon))){
   const l=left39(c),lw=aff39(l).find(x=>x.affinityId===l.aff)
   v=Math.max(v,lw?.requirements[keys[j]]||0)
  }
  if(magic&&j>=2)v=Math.max(v,book[F.spell].spell[j-2])
  if(!j&&(magic?spellGrip101(c,F)==='both':skill?draft31.two:move?.two41??c.two)&&!w.paired)v=Math.ceil(v/1.5)
  const n=Math.max(0,v-stats[j+3])
  if(n>left)return toast('追加点数不足以满足需求')
  c.stats[j+3]+=n;left-=n
 }
 while(left>0){
  let best=0,pick=-1,cost=0
  for(let j=3;j<8;j++)for(let n=1;n<=Math.min(left,5,99-c.stats[j]);n++){
   const before=score(c);c.stats[j]+=n;const gain=(score(c)-before)/n;c.stats[j]-=n
   if(gain>best){best=gain;pick=j;cost=n}
  }
  if(pick<0)break
  c.stats[pick]+=cost;left-=cost
 }
 proposed=c
 pop('<h2>直伤加点建议</h2>'+table(attributes.slice(3),[b.stats.slice(3),c.stats.slice(3)])+'<p>预计直伤 '+score(b)+' → '+score(c)+'　剩余 '+left+' 点</p>'+btn('应用到当前配装','b=proposed;dlg.close();fight()','primary'))
}
function recommend(){return recommend43()}
const moreNotes={
 A1100:'观察力 +75。',A2070:'对防御中的目标造成的精力伤害 +40%。',A2100:'部分远程攻击有效距离提高约 65%。',A2110:'按绝对负重线性分段，0 / 8 / 16 / 20 / 30 重量时物理增伤约为 15 / 13.5 / 9 / 3.75 / 0%。',
 A4100:'格挡时精力消耗的基础修正为 −20%，实际收益受防御强度影响。',A4110:'头部中弹受到的伤害降低 30%。',
 A5020:'每秒恢复 2 HP。',A5030:'击杀时恢复最大生命的 3% 加 30 HP。',A5040:'连续攻击满足条件时恢复最大生命的 3% 加 30 HP。',A5050:'致命一击恢复最大生命的 10% 加 85 HP。',A5060:'致命一击恢复 15 FP。',A6110:'击杀敌人恢复 3 FP。',A8000:'每 2 秒恢复 1 FP。',
 A8090:'格挡时属性承伤降低 20%。',A8120:'异常触发后的抗性提升时间为毒和腐败 120 秒、冻伤 45 秒、出血睡眠发狂 30 秒。',A8150:'精确瞄准射击伤害提高 12%。',A8200:'喝露滴圣杯瓶后约 2 秒强韧提高约 54%。',A8210:'重负重时承伤 −10%，超重时 −20%。',A8220:'满足架式条件并保持约 1 秒后，指定战技伤害提高 45%。',A8230:'致命一击后增伤 20%，持续 20 秒。',
 G11006:'清除当前异常累积，抗性提高 90，持续 180 秒。',G11007:'180 秒内生命降至 21% 以下时一次性恢复最大生命的 30%。',G11009:'每秒恢复 7 HP，持续 180 秒，总计 1260 HP。',G11013:'持续 180 秒。',G11016:'效果生效后至触发爆炸行为的参数时长 2.7 秒（0.1 + 0.2 + 2.4）。',G11017:'效果生效后至触发爆炸行为的参数时长 2.9 秒（0.2 + 0.2 + 2.5）。',G11020:'15 秒内符合条件的非物理攻击每次恢复最大生命的 5%。',G11025:'10 秒内 FP 消耗降至 0。汇总页的 15 秒已与本机参数和单页不符。',
 G2011010:'周围友方每秒恢复 7 HP，持续 180 秒。',G2011020:'命中时恢复最大生命的 0.75%，持续 45 秒。',G2011030:'命中时恢复 5 FP，持续 45 秒。',G2011040:'持续 30 秒，使沾油的敌人受到的火伤增加 20%。',G2011060:'召唤灵魂伤害提高 7.5%，持续 180 秒。',
 G6430:'持续 90 秒，每秒恢复 8 HP。',G6431:'持续 90 秒，每秒恢复 12 HP。',G4130:'阵内魔力伤害提高 22.5%。效果记录中的 1.5 秒是刷新段，不是整个法阵的持续时间。'
}
Object.assign(specials,moreNotes)
function healing(o){
 if(!['G6420','G6421','G6422','G6423','G6424','G2006400'].includes(o.id))return []
 return Object.entries(B.items[o.id].effects).filter(([id,e])=>id.length>=6&&e['单次生命变化（反向值）']<0).map(([id,e])=>-e['单次生命变化（反向值）'])
}
function faithScale(calc){
 const w=variants(book[F.cast])[0],id=w.calcCorrectGraphIds?.[4]??0
 return 100*(1+interpolate(calc.r.stats[6],DB.reg.calcCorrectGraphs[id])*calc.res.coeff[3])
}
function statusReport(e,r){
 const a=r.data.slice(5).map((v,j)=>{
  const raw=e.res[j],th=limit33(e,j,0)
  return v?[j===4&&eternal(b.weapon)?'永眠':elements[j+5],round(v),raw==='Immune'?'免疫':th??tx30('待核','Unknown'),th>0?Math.ceil(th/v):'—']:[]
 }).filter(v=>v.length)
 return a.length?table(['异常','面板','首轮阈值','参考命中'],a)+'<small>按当前周目、每次 100% 状态倍率、不衰减估算。实际多段招式倍率及触发后的抗性会变化。</small>':''
}
function triggerChecks(){
 return [['kill','击杀敌人'],['madness','周围发狂'],['spirit','召唤灵魂死亡'],['crit','致命一击后'],['oil','目标已沾油'],['zone','身处魔法之境']].map(([k,v])=>'<label>'+v+'<input type="checkbox" '+(b[k]?'checked':'')+' onchange="b.'+k+'=this.checked;update()"></label>').join('')
}


// Coating, catalyst, upgrade and manual scaling belong to the same selection.
function clearCoat101(g,coat=''){
 Object.assign(g,{coat,coatCast101:'',coatLevel101:0,correction:100})
 return g
}
function validCoatTool102(g){
 const tool=g.coatCast101,level=g.coatLevel101??0
 if(!tool)return level===0
 const o=book[g.coat]
 if(!o?.spell||!B.items[g.coat]?.enchant?.slice(0,5).some(Boolean)||!book[tool]?.w)return false
 const w=variants(book[tool])[0]
 return !!w?.[o.t==='魔法'?'sorceryTool':'incantationTool']&&Number.isInteger(level)&&level>=0&&level<DB.reg.reinforceTypes[w.reinforceTypeId].length
}
function normalizeCoats102(c){
 for(const g of [c,c.left39,...Object.values(c.reserve39||{})]){
  if(g&&!validCoatTool102(g))clearCoat101(g,g.coat||'')
 }
}
function applyCoating(){
 if(!B.items[b.weapon].enh.includes(Math.max(0,b.aff)))return toast('当前武器或质变不接受附魔')
 clearCoat101(b,selected);go('build')
}
function gearSuggest(){
 const c=structuredClone(b),e=target41(target(),F)
 const score=x=>{
  const v=compareResult42(x,e)
  return !v||v[2]||compute(x).ratio>=.7?-1:v[0]??-1
 }
 const before=score(c)
 for(const [key,t,n] of [['tal','护符',4],['mix','灵药',2]]){
  const list=all.filter(o=>o.t===t),pool=onlyOwned101?list.filter(o=>owned101.has(o.id)):F.full32?list:list.filter(o=>fav.includes(o.id)||b[key].includes(o.id))
  c[key]=Array(n).fill('')
  for(let i=0;i<n;i++){
   let best=score(c),pick=''
   for(const o of pool){
    if(c[key].some(k=>k&&(o.id===k||key==='tal'&&o.group===book[k].group)))continue
    c[key][i]=o.id
    const v=score(c)
    if(v>best){pick=o.id;best=v}
    c[key][i]=''
   }
   c[key][i]=pick
  }
 }
 const after=score(c)
 if(after<0)return toast('当前能力或负重不满足条件，请先调整装备与加点')
 proposed=c
 pop('<h2>护符与灵药建议</h2><p>'+poolNote101()+'</p><p>'+[...c.tal,...c.mix].filter(Boolean).map(k=>esc(book[k].n)).join('　')+'</p><h3>预计直伤 '+(before<0?'条件不足':before)+' → '+after+'</h3>'+btn('采用建议','b=proposed;dlg.close();fight()','primary'))
}
Object.assign(specials,{
 W8030000:'部分跳跃攻击倍率高于同类大曲剑。展开逐段表可分别核对两种握持。',
 G340:'虫群存在 2 秒，每 0.6 秒生成一次子弹。子弹效果 3126 的基础出血为 70，附着链另有 20 的效果，不假定每段都命中。',
 G2000340:'虫群存在 4 秒，每 0.6 秒生成一次子弹。单个子弹的基础出血为 70，附着链另有 20 的效果。',
 G910:'出血累积清除参数为 −99999，实际最低为 0。',
 G2000910:'持续 60 秒，每 2 秒恢复 5 FP，关联睡眠效果每次累积 20。',
 G3311:'本地关联记录 503314 的发狂累积为 15。未核定每次生效间隔。',
 G7300:'自身发狂效果分两段记录，1730001 累积 14，1730002 累积 9。实际次数取决于释放过程。'
})


// 2.2  Independent scenario controls, scoped to the selected weapon and action.
let simulationKey='',scenario={}
function selectScenario(key){
 if(key!==simulationKey){simulationKey=key;scenario={}}
}
function hitInput(key,initial=0){
 const n=scenario[key]??initial
 return '<input aria-label="命中次数 '+key+'" type="number" min="0" max="99" style="width:64px" value="'+n+'" onchange="scenario[&quot;'+key+'&quot;]=Math.min(99,Math.max(0,Math.trunc(+this.value)||0));fight()">'
}
function extraHits(move,e,calc){
 const [anim,parts,note,chain=[],alts=[],events=[]]=move[6]
 selectScenario([b.weapon,b.two,move[0]].join('/'))
 let html=''
 if(events.length)html+='<details><summary>本机动画事件 · '+events.length+' 条</summary>'+table(['攻击 ID','判定','首帧','末帧','来源'],events.map(([id,j,s,end,t])=>[id,j,s,end,({1:'攻击',2:'投射物',307:'角色行为'})[t]]))+'</details>'
 if(move[6][6]){
  const [mv,sa,ty]=move[6][6]
  html+='<h3>1.17.2 社区表对照</h3>'+table(['来源','倍率 %','削韧','物理'],[['社区表',esc(mv),esc(sa),esc(ty)],['本机动画',parts.map(s=>s[1][0]).join(' + '),parts.map(s=>s[2]).join(' + '),parts.map(s=>physical[phys(s[3])]).join(' + ')]])
 }
 if(alts.length)html+='<h3>另一组判定</h3><small>以下为其他判定的单独试算。仅在本机动画中出现的判定可作为当前动作证据，不叠加到默认值。</small>'+table(['攻击 ID','倍率 %','削韧','直伤'],alts.map(([id,m,sa,t,base])=>[id,m.join('/'),sa,base.some(Boolean)||!t?'待核':sumHits(calcWeapon(b,e,[move[0],[m[0]],t,0,0,0,['',[[id,m,sa,t]]]]).hits)]))
 if(!chain.length&&parts.length<2)return html
 const list=parts.map((s,i)=>[s[0],calc.hits[i],s[2],'初击',1])
 for(const [id,m,sa,t,base,q] of chain){
  const hit=t&&!base.some(Boolean)?calcWeapon(b,e,[move[0],[m[0]],t,0,0,0,['',[[id,m,sa,t]]]]).hits[0]:null
  list.push([id,hit,sa,'后续弹 '+q,0])
 }
 let total=0,stance=0
 const rows=list.map(([id,hit,sa,kind,start],i)=>{
  const times=scenario[i]??start
  if(hit)total+=sumHits([hit])*times
  stance+=sa*times
  return [kind,id,hit?sumHits([hit]):'未定',stance43(sa*(calc.r.mul.saAttackPowerRate||1)),hit?hitInput(i,start):'—']
 })
 return html+'<h3>自选命中组合</h3><small>下表单独计算。后续弹可能替代初击或共用命中限制，默认 0 次。按实际命中填写，不叠加到右侧标准动作。</small>'+table(['来源','攻击 ID','单次直伤','削韧','次数'],rows)+'<p class="gold">组合直伤 '+total+'　削韧 '+stance43(stance*(calc.r.mul.saAttackPowerRate||1),e)+'</p>'
}
function cyclePanel(e,r){
 const cycles=B.cycles[F.spell]
 if(!cycles)return ''
 selectScenario('spell/'+F.spell)
 const seconds=scenario.seconds??cycles[0][1]
 return '<h3>持续效果估算</h3><label>观察时长（秒）<input type="number" min="0" step="0.1" value="'+seconds+'" onchange="scenario.seconds=Math.max(0,+this.value);fight()"></label>'+cycles.map(([kind,duration,gap,fixed,pct,id])=>{
  const max=kind==='恢复'?r.hp:(e.maximum||e.hp), n=Math.floor((Math.min(duration,seconds)+1e-7)/gap)
  return '<p>'+kind+' · #'+id+'　'+duration+' 秒，每 '+gap+' 秒 '+fixed+(pct?' + 最大生命 '+pct+'%':'')+'。按 '+max+' 生命估算，'+n+' 次共 '+Math.floor(n*(fixed+max*pct/100))+' HP。</p>'
 }).join('')+'<small>按完整间隔估算一次效果，不计反复刷新、逐跳取整和溢出。毒与腐败需先触发。区域效果按单次附着显示。独立于直伤。</small>'
}
function skillView(e){
 const weapon=B.items[b.weapon],id=(B.items[b.ash]||weapon).skillId,skill=B.skills[id]
 const [v,sa,p1,p2]=weapon.weaponFields||[]
 const raw=F.mode==='events'
 const keys=Object.keys(B.dlcEvents).sort((a,b)=>B.eventNames[a][1].localeCompare(B.eventNames[b][1],'zh-CN'))
 if(!keys.includes(F.anim))F.anim=keys[0]
 const title=raw?B.eventNames[F.anim][1]+' · '+B.eventNames[F.anim][2]:skill?.[0]||tx30('无可用战技','No skill available')
 let html='<h2>'+esc(title)+'</h2><p>'+esc(book[b.weapon].n)+' +'+b.up+'</p>'
 if(raw)html+=sel('动画编号',keys.map(k=>opt(k,B.eventNames[k][1]+' · '+k,F.anim)).join(''),'F.anim=this.value;fight()')+'<small>按本机动画判定号检索。名称取自本机，按攻击编号和适用武器关联。同组推定仅供参考。</small>'
 else if(skill&&F.lack25===id&&(B.noFP25[id]||id===100))html+='<p data-native>'+tx30('FP 不足 · 实际消耗待核','Low FP · actual cost unknown')+'</p>'
 else if(skill)html+='<p>FP　'+skill[1].map((n,i)=>n<0?'':['L2','R1','R2','L1'][i]+' '+n).filter(Boolean).join('　')+'</p>'
 if(!raw&&skill)html+=id===801?'<small data-native>'+tx30('精力 12，FP 不足时 18（社区参考，未实测）。','Stamina 12, low FP 18 (community estimate).')+'</small>':costTable37(skill)
 if(!raw&&B.profiles[id])html+=btn(tx30('本战技机制','Skill details'),'profileBook('+id+')')
 if(['W32050000','W32090000','W32170000','W32290000','W32300000'].includes(b.weapon))html+='<p>1.17 新增的 8600 强化表独立倍率异常，当前已核对的大盾战技无适用独立段，普通面板另算。</p>'
 if(raw&&/^a913_04008[0-8]$/.test(F.anim)&&B.dlcEvents[F.anim].every(z=>z[1]===304))return html+'<p>王朝镰技的位移事件引用通用翻滚判定 304，不计作镰刀命中。</p>'
 if(!raw&&B.arrows41[id])return html+profileUI(id,e,true)
 if(!raw&&id===1182)return html+'<p data-native>'+tx30('仅模拟目标魔力、圣属性承伤增加，需确认命中。自身减防未计。','Assumes target hit. Magic and holy vulnerability only. Self vulnerability excluded.')+'</p>'
 if(!raw&&B.profiles[id])return html+profileUI(id,e,true)
 if(raw&&B.eventNames[F.anim][0]!==id)return html+'<p class="warn">当前战技与此动画不匹配，以下只列动画参数。切换到相应武器或战灰可模拟。</p>'+table(['帧','行为','攻击','倍率 %','基础值'],B.dlcEvents[F.anim].map(z=>[z[9],z[0],z[1],z[2].join('/'),z[3].join('/')]))
 if(!raw){
  const group=keys.filter(k=>B.eventNames[k][0]===id)
  if(group.length)html+=btn(tx30('高级数据查询 · 对应动画','Advanced data · linked animations'),"advanced44('"+group[0]+"')")
 }
 const allRows=raw?B.dlcEvents[F.anim]:skill?.[2]||[]
 const filter=([h])=>allows43(id,weapon,v,h)
 const lowRows=!raw&&(id===100?[300000001]:B.noFP25[id])
 if(lowRows)html+=sel('施放分支',opt(0,'FP 充足',+(F.lack25===id))+opt(1,'FP 不足',+(F.lack25===id)),'F.lack25=+this.value?'+id+':null;fight()')+'<small>每个动作单独选择 FP 状态。只填写实际命中的次数，蓄力与未蓄力分开计算。帧号从 1 开始，每秒 30 帧。</small>'
 const applicable=allRows.filter(filter).filter(z=>!lowRows||lowRows.includes(z[0])===(F.lack25===id))
 const rows=raw?applicable:applicable.filter((z,i)=>applicable.findIndex(x=>x[0]===z[0]&&x[1]===z[1])===i)
 if(applicable.length>rows.length)html+='<small>同一行为下重复引用相同攻击参数的弹道已合并，列出首个弹号。</small>'
 if(!rows.length||v==null)return html+'<p>未找到适用于此装备的攻击参数。可在配装中更换武器或战灰。</p>'
 selectScenario([F.mode,!!F.leftSkill41,b.weapon,b.ash,raw?F.anim:id,!!lowRows&&F.lack25===id].join('/'))
 skill31={title,rows,id,low:!!lowRows&&F.lack25===id}
 if(!raw&&(!skill31.low||id===100)&&!B.buffs41[id]&&!Object.keys(scenario).length){
  const normal=rows.map((z,i)=>[z,i]).filter(([z])=>!B.noFP25[id]?.includes(z[0])&&!/Lacking FP|Insufficient FP/i.test(B.stageLabels[z[1]]?.[0]||''))
  if(id===100&&rows.length===1)scenario[0]=1
  else if(normal.length===1)scenario[normal[0][1]]=1
  else html+='<small data-native>'+tx30('存在多段或互斥派生，请按实际命中填写次数。','Multiple possible hits. Enter actual counts.')+'</small>'
 }
 const r=compute({...b,action:-1,segment41:true}),boost=b.tal.includes('A1231')?1.15:b.tal.includes('A1230')?1.1:1
 let total=0,st=0,unknown=false
 const body=rows.map(([h,aid,m,base,at,rate,add,bullet,num,frame,j],i)=>{
  const {hit,stance,power,rate0,correction,note}=skillAttack(b,r,rows[i],e,boost)
  const can=hit!=null
  const f=bonus41(b,e,{},[aid]);const label=[stage42(rows[i],id),...f.ids].filter(Boolean).join(' · ')
  const explain=(label?esc(label)+'<br>':'')+(power.some(Boolean)?'× '+rate0+(fixedLabel24(aid,correction))+'<br>'+power.map(round).join('/'):'—')+(note?'<br>'+note:'')
  const n=scenario[i]??0
  if(n&&!can)unknown=true
  total+=(hit||0)*n;st+=stance*n
  return [(raw?'帧 '+frame+' / '+j+'<br>':'精力 '+(B.costs[h]??'—')+'<br>')+h+'<br>'+aid,bullet?'弹 '+bullet+' × '+num:'本体',new Set(m).size===1?m[0]:m.join('/'),base.some(Boolean)?base.join('/'):'—',explain,hit??'待核',stance,hitInput(i)]
 })
 return html+skillStats42(total,st,e,unknown)+'<p class="gold">选中段直伤 '+(unknown?'含未定项，已知 '+total:total)+'　削韧 '+round(st)+'</p><small>按实际命中填写次数。各行可能是不同派生、无 FP 分支或同一弹道的不同阶段。'+(skill?.[3]&&!raw?'同名战技需核对攻击编号。':'')+'倍率和基础值按物理、魔力、火、雷、圣排列。独立攻击按本机强化倍率、属性曲线及战技覆盖表估算，补正后基础攻击尚未计入增益和敌方防御。共用攻击 ID 的行名仅供参考。</small>'+table(['行为 / 攻击 ID','来源','倍率 %','基础值','派生 / 补正后基础攻击','直伤','削韧','次数'],body)
}

function spellGroup(e,x){
 if(x.segments.length<2)return ''
 selectScenario('spell/'+F.spell)
 let total=0,st=0
 const rows=x.segments.map((s,i)=>{
  const result=castSpell(b,e,i,1),damage=sumHits(result.hits),n=scenario[i]??0
  total+=damage*n;st+=result.st*n
  return [s[0],damage,result.st,hitInput(i)]
 })
 return '<details '+(Object.keys(scenario).length?'open':'')+'><summary>组合不同法术攻击段</summary><small>只填写同次施法实际命中的段数，蓄力与未蓄力可能互斥。下表独立统计。</small>'+table(['攻击 ID','单次直伤','单次削韧','次数'],rows)+'<p class="gold">组合直伤 '+total+'　削韧 '+round(st)+'</p></details>'
}



// Source of the scalar and per-channel overrides: local ReinforceParamWeapon and AttackElementCorrectParam.
function skillAttack(c,r,z,e,boost=1){
 const [h,aid,mv,base,at,rate,flat,bullet]=z
 const [override,add,one,source]=B.attackRules[aid]
 const [,sa,p1,p2]=B.items[c.weapon].weaponFields
 const w=r.w,lv=Math.min(c.up,DB.reg.reinforceTypes[w.reinforceTypeId].length-1)
 const fixed=aid===300000682||aid===300000683
 const stage=DB.reg.reinforceTypes[w.reinforceTypeId][lv],rate0=fixed?1:B.baseRates[w.reinforceTypeId][lv]
 const correction=override<0?w.attackElementCorrectId:override
 const grid=B.element[correction],coef=Object.fromEntries(w.attributeScaling)
 const type=[2,1,3,0][at===253?p1:at===252?p2:at]
 const direct=base.some(Boolean)&&!!(bullet||add)
 const stats=r.stats.slice(3)
 if(c.two&&!one&&!w.paired)stats[0]=Math.floor(stats[0]*1.5)
 const hand=one&&c.two?compute({...c,two:false,action:-1,segment41:true}):r
 const power=base.map((n,i)=>{
  if(!direct||!n)return 0
  if(fixed)return n
  if(override===1005)return n*rate0
  const graph=DB.reg.calcCorrectGraphs[w.calcCorrectGraphIds?.[i]??0]
  let scale=1
  for(const [j,replace,influence] of grid?.[i]||[]){
   const k=keys[j]
   if(stats[j]<(w.requirements[k]||0)){scale=.6;break}
   scale+=(replace<0?coef[k]||0:replace/100)*stage.attributeScaling[k]*interpolate(stats[j],graph)*influence/100
  }
  return n*rate0*scale
 })
 if(!B.tags41[aid]?.some(k=>k===112||k===111))boost=1
 const f42=bonus41(c,e,{},[aid,null,null,type===3?'pierce':''])
 const vec=mv.map((m,i)=>(hand.dmg[i]*m*.01+power[i]*r.atk[i])*boost*f42.pre*(i===0?f42.physicalOnly:i===1?f42.magicOnly:1))
 const note=B.specialNotes[aid]||(!direct?'':!grid?'补正缺行，按无额外补正预览':source===1?'特殊来源，补正为估算':w.reinforceTypeId===8600?'本机强化曲线异常':'')
 const valid=(!vec[0]||type!=null)&&(!direct||rate0>0)&&vec.some(x=>x>0)
 return {firePower:valid?damage(e,vec,type??0,r)[2]*f42.post:0,fire:valid&&vec[2]>0,power,rate0,correction,note,hit:!mv.some(Boolean)&&!base.some(Boolean)?0:valid?sumHits([damage(e,vec,type??0,r).map(v=>v*f42.post)]):null,stance:stance43((sa*rate*.01+flat)*(r.mul.saAttackPowerRate||1),e)}
}


function fixedLabel24(a,c){return a===300000682||a===300000683?' · 固定值':' · 补正 '+c}
function profileBook(id=301){
 pop('<h2>战技机制 · 35 项</h2>'+sel('选择战技',Object.keys(B.profiles).map(k=>opt(k,B.skills[k][0]+' · '+B.profiles[k].kind,id)).join(''),'profileBook(+this.value)')+profileUI(id,null,false))
}
function profileUI(id,e,active){
 const p=B.profiles[id]||{kind:'弹药射击',ref:'BehaviorParam_PC',frames:[],desc:'按对应箭种筛选攻击段。',atk:1,cut:1,ammo:B.arrows41[id]}
 let html='<h3>'+esc(B.skills[id][0])+' · '+esc(p.kind)+'</h3><p>'+esc(p.desc)+'</p><small>本机依据　'+esc(p.ref)+'</small>'
 const metrics=[]
 if(p.dur>0)metrics.push(['持续时间',p.dur+' 秒'])
 if(p.atk!==1)metrics.push(['攻击倍率','× '+p.atk])
 if(p.cut!==1)metrics.push([+id===1013?'目标承伤':'承伤倍率','× '+p.cut])
 if(metrics.length)html+=table(['效果','数值'],metrics)
 if(!B.buffs41[id]&&(p.atk!==1||p.cut!==1))html+='<small>单项效果预览，未自动叠加到配装。</small>'
 if(p.frames.length)html+='<p>每秒 30 帧，按动画起点计时。不同派生分开查看。</p>'+table(['动画','事件','开始','结束','动作别名'],p.frames.map(x=>x.map(y=>esc(String(y)))))
 if(!p.ammo)return html
 const ids=Object.keys(p.ammo).filter(k=>!active||B.ammo29[k]?.[0]===B.items[b.weapon].ammo29);if(!ids.length)return html
 if(!active)return html+'<p>支持 '+ids.length+' 种弹药，装备对应武器与战技后可计算伤害。</p>'
 const key=ids.includes(F.ammo)?F.ammo:ids[0];F.ammo=key
 html+=sel('弹药',ids.map(k=>opt(k,book[k].n,key)).join(''),'F.ammo=this.value;fight()')
 selectScenario(['ammo',b.weapon,id,key].join('/'))
 const [flat,segs]=p.ammo[key],c={...b,two:false,action:-1,segment41:true},r=compute(c)
 skill31={id,title:B.skills[id][0],rows:segs,ammo:key,flat}
 r.dmg=r.dmg.map((x,i)=>x+flat[i]*r.atk[i])
 const boost=b.tal.includes('A1231')?1.15:b.tal.includes('A1230')?1.1:1
 let total=0,st=0,unknown=false
 const body=segs.map((z,i)=>{
  const x=skillAttack(c,r,z,e,boost),n=scenario[i]??0,j=z[0]%1000
  const name=[886,895,505,885,901,875,825,815,816,835,845,855,856].includes(j)?'FP 不足':+id===5360?(j===880?'主箭':'分散'):'射击'
  if(n&&x.hit==null)unknown=true
  total+=n*(x.hit||0);st+=n*x.stance
  return [name+' · '+j,z[1],z[2].join('/'),x.hit??'待核',x.stance,hitInput(i)]
 })
 return html+skillStats42(total,st,e,unknown)+'<p class="gold">选中段直伤 '+(unknown?'含未定项，已知 ':'')+total+'　削韧 '+round(st)+'</p><small>按命中次数输入，互斥分支请分开计算。弹药基础攻击按物理、魔力、火、雷、圣排列为 '+flat.join('/')+'。未计异常触发、距离衰减和爆炸重叠。</small>'+table(['分支','攻击 ID','倍率 %','单次直伤','削韧','次数'],body)
}

function auditBook25(){
 pop('<h2>历版规则核对</h2><p>35 个规则快照 · 14 版社区表 · 7,586 条字段差异</p><small>以本机 11730034 为起点，按 Smithbox 的 34 份差分反推。五份旧文件抽查 8,633 个字段，均吻合。内部版本号用于标记规则变化。1.12 系列部分数据仅与后续规则相符。</small><label>检索名称、攻击 ID、字段或版本<input id="auditQuery25" oninput="auditRows25(0)" placeholder="例如 300000290 或 1.06"></label><div id="auditBody25"></div>')
 auditRows25(0)
}
function auditRows25(page){
 const q=document.getElementById('auditQuery25').value.trim().toLowerCase().split(/\s+/)
 const data=B.audit25.filter(r=>q.every(t=>[r[0],r[1],r[2],r[3],r[8],r[9],r[7]].join(' ').toLowerCase().includes(t)))
 const offset=page*30,nav='<p>共 '+data.length+' 条　'+(page?btn('上一页','auditRows25('+(page-1)+')'):'')+' '+(offset+30<data.length?btn('下一页','auditRows25('+(page+1)+')'):'')+'</p>'
 document.getElementById('auditBody25').innerHTML=nav+(data.length?table(['表版本 / 内部号','攻击 / 字段','社区 / 对照 / 本机','核验依据'],data.slice(offset,offset+30).map(([v,id,en,f,x,y,z,path,note,num])=>[esc(v)+'<br>'+num,esc(en)+'<br>'+id+'<br>'+esc(f),[x,y,z].join(' / '),esc(note)+'<br><small>'+esc(path)+'</small>'])):'没有符合条件的记录')
}
function tear25(mix,time){
 const l=mix.includes('G11016'),r=mix.includes('G11017')
 if(!l&&!r)return ''
 const delay=r?2.9:2.7,lifeEnd=r?3.2:3
 const phase=time<delay?'尚未触发':time<lifeEnd?'处于弹道寿命内':'理论寿命已结束'
 return (r?note28(B.items.G11017.audit28):'')+'<p class="gold">爆裂结晶露滴 · '+(l&&r?'双份':'单份')+' · '+phase+'</p><small>从效果生效计时，'+delay+' 秒触发，弹道寿命 0.3 秒，理论终点 '+lifeEnd+' 秒。基础圣攻击 '+(l&&r?1750:800)+'，实际命中另计。</small>'
}

function badge28(x){
 if(!x)return ''
 return '<strong class="'+(['参数已核','减伤已核'].includes(x[0])?'gold':'warn')+'">'+esc(x[0])+'</strong>'
}
function note28(x){
 if(!x)return ''
 if(EN30)return '<details data-native><summary>'+(/已核/.test(x[0])?'Parameters checked':'Review required')+' · original note</summary>'+esc(x.join(' · '))+'</details>'
 const label=/^[12]h /.test(x[1])?friendly(x[1]):x[1]
 return '<p>'+badge28(x)+'　'+esc(label)+'</p><small>'+esc(x[2])+'</small>'
}
function enemy28(e){
 if(EN30)return (e.chara?' · Character '+e.chara:'')+(e.phase29?' · Phase record':'')+(e.audit28&&e.audit28[0]!=='参数已核'?' · Pending':'')
 let s=e.chara?' · 配置 '+e.chara:''
 if(e.phase29)s+=' · '+e.phase29[0];if(e.audit28&&e.audit28[0]!=='参数已核')s+=' · 待核'
 return s
}
function gear28(e){
 let s=note28(e.audit28?.[0]==='参数已核'?['减伤已核',...e.audit28.slice(1)]:e.audit28)
 if(!e.gear28)return s
 const [map,actor,gear]=e.gear28
 return s+'<details><summary>本机地图与防具配置</summary><small>'+esc(map)+' / '+esc(actor)+' · '+e.chara+'</small>'+table(['部位','装备','编号'],gear.map((k,j)=>[['头','身','手','腿'][j],k<0?'空':esc(book['P'+k]?.n||'参见编号'),k<0?'—':k]))+'</details>'
}
function audit28(){
 if(EN30){pop('<article data-native><h2>Review · 36 cases</h2>'+sel('Status',['仅待核','机制待核','来源待核','参数已核','全部'].map((v,i)=>opt(v,['Pending','Mechanism pending','Source pending','Checked','All'][i],'仅待核')).join(''),'rows28(this.value)')+'<div id="reviewRows28"></div></article>');rows28('仅待核');return}
 pop('<h2>争议复核 · 36 项</h2><small>参数已核表示可按本机字段复算。机制待核涉及实际接触、分支或装备处理。来源待核表示采用本机参数，外部差异原因尚不明确。</small>'+sel('核验状态',['仅待核','机制待核','来源待核','参数已核','全部'].map(v=>opt(v,v,'仅待核')).join(''),'rows28(this.value)')+'<div id="reviewRows28"></div>')
 rows28('仅待核')
}
function rows28(scope){
 const data=B.review28.filter(r=>scope==='全部'||(scope==='仅待核'?r[0]!=='参数已核':r[0]===scope))
 if(EN30){document.getElementById('reviewRows28').innerHTML=data.map(explanation34).join('');return}
 document.getElementById('reviewRows28').innerHTML='<p>共 '+data.length+' 项</p>'+data.map(r=>{
  const [status,key,name,label,why,ext,local,proof]=r
  const title=key.startsWith('W')?friendly(label):label
  return '<details style="padding:9px 0;border-top:1px solid #89744655"><summary>'+badge28(r)+'　'+esc(name)+' · '+esc(title)+'</summary><p>'+esc(why)+'</p><small style="overflow-wrap:anywhere">编号 '+esc(String(key))+'<br>资料记录　'+esc(ext)+'<br>本机核对　'+esc(local)+'<br>'+esc(proof)+'</small></details>'
 }).join('')
}

function stage29(e,scale){
 const [label,reason,[base,ix]]=e.phase29
 const maximum=Math.floor(base*scale),record=Math.floor(e.hp*scale)
 const shared=!!shared32(e.id),flower=[52300096,52300196,52300296,52300396,52300496,52300596].includes(+e.id),rot=e.id==='21202056'
 const key=(shared?shared32(e.id)[0]:e.id)+'_'+F.cycle
 const percent=F.phasePercent?.[key]??(shared?F.phasePercent?.[shared32(e.id)[1]+'_'+F.cycle]:null)??(rot?80:100)
 const hp=Math.max(1,Math.floor(maximum*percent/100))
 const start=shared&&ix===1&&percent===100?'未指定剩余量，按满条试算':percent+'%'
 const control=sel('本次模拟生命占比', [...new Set([100,80,70,60,50,40,30,20,10,percent])].map(v=>opt(v,v+'%',percent)).join(''),'F.phasePercent??={};F.phasePercent["'+key+'"]=+this.value;saveFight();go(page)')
 const numbers=flower?'一周目三阶段上限 7,560 / 13,608 / 12,403。触发阶段扣血时可选 70%。':shared?'每个阶段沿用同一总血条，切勿相加。':rot?'按 80% 估计时一周目为 14,778。':''
 if(EN30)return {hp,maximum,stageHtml:'<section data-native><b>'+(shared?'Shared HP · automatic defense switch':flower?'Independent bars · sequential estimate':'Phase estimate')+'</b><p>Entity HP '+record+' · Max '+maximum+' · '+percent+'%</p>'+control.replace('本次模拟生命占比','Remaining HP')+'<details><summary>Original evidence</summary>'+esc(reason)+'</details></section>'}
 return {hp,maximum,stageHtml:'<h3>'+label+'</h3><small>'+esc(reason)+' '+numbers+'</small><p>阶段记录 '+record+' · 血条上限 '+maximum+' · '+start+'</p>'+control}
}
function evidence29(e){
 if(EN30)return (e.stageHtml||'')+[e.hp29,e.def29,e.ng29,e.sa29].map((v,i)=>v?'<details data-native><summary>'+['HP recalculated from Vigor curve 100 and active rates','Defense comparison','NG scaling','Stance comparison'][i]+(v.includes('待核')?' · pending':'')+' · original</summary>'+esc(v)+'</details>':'').join('')
 return (e.stageHtml||'')+[e.hp29,e.def29,e.ng29,e.sa29].filter(Boolean).map(s=>'<p class="'+(s.includes('待核')?'warn':'gold')+'">'+esc(s)+'</p>').join('')
}
const categories33={'防御':'Defense','失衡':'Stance','射击':'Shot','护符':'Talisman','图鉴':'Catalog','生命':'HP','周目':'NG scaling','段序':'Hit order','动作':'Move','阶段':'Phase','挥击':'Swing','已核':'Checked','待核':'Pending','全部':'All'}
function audit29(){
 const categories=[...new Set(B.ledger29.map(r=>r[0]))]
 if(EN30)pop('<article data-native><h2>Earlier discrepancies · '+B.ledger29.length+'</h2><p>Local 1.17.3 vs. Fextralife · 76 motion totals and 14 hit orders. Expand for original evidence.</p>'+sel('Status',['待核','已核','全部'].map(k=>opt(k,categories33[k],'待核')).join(''),'filter29.state=this.value;rows29()')+sel('Category',['全部',...categories].map(k=>opt(k,categories33[k],'全部')).join(''),'filter29.kind=this.value;rows29()')+'<input type="search" placeholder="Original name or ID" oninput="filter29.q=this.value;rows29()"><div id="ledger29"></div></article>')
 else pop('<h2>历史参数差异 · 502</h2><small>按记录统计，同一对象可能涉及多个字段。已核限于列出的本机参数。76 条倍率总和差异与 14 条段序差异分列。来源为本机 1.17.3 和 Fextralife Motion Values。</small>'+sel('核验状态',['待核','已核','全部'].map(s=>opt(s,s,'待核')).join(''),'filter29.state=this.value;rows29()')+sel('分类',['全部',...categories].map(s=>opt(s,s,'全部')).join(''),'filter29.kind=this.value;rows29()')+'<input type="search" placeholder="名称、编号或证据" oninput="filter29.q=this.value;rows29()"><div id="ledger29"></div>')
 filter29={state:'待核',kind:'全部',q:''};rows29()
}
let filter29
function rows29(){
 const rows=B.ledger29.filter(([kind,name,state,why])=>(filter29.kind==='全部'||filter29.kind===kind)&&(filter29.state==='全部'||filter29.state===state)&&fmt(name+why).includes(fmt(filter29.q)))
 $('#ledger29').innerHTML='<p>'+rows.length+tx30(' 条',' records')+'</p>'+rows.map(([k,n,s,d])=>'<details><summary>'+esc(tx30(k,categories33[k])+' · '+n+' · '+tx30(s,categories33[s]))+'</summary><p>'+esc(d)+'</p></details>').join('')
}
function shot29(c){return shot31(c,F.ammo)}
function shot31(c,ammo){
 const type=B.items[c.weapon].ammo29
 const ids=Object.keys(B.ammo29).filter(id=>B.ammo29[id][0]===type)
 const id=ids.includes(ammo)?ammo:ids[0]
 const [,beh,bullet,z]=B.ammo29[id]
 const m=['Shot',[z[1][0]],z[3],null,null,null,['弹道 '+bullet,[z],'弹药行为 '+beh+' · 单发试算']]
 m.ammo=id;m.options=ids
 return m
}
function benefit29(r){
 const has=k=>b.tal.includes(k),out=[]
 const n=(id,label)=>'<label>'+label+'<input type="number" min="0" max="9999" value="'+(b[id]||0)+'" onchange="b[\''+id+'\']=Math.max(0,Math.min(9999,Math.floor(+this.value)||0));update()"></label>'
 const kills=b.kills29||0,crits=b.crits29||0
 let inputs=''
 if(has('A5030')||has('A6110'))inputs+=n('kills29','有效击杀次数')
 if(has('A5050')||has('A5060'))inputs+=n('crits29','有效致命触发次数')
 if(has('A5020'))inputs+=n('secs29','佩戴整秒数')
 const hp=(has('A5020')?2*(b.secs29||0):0)+(has('A5030')?kills*(30+Math.floor(.03*r.hp)):0)+(has('A5050')?crits*(85+Math.floor(.1*r.hp)):0)
 const fp=(has('A6110')?3*kills:0)+(has('A5060')?15*crits:0)
 if(inputs)out.push(inputs+'<p>理论累计恢复　HP +'+hp+'　FP +'+fp+'</p><small>按每次向下取整，不扣溢出。触发次数由你输入。</small>')
 if(has('A1100'))out.push('<p>基础及银色粪金龟寻获力 '+(175+r.stats[7])+'（含 +75）</p>')
 for(const k of b.tal)if(book[k]?.detail29)out.push('<p>'+esc(book[k].n+' · '+book[k].detail29)+'</p>')
 return out.length?'<h3>条件与恢复</h3>'+out.join(''):''
}
function encounter29(e){
 if((!e.phase29&&!bars34(e))||!['weapon','spell'].includes(F.mode))return ''
 const group=shared32(e.id)||bars34(e)
 if(!group)return ''
 const move=available(b).find(m=>m[0]===F.move)
 if(!move&&F.mode==='weapon')return ''
 const shared=!!shared32(e.id)
 let rest=0
 const rows=group.map((id,i)=>{
  const t=targets.find(o=>+o.id===id),ng=F.cycle===1?null:t.ng,c=B.ng[F.cycle-2]
  const scale=ng?ng[0]*c[0]:1
  const state=t.phase29?stage29(t,scale):{hp:Math.floor(t.hp*scale)}
  const phase={...e,d:t.d.map(v=>ng?Math.round(v*ng[1]*c[1]):v),cut:t.cut};const calc=F.mode==='spell'?castSpell(b,phase):calcWeapon(b,phase,move)
  const damage=sumHits(calc.hits)
  let hp=Math.max(0,state.hp-threshold34({...t,hp:state.hp}))
  if(shared){
   if(!i){rest=+e.id===group[1]?state.hp:Math.min(state.hp,boundary34({...e,maximum:state.maximum},t,scale));hp=state.hp-rest}
   else hp=rest
  }
  if(!shared&&i<group.indexOf(+e.id))hp=0
  return [i+1,hp,damage,hp===0?0:damage?Math.ceil(hp/damage):null]
 })
 if(EN30)return '<article data-native><h3>Encounter estimate · repeat one action</h3><small>Phase thresholds are estimates. No overflow between stages, cutscene timing, healing or location modifiers.</small>'+table(['Phase','HP budget','Hit damage','Actions'],rows.map(r=>r.map(v=>v??'—')))+'<p>Total '+rows.reduce((n,r)=>n+r[1],0)+' HP · '+(rows.every(r=>r[3]!=null)?rows.reduce((n,r)=>n+r[3],0):'—')+' actions</p></article>'
 return '<h3>整场试算 · 同一攻击</h3><small>'+(shared?'沿用当前剩余生命，按阶段门槛分摊。':'各阶段使用对应记录的模拟占比。')+'不跨阶段结转溢出，不计恢复、部位与过场扣血，结果待核。</small>'+table(['阶段','预计需扣','单次直伤','动作数'],rows.map(r=>r.map(v=>v??'—')))+'<p>总计 '+rows.reduce((n,r)=>n+r[1],0)+' HP · '+(rows.every(r=>r[3]!=null)?rows.reduce((n,r)=>n+r[3],0):'待核')+' 次动作</p>'
}

function poise31(id,side,move,anim){
 const x=B.items[id],key=anim||move?.[6]?.[0],a=B.poise31[key]||[],check=x.poise31?.[side+' '+move?.[0]]
 const t=tr31
 if(!a.length&&typeof check?.[2]==='number')return '<div data-native class="armor31"><b>'+t('出手韧性 · 待核','Attack poise · pending')+'</b><p>'+t('社区同类参考值为 ','Class reference value ')+check[2]+t('，本机对应动画未找到 795 事件，暂不采用该数值。',' lacks a matching local 795 event. Value excluded.')+'</p></div>'
 if(!a.length)return '<div data-native class="armor31"><b>'+t('出手韧性','Attack poise')+'</b> · '+t('未核到附加强韧窗口','No verified poise window')+'<br><small>'+t('没有匹配到 795 事件，不能据此认定为零或全程能被打断。','No matching 795 event. This does not establish zero poise or guaranteed interruption.')+'</small></div>'
 const [code,add,ref,linked,prior]=check||['branch']
 const ok=code==='match'
 const lines={match:t('参数交叉一致 · 未实测','Parameters agree · not playtested'),conflict:t('社区值不同','Source mismatch'),branch:t('标记含义待核','Flag meaning unverified'),frames:t('动作映射或帧数待核','Frame mapping unverified'),legacy:t('旧版事件未对齐','Earlier event differs or is missing'),noRef:t('没有可比的社区数值','No matching reference value')}
 const name=lines[code]||t('待核','Unverified')
 const first=move?.[6]?.[1]?.[0]?.[5]
 return '<section data-native class="armor31"><div class="between"><b>'+t('出手韧性 · 自身抗打断','Attack poise · interruption resistance')+'</b><small class="'+(ok?'gold':'warn')+'">'+name+'</small></div>'+
 flag32(x,check,a)+a.map(([f,g,j,typ,src,ratio,m,old])=>'<p>'+t('候选窗口','Event window')+' <b>'+f+'–'+g+'</b> '+t('帧','frames')+'　'+(ok?t('附加强韧候选','Potential extra poise')+' <b class="gold">+'+add+'</b>':t('附加量待核','Bonus unverified'))+'</p>').join('')+
 (first?'<small>'+t('首次攻击判定在第 ','First attack check: frame ')+first+t(' 帧。','.')+'</small> ':'')+
 '<small>'+t('从第 1 帧开始，按 30 帧/秒换算。仅在窗口内可能生效，不是无敌帧，也不是对敌削韧。','30 fps, starting at frame 1. Only applies in the listed window. Not invulnerability or stance damage.')+'</small>'+
 '<details><summary>'+t('查看证据和限制','Evidence and limits')+'</summary><p>'+esc(key)+' · TAE 795</p>'+
 a.map(([f,g,j,typ,src,ratio,m,old])=>'<p>ToughnessParam '+j+' · type '+typ+' / source '+src+' · '+t('动作系数','Move factor')+' '+(m??'—')+' · 1.14 '+(old?'✓':'—')+'</p>').join('')+
 (check?'<p>'+t('武器系数 × 1000','Weapon coefficient × 1000')+' = '+x.innate31+(add!=null?' · '+t('本机参数乘积','Local product')+' '+add:'')+'<br>'+t('社区同类动作参考','Class reference')+' '+(typeof ref==='number'?ref:'—')+' · '+t('同版本帧表','Same-version frame data')+' '+(linked?'✓':'—')+'</p>':'')+
 '<small>'+t('本机 1.17.3 动画与规则、同版帧表、旧版事件及社区同类动作表交叉比较。帧表也源于游戏文件，不能替代实战。角色剩余强韧、特殊硬直、抓取和适用分支均可能改变结果。不将 PvP 倍率套入 PvE，不推断一定扛得住。','Local 1.17.3 data, a game-derived frame table, earlier events and a community class table. No gameplay verification. Remaining poise, reactions, grabs and branch conditions matter. PvP factors are excluded.')+'</small><p><a target="_blank" rel="noopener" href="https://docs.google.com/spreadsheets/d/1pVyZi-Do3NAcfyMzwE2cTzHc5Yp99fSLuKt-X71JAss/edit">Innate Poise ↗</a> · <a target="_blank" rel="noopener" href="https://github.com/EldenRingDatabase/er-animation-data-diff/tree/d26d510738cde477eb27275d803f68b4f2c7b997">TAE 1.14 ↗</a> · <a target="_blank" rel="noopener" href="https://github.com/AtomechLLC/game-animation-library">Frame data ↗</a></p></details></section>'
}

function summaryPoise31(id,x){
 const t=tr31,rows=[]
 for(const side of ['1h','2h'])for(const a of B.moves[x.mv][side]||[]){
  const check=x.poise31?.[side+' '+a[0]]
  if(!check)continue
  const frames=(B.poise31[a[6][0]]||[]).map(z=>z[0]+'–'+z[1]).join(', ')
  rows.push([side==='1h'?t('单手','1H'):t('双手','2H'),esc(EN30?a[0]:friendly(a[0])),frames||'—',check[0]==='match'?'+'+check[1]:t('待核','Pending'),btn(t('核对','Inspect'),"setWeapon('"+id+"');b.two="+(side==='2h')+";F.move="+JSON.stringify(a[0])+";F.mode='weapon';go('fight')")])
 }
 return '<details data-native class="guide31"><summary>'+t('出手韧性与生效窗口','Attack poise and timing')+' · '+(rows.length||t('未收录','No records'))+'</summary><small>'+t('仅列有事件或有社区数值的动作。每秒 30 帧。加值表示自身抗打断的候选增量，未列出不代表为零。点核对查看依据，会切换当前武器。','Moves with events or reference values only. At 30 fps. Added poise is provisional. Missing does not mean zero. Inspect switches your weapon.')+'</small>'+(rows.length?table([t('握持','Grip'),t('动作','Move'),t('候选帧','Frames'),t('附加强韧','Extra poise'),''],rows):'')+'</details>'
}

let draft31=null,skill31=null
const action31=(z,en,fn,cls='')=>btn(tr31(z,en),fn,cls)
function steps31(){return F.steps31??=[]}
function item31(id){return book[id]?(EN30?book[id].en:book[id].n):id}
function stepTitle31(s){
 if(s.kind==='goods')return goodsName46(s)
 const hand=tr31(s.two?'双手':'单手',s.two?'2H':'1H')
 if(s.kind==='weapon'&&motion33(s)?.hands39)return friendly(s.move)+(s.omit42?.length?tr31(' · 部分命中',' · partial hits'):'')+' · '+name39(s.weapon)+' +'+s.up+' / '+name39(s.left39.weapon)+' +'+s.left39.up
 if(s.kind==='weapon')return (/Left|Right|Riposte|Backstab|Mounted/.test(s.move)?'':hand+' · ')+(s.ammo?item31(s.ammo):EN30?s.move:friendly(s.move))
 if(s.kind==='spell')return item31(s.spell)+' · #'+B.items[s.spell].segments[s.part][0]+' ×'+s.count+(s.charged?tr31(' 蓄满',' Charged'):'')
 return (staleWheel45(s)?tr31('需重选 · ','Reselect · '):s.low33?tr31('FP 不足 · ','Low FP · '):'')+(s.side41==='L'?tr31('左手 · ','Left · '):'')+(s.buff41?tr31('附魔 · ','Coat · '):'')+(EN30?(Object.keys(DB.dict30).find(k=>DB.dict30[k]===s.title)||s.title):s.title)+' · '+(s.branch33>=0?['L2','R1','R2','L1'][s.branch33]+' ':'')+s.parts.map(a=>'#'+a[0][1]+' ×'+a[1]).join(' / ')
}
function setup31(calc){
 const t=tr31
 const {weapon,up,aff,two,ash,coat,correction}=b
 const data={aim42:!!F.aim42,side41:activeLeft42?'L':'R',leftTwo42:leftGrip42(b),state41:F.state41||'normal',factor41:target41({},F).factor41,weapon,up,aff,two,ash,coat,correction,left39:copy39(left39(b)),spares:[...b.spares],kind:F.mode,reps:1,gap:Math.max(.05,Math.min(60,+F.nextGap32||1))}
 data.coatCast101=b.coatCast101||'';data.coatLevel101=b.coatLevel101||0
 draft31=null
 if(F.mode==='goods')draft31={...data,goods44:F.goods44,...(F.goods44==="G2001710"?{quick49:!!F.quick49,distance49:F.distance49??30}:{}),more46:{...F.more46},bullet45:good45(F).bullet,contacts45:F.contacts45||1}
 else if(F.mode==='weapon'&&calc?.hits?.length){
  const m=available(b).find(x=>x[0]===F.move)
  if(m)draft31={...data,move:F.move,ammo:m.ammo,omit42:mask42(m)}
 }else if(F.mode==='spell'&&calc?.hits?.length){
  draft31={...data,spell:F.spell,part:F.part,count:F.count,charged:F.charged,cast:F.cast,level:F.up,castHand101:spellGrip101(b,F)}
 }else if(skill31){
  const parts=skill31.rows.map((z,i)=>[z,scenario[i]??0]).filter(z=>z[1]>0)
  if(parts.length)draft31={...data,parts,art33:skill31.id,low33:skill31.low,title:skill31.title,ammo:skill31.ammo,flat:skill31.flat}
 }
 if(F.mode==='skill'&&!draft31&&[301,302,303,306,307,309,602,700,701,702,800,801,802,850,1010,5460].includes(art41(b)))draft31={...data,parts:[],art33:art41(b),title:B.skills[art41(b)][0]}
 if(F.mode==='skill'&&F.buff41&&B.buffs41[art41(b)]&&!skill31?.low){
  draft31??={...data,parts:[],art33:art41(b),title:B.skills[art41(b)][0]}
  draft31.buff41=true
 }
 if(draft31?.buff41&&!draft31.parts.length)draft31.coatOnly41=true
 if(draft31?.parts&&!draft31.parts.length&&!draft31.buff41)draft31.utility41=true
 const ready=!!draft31
 const warn=skill31?t('先填写本次实际命中的战技段次数。','Enter the hit count for the skill segments to include.'):t('此分支没有可独立结算的直伤。','No direct-damage segment to queue.')
 return preview43()+'<div data-native class="add31">'+(ready?choose33(draft31)+gap32():'')+(ready?action31('＋ 加入动作组合','+ Add to sequence','add31()','primary'):'<small>'+warn+'</small>')+action31('查看组合','View sequence','document.getElementById("chain31").scrollIntoView({block:"start"})')+'</div>'
}
function add31(){
 if(!draft31)return
 steps31().push(structuredClone(draft31));render31()
 toast(tr31('已添加第 ','Added step ')+steps31().length)
}
function changeStep31(i,how,value){
 const arr=steps31(),s=arr[i]
 if(how==='remove')arr.splice(i,1)
 else if(how==='duplicate')arr.splice(i+1,0,structuredClone(s))
 else if(how==='clear'){if(!confirm(tr31('清空当前组合？','Clear current sequence?')))return;F.steps31=[]}
 else if(how==='move'){if(!arr[i+value])return;arr.splice(i+value,0,arr.splice(i,1)[0])}
 else if(how==='stack32')s.stack32=+value
 else if(how==='reps')s.reps=Math.max(1,Math.min(99,Math.floor(+value)||1))
 else if(how==='gap')s.gap=Math.min(60,Math.max(.05,+value||.05))
 else if(how==='replace'&&draft31)arr[i]={...structuredClone(draft31),reps:s.reps,gap:s.gap,stack32:s.stack32}
 render31()
}
function roll31(s,e,time){
 e=target41(e,s)
 e.magic41=s.effects41?.magic41;e.auraPost41=s.effects41?.auraPost41||1;e.factor41*=e.auraPost41
 const c={...b,aim42:!!s.aim42,leftTwo42:!!s.leftTwo42,...s.effects41,left39:s.left39||bare39(''),spares:s.spares||['','','','',''],factors36:s.factors36,stack:s.stack32>=0?s.stack32:b.stack,weapon:s.weapon,up:s.up,aff:s.aff,two:s.two,ash:s.ash,coat:s.coat,correction:s.correction,time,action:-1}
 c.coatCast101=s.coatCast101||'';c.coatLevel101=s.coatLevel101||0
 if(s.kind==='goods'){
  const v=batch46(c,e,s)
  return [v.hp,v.st,false,true,v.r,null,v.hits.some(x=>x[1]>0),v.hits,v.oil]

 }
 if(s.kind==='weapon'){
  const m=s.ammo?shot31(s.leftTwo42?leftBuild39(c):c,s.ammo):motion33(s);if(m&&s.ammo&&s.leftTwo42)m.left41=m.two41=m.special41=true
  if(!m)return null
  const a=calcWeapon(c,e,m)
  return [sumHits(a.hits),a.st,a.r.lack.length>0,uncertain32(c,m),a.r,a.rows39,a.hits.some(x=>x[2]>0),a.hits.map(x=>[sumHits([x]),x[2]])]
 }
 if(s.kind==='spell'){
  const a=castSpell(c,e,s.part,s.count,{...s,up:s.level})
  return [sumHits(a.hits),a.st,a.lack,true,a.r,null,a.hits.some(x=>x[2]>0),a.hits.map(x=>[sumHits([x]),x[2]])]
 }
 if(staleWheel45(s))return [null,null,false,true,compute(c)]
 if(s.art33===103&&s.parts?.some(([z])=>z[0]===301811901))return [null,null,false,true,compute(c)]
 if(s.flat)c.two=false
 c.segment41=true;const r=compute(c),boost=c.tal.includes('A1231')?1.15:c.tal.includes('A1230')?1.1:1
 if(s.flat)r.dmg=r.dmg.map((x,i)=>x+s.flat[i]*r.atk[i])
 const segments45=[];let hp=0,st=0,unknown=false,estimate=false,fire=false
 for(const [z,n]of s.parts){
  const v=skillAttack(c,r,z,e,boost);fire||=v.fire;for(let j=0;j<n;j++)segments45.push([v.hit||0,v.firePower])
  if(v.hit==null)unknown=true
  if(v.note)estimate=true
  hp+=n*(v.hit||0);st+=n*v.stance
 }
 return [unknown?null:hp,round(st),r.lack.length>0,estimate||!!s.ammo,r,null,fire,segments45]
}
function keep31(action){
 const list=load('chains31',[])
 if(action==='save'){
  const name=prompt(tr31('组合名称','Sequence name'),tr31('动作组合 ','Sequence ')+(list.length+1))?.trim()
  if(!name)return
  list.push({name:name.slice(0,60),steps:structuredClone(steps31())})
 }else{
  const j=+document.getElementById('saved31').value
  if(!list[j])return
  if(action==='load'){
   if(steps31().length&&!confirm(tr31('替换当前组合？','Replace the current sequence?')))return
   F.steps31=structuredClone(list[j].steps)
  }else if(confirm(tr31('删除已保存的组合？','Delete saved sequence?')))list.splice(j,1)
 }
 try{localStorage.setItem('desk.chains31',JSON.stringify(list))}catch{toast(tr31('存储空间不足','Storage full'));return}
 render31()
}
function render31(){
 const panel=document.getElementById('chain31')
 if(!panel)return
 const t=tr31,arr=steps31(),e=target(),a=calculate31(arr,e),saved=load('chains31',[])
 const n=(s,i,k)=>'<input type="number" aria-label="'+(k==='reps'?t('重复','Repeat'):t('间隔','Interval'))+' '+(i+1)+'" min="'+(k==='reps'?1:.05)+'" step="'+(k==='reps'?1:.05)+'" max="'+(k==='reps'?99:60)+'" value="'+s[k]+'" onchange="changeStep31('+i+',\''+k+'\',this.value)">'
 let html='<div class="between"><h2>'+t('动作组合','Action sequence')+' · '+arr.length+'</h2><div>'+(arr.length?action31('保存组合','Save sequence',"keep31('save')")+' '+action31('清空组合','Clear sequence',"changeStep31(0,'clear')"):'')+'</div></div>'
 if(saved.length)html+='<div class="saved31"><label>'+t('已存组合','Saved')+'<select id="saved31">'+saved.map((r,i)=>opt(i,r.name,saved.length-1)).join('')+'</select></label>'+action31('载入','Load',"keep31('load')")+action31('删除已存组合','Delete saved sequence',"keep31('delete')")+'</div>'
 html+=action31('返回动作选择','Back to action selection',"document.querySelector('.controls').scrollIntoView({block:'start'})")
 if(!arr.length)html+='<p>'+t('尚未添加动作','No actions added')+'</p>'
 else{
  html+='<div class="metrics">'+metric(t('组合直伤','HP damage'),a.missing?'—':a.hp)+metric(t('累计削韧','Stance damage'),a.noSt?'—':a.st)+metric(t('循环用时','Cycle time'),a.elapsed+' s')+metric(t('平均每秒直伤','Damage per second'),a.missing?'—':round(a.hp/a.elapsed))+metric(t('目标剩余生命','Remaining HP'),a.missing?'—':a.remaining)+'</div>'
  html+=timerPanel32();html+=table(['#',t('起点','Start'),t('动作与武器','Action and gear'),t('重复','Repeat'),t('间隔','Gap')+' (s)',t('连击档','Tier'),t('直伤','Damage'),t('削韧','Stance'),t('编辑','Edit')],arr.map((s,i)=>{
   const r=a.rows[i],cmd="changeStep31("+i+","
   return [i+1,r.start+' s','<b>'+esc(stepTitle31(s))+'</b><br><small>'+(s.kind==='goods'?t('一次使用','One use'):esc(item31(s.kind==='spell'?s.cast:s.move?.startsWith('Left')?s.left39.weapon:s.weapon))+' +'+(s.kind==='spell'?s.level:s.move?.startsWith('Left')?s.left39.up:s.up))+(r.invalid?' · '+t('需求不足','Requirements unmet'):'')+'</small>',n(s,i,'reps'),n(s,i,'gap'),stack32(i,s),r.hit??'—',r.stance??'—','<div class="edit31">'+(i?btn(t('上移','Up'),cmd+"'move',-1)"):'')+(i+1<arr.length?btn(t('下移','Down'),cmd+"'move',1)"):'')+action31('复制','Copy',cmd+"'duplicate')")+(draft31?action31('用所选动作替换','Replace with selection',cmd+"'replace')"):'')+action31('移除','Remove',cmd+"'remove')")+'</div>']
  }))
  if(a.limited||a.missing||a.noSt||a.estimate)html+='<p class="warn">'+t('存在需求不足、估算或缺失的结果。缺失的合计用横线标出。','Some results are estimates, missing or below requirements. Unknown totals use a dash.')+'</p>'
  html+='<details><summary>'+t('组合计时与伤害假设','Timing and damage assumptions')+'</summary><small>'+t('间隔指本次起手到下一次起手，含最后一步到下轮的间隔。按当前目标、加点、护符、灵药和增益重新计算，保留各步武器、握持、强化与攻击段。按每次起手时刻更新已建模的限时效果。','Intervals run between action starts, including the next cycle. Each step keeps its weapon, grip, upgrade and hits. Current target, stats and timed buffs are evaluated at each start.')+'</small><p><small>'+t('这是伤害试算，不保证动作能无缝衔接。假设所选段全中，主结果不计异常伤害、换装耗时或资源耗尽。已关联的阶段从下次起手切换，独立血条不继承溢出和架势，默认重置异常。直伤合计包含过量伤害，不模拟过场、锁血与复活时间。','Damage estimate only. No guaranteed combos. Assumes selected hits connect. Main totals exclude proc damage, swaps and resource limits. Mapped phases change on the next action. New bars reset stance and, by default, buildup. Damage includes overkill. No cutscene or revival timing.')+'</small></p></details>'
 }
 panel.innerHTML=html+(arr.length?timeline32(arr,e,a):'')+compare32(saved,e)
 const link=document.querySelector('.add31 button:last-child')
 if($('.timeline101'))$('.timeline101').textContent=t('连招时间轴','Sequence')+' ('+arr.length+')'
 if(link)link.textContent=t('查看组合','View sequence')+' ('+arr.length+')'
 saveFight()
}


function shared32(id){return B.rules34.shared.find(g=>g.includes(+id))}
function source32(e){
 const t=tx30,[code,x,rates,y]=e.source32
 return '<details data-native><summary>'+t('异常抗性与架势参数','Resistance and stance parameters')+'</summary><p>saRecoveryRate '+e.mechanics33[0]+' · '+t('单位待核','units pending')+'</p>'+table([t('状态','Status'),t('一周目首阈值','NG first'), 'ID','addPoint 1–5','addRate 1–5'],e.mechanics33[1].map((id,i)=>[t(elements[i+5],names33[i]),esc(e.res[i]||'—'),id,...[0,5].map(j=>B.res33[id]?.slice(j,j+5).map(round).join(' / ')||'—')]))+'</details><details data-native><summary>'+t('一周目实体生命 · 本机复算','NG entity HP · local calculation')+' '+y+'</summary><p>'+(code==='chara'?'CharaInitParam · 100':'NpcParam.hp')+' · '+x+rates.map(([id,m])=>' × '+Number(m.toPrecision(8))+' (#'+id+')').join('')+' → '+y+'</p><small>'+t('使用单精度结果截断。共享血条、周目、转阶段和实际扣血另算。','Single precision, truncated. Shared bars, NG scaling, transitions and damage are separate.')+'</small></details>'
}
function pick32(e){
 return '<div data-native>'+sel(tx30('切换敌人','Change target'),targets.filter(o=>!safe32||o.i===F.target||!o.n.includes('[Boss]')).map(o=>opt(o.i,tx30(o.z||o.n,o.n)+' · '+o.id+' '+o.place,F.target)).join(''),'F.target=+this.value;fight()').replace('<select ','<select id="target32" ')+'</div>'
}
function flag32(x,v,a){
 if(!v)return ''
 const product=a[0]?.[6]==null?null:Math.round(x.innate31*a[0][6]*1000)/1000
 return '<small>isValidTough_ProtSADmg = '+x.flag32+'</small>'+(v[0]==='match'?'':'<p>'+tx30('仅参数乘积','Parameter product only')+' '+(product??'—')+' · '+(v[0]==='branch'?tx30('标记为 0，Smithbox 注释称可能未使用。实际影响未证实，暂不认定加值。','Flag 0. Smithbox suggests it may be unused. Effect unverified.'):tx30('未列为已核加值','Excluded from verified values'))+'</p>')
}
function uncertain32(c,m){
 if(m?.hands39||m?.special41)return true
 const x=B.items[c.weapon],key=(c.two?'2h ':'1h ')+m[0]
 return !!(m.ammo||[33,57,61].includes(x.typ)||/待核|估算/.test(x.check29?.[key]||'')||x.moves28?.[key])
}
function gap32(){return '<label>'+tx30('到下一步起手（秒）','Next start (s)')+'<input type="number" min=".05" max="60" step=".05" value="'+draft31.gap+'" onchange="draft31.gap=F.nextGap32=Math.max(.05,Math.min(60,+this.value||1));saveFight()"></label>'}
function compare32(saved,e){
 const t=tx30
 if(!saved.length)return ''
 return '<details><summary>'+t('按当前目标对比已存组合','Compare saved sequences on current target')+'</summary>'+table([t('名称','Name'),t('直伤','Damage'),t('削韧','Stance'),'s','DPS',t('提示','Notes')],saved.map(o=>{
 const a=calculate31(o.steps,e)
 return [esc(o.name),a.missing?'—':a.hp,a.noSt?'—':a.st,a.elapsed,a.missing||!a.elapsed?'—':round(a.hp/a.elapsed),a.limited?t('需求不足','Requirements'):a.estimate?t('含估算','Estimate'):'—']
 }))+'</details>'
}
function phase32(e,remaining){
 if(!shared32(e.id)||remaining==null)return e
 const [i,j]=shared32(e.id),first=targets.find(t=>+t.id===i),scale=F.cycle>1&&first.ng?first.ng[0]*B.ng[F.cycle-2][0]:1
 const boundary=boundary34(e,first,scale)
 const part=+e.id===j||remaining<=boundary?2:1
 const t=part===1?first:targets.find(t=>+t.id===j)
 const def=F.cycle>1&&t.ng?t.ng[1]*B.ng[F.cycle-2][1]:1
 const scale2=F.cycle>1&&t.ng?t.ng[0]*B.ng[F.cycle-2][0]:1
 return {...t,...stage29(t,scale2),hp:remaining,bless:e.bless,part32:part,record35:t.id,d:t.d.map(v=>Math.round(v*def))}
}
function stack32(i,s){
 return '<select aria-label="'+tx30('连击档位','Stack tier')+'" onchange="changeStep31('+i+',&quot;stack32&quot;,this.value)">'+[-1,0,1,2,3].map(k=>opt(k,k<0?tx30('自动 / 配装','Auto / build'):k,s.stack32??-1)).join('')+'</select>'
}
function timerPanel32(){
 const t=tx30,items=[...b.armor,...b.tal,...b.mix,b.aura,b.body,b.coat].filter(Boolean)
 const out=items.map(id=>{
 const o=book[id],x=B.items[id],seconds=B.buffCatalog[id]?.duration??(['A8230','P680000','P2010000'].includes(id)?20:id==='P2020000'?60:o.effect?.effectEndurance||x?.duration)
 if(id==='P2010000'&&!b.rot||id==='P2020000'&&!b.madness)return ''
 if(!seconds||id==='A8230'&&!b.crit||id==='P680000'&&!b.blood)return ''
 const remain=round(seconds*(b.tal.includes('A3060')&&(o.spell||x?.enchant)?1.3:1)-b.time)
 return esc(item31(id))+' · '+(remain>0?remain+' s':t('已结束','Expired'))
 }).filter(Boolean)
 return out.length?'<p data-native>'+t('起手时限时效果剩余','Timed effects at start')+' · '+out.join(' / ')+'</p>':''
}


function fp33(s,time=+b.time||0){
 const cost=baseFP42(s)
 return cost==null?null:fpModel45(cost,s.kind,time,b,s.art33,s).rounded
}
function discount43(cost,kind,time=+b.time||0){
 return fpModel45(cost,kind,time).rounded


}
function baseFP42(s){
 if(staleWheel45(s))return null
 if(s.kind==='goods')return B.goods44[s.goods44].fp
 if(s.buff41&&s.art33===214&&s.branch33!==2)return null
 if(s.kind==='weapon'){const id=motion33(s)?.parry41;return id?(id===305?0:B.skills[id][1][0]):0}
 if(s.kind==='spell')return book[s.spell].spell[3]
 if(s.low33)return null
 const costs=B.skills[s.art33]?.[1]
 if(!costs)return null
 const i=s.branch33??(costs.filter(x=>x>=0).length===1?costs.findIndex(x=>x>=0):-1)
 return costs[i]>=0?costs[i]:null
}
function costTable37(skill){
 const t=tx30,ids=[...new Set(skill[2].map(z=>z[0]))],rates=new Set(ids.map(id=>B.costs[id]))
 if(!ids.length)return '<p data-native>'+t('未匹配行为段，精力未知，不能按零处理。','No matching behavior. Stamina unknown, not zero.')+'</p>'
 return '<details data-native><summary>'+t('本机行为精力 · ','Local behavior stamina · ')+[...rates].join(' / ')+t('（实际扣费待核）',' (actual cost pending)')+'</summary>'+t('相同精力消耗按一次估算。若本步包含多种成本，可单选一个行为试算，FP 分支单独选择。','Equal stamina costs counted once. Choose one behavior for mixed steps. FP is independent.')+table([t('行为编号','Behavior ID'),t('精力','Stamina')],ids.map(id=>[id,B.costs[id]??'—']))+'</details>'
}
function choose33(s){
 if(!s?.parts)return ''
 const t=tx30,c=B.skills[s.art33]?.[1]||[]
 if(s.low33)return '<small>'+t('FP 不足分支，实际扣费待核','Low FP branch · cost pending')+'</small>'
 const labels42=[...new Set(s.parts.map(([z])=>B.stageLabels[z[1]]?.[0]?.match(/\b[RL][12]\b/)?.[0]))]
 const input42=labels42.length===1?['L2','R1','R2','L1'].indexOf(labels42[0]):-1
 const k=s.buff41&&s.art33===214?2:c[input42]>=0?input42:c.filter(x=>x>=0).length===1?c.findIndex(x=>x>=0):-1
 s.branch33=k
 const ids=[...new Set(s.parts.map(([z])=>z[0]))].filter(id=>Number.isFinite(B.costs[id]))
 const pick=new Set(ids.map(id=>B.costs[id])).size>1?sel(t('精力试算 · 选择一次行为','Stamina estimate · one behavior'),opt(-1,t('待核，不计入','Unknown, excluded'),-1)+ids.map(id=>opt(id,'#'+id+' · '+B.costs[id],-1)).join(''),'draft31.cost37=+this.value<0?null:+this.value'):''
 return ((b.tal.includes('A6020')||b.armor.includes('P1900000')||b.mix.includes('G11025'))?'<small>'+t('按起手时点应用 FP 减耗，合并倍率后向上取整试算，叠加顺序待核。','FP modifiers use action start. Stacking and rounding provisional.')+'</small>':'')+pick+sel(t('本步消耗分支','Cost per input'),opt(-1,t('待核','Unknown'),k)+c.map((x,i)=>x<0?'':opt(i,['L2','R1','R2','L1'][i]+' · '+(fpModel45(x,s.kind,+b.time||0,b,s.art33).rounded)+' FP',k)).join(''),'draft31.branch33=+this.value')
}
function motion33(s){
 if(s.kind!=='weapon'||s.ammo)return null
 return partial42(available(s).find(m=>m[0]===s.move)??(s.leftTwo42==null?extras41(s).find(m=>m[0]===s.move):null),s.omit42)
}
function sp33(s,m){
 if(s.kind==='goods'&&s.goods44==='G2001710')return spear49(s).sp
 if(staleWheel45(s))return null
 if(s.art33===801)return s.low33?18:12
 if(s.kind==='spell')return s.charged&&B.items[s.spell].charge25||book[s.spell].spell[4]
 if(s.parts){
 const ids=[...new Set(s.parts.map(([z])=>z[0]))]
 if(s.cost37!=null&&ids.includes(s.cost37))return B.costs[s.cost37]??null
 const costs=new Set(ids.map(id=>B.costs[id]));return costs.size===1?[...costs][0]??null:null
 }
 return m?.[5]??null
}
const names33=['Poison','Rot','Blood loss','Frost','Sleep','Madness','Death']
function limit33(e,k,count){
 const scale=resist43(e,k);if(scale==null)return null
 const raw=Number(String(e.res[k]).replaceAll(',',''))
 const first=F.cycle>1&&e.ng?Math.floor(Math.floor(raw*e.res43[k+1]+1e-7)*cycle43()[1+k]+1e-7):Math.floor(raw)
 if(!(first>0))return null
 if(!count)return first
 if(e.chara)return null
 count=Math.min(5,count)
 const row=B.res33[e.mechanics33[1][k]]
 return count<=5&&row&&row[count+4]===1?first+row[count-1]:null
}
function calculate31(arr,e){
 const t=tx30
 let frostBonus=0;const coats41={},groups41={};let mercyEnd41=-1
 let oilBonus=0,oilUntil=0,oilRate=1,bars45=1;const entries45=[]
 let elapsed=0,hp=0,st=0,missing=false,noSt=false,limited=false,estimate=false,chain=0,prev=null,last=null,gauge=0,breaks=0,fp=0,sp=0,partialFP=false,partialSP=false
 let smileEnd49=0,eternalWake49=null
 let active=e,remaining=e.hp,points=0,previousPhase=0,current=e;const until=[0,0,0]
 const autoChain=F.autoChain34??!F.hits33
 const stat=names33.map(()=>({n:0,v:0})),log=[],built43=names33.map(()=>0),procs=[]
 // Resolve delayed cloud contacts before the next action, and drain the final tail.
 const queue50=[],trace50=[]
 let startSmile50=-Infinity
 function expire50(now){
  if(eternalWake49!=null&&now>=eternalWake49&&Number.isFinite(eternalWake49)){
   trace50.push([eternalWake49,t('假设保护期结束，清空模拟睡眠量表。实际苏醒待核。','Modeled protection ended. Sleep gauge reset. Actual waking unknown.')])
   eternalWake49=null
   stat[4].v=0;delete stat[4].sleep48;delete stat[4].at
  }
 }
 function contact50(x){
  const {k,at,amount,eternal50,phase,id,max,step,rep,hit}=x,u=stat[k]
  expire50(at)
  if(k===4&&eternalWake49!=null||u.lock43>at)return
  const speed=decay50(k)
  u.v=Math.max(0,u.v-speed*Math.max(0,at-(u.tick??at)));u.tick=at
  if(!u.v)delete u.sleep48
  if(k===4)u.sleep48=(u.sleep48||0)|(eternal50?2:1)
  u.at=at
  const limit=limit33(phase,k,u.n)
  if(!limit){if(hit===1)trace50.push([at,phase.res[k]==='Immune'?t('免疫，未累积','Immune, no buildup'):t('阈值待核，仅列原始累积','Unknown threshold, gross only')]);return}
  u.v+=amount
  if(u.v+1e-7<limit)return
  const name=k===4?sleep48(u):t('中毒','Poison')
  const msg=name+' #'+(u.n+1)+' ≥ '+round(limit)
  if(k===4){
   if(b.tal.includes('A8160')&&F.farSleep49===false){
    startSmile50=at;smileEnd49=round(at+B.smile49.seconds)
    trace50.push([at,t('托莉娜的微笑 ×1.2 至 ','St. Trina’s Smile ×1.2 until ')+smileEnd49+' s'])
   }
   if(F.wake49&&eternal50&&boss50(phase))eternalWake49=Infinity
  }else{
   const event=assignProc43(phase,k,id,max,at)
   if(event){Object.assign(event,{step,rep,hit});procs.push(event);u.lock43=event.end}
  }
  trace50.push([at,msg])
  const origin=log.findLast(r=>r[0]===step&&r[1]===x.start)
  if(origin)origin[8]+=' · '+at+' s '+esc(msg)
  else x.notes.push(at+' s '+msg)
  u.n++;u.v=0
 }
 function drain50(now){
  while(queue50.length&&queue50[0].at<=now+1e-7)contact50(queue50.shift())
  expire50(now)
 }

 const rows=arr.map((s,i)=>{
  const start=elapsed,raw41=motion33(s),m=raw41?.parry41?null:raw41||skillMotion42(s),p=sp33(s,m)

  if(p==null)partialSP=true;else sp+=p*s.reps
  let hit=0,stance=0,bad=false,invalid=false,partial=false
  for(let n=0;n<s.reps;n++){
   const f=fp33(s,(+b.time||0)+elapsed);if(f==null)partialFP=true;else fp+=f
   const notes=[]
   const cost45=baseFP42(s)
   if(cost45!=null){const z=fpModel45(cost45,s.kind,(+b.time||0)+elapsed,b,s.art33,s);if(z.raw!==z.rounded)notes.push('FP '+cost45+' → '+z.raw+' ≈ '+z.rounded+t(' 向上取整估算',' ceiling estimate'))}
   if(s.art33===1002&&b.mix.includes('G11025')&&(+b.time||0)+elapsed<B.fp43[1])notes.push(t('火焰舌柱按不免耗估算','Tongues of Fire assumed not free'))
   if(staleWheel45(s))notes.push(wheelHint47(s));else if(s.low33)notes.push(t('FP 不足，实际扣费未知','Low FP, cost unknown'))
   if(s.art33===103&&s.parts?.some(([z])=>z[0]===301811901))notes.push(t('旧版误配龙戟专属段，请重选','Old Dragon Halberd hit, reselect'))
   if(s.parts)notes.push(s.cost37!=null?t('精力行为试算 #','Stamina assumption #')+s.cost37:p==null?t('异耗或缺行为，精力未计','Mixed or missing stamina, excluded'):t('同耗按一次试算','Equal cost counted once'))
   drain50(elapsed)
   if(!missing&&remaining<=threshold34(active)&&F.autoBars34!==false){
    const after=next34(active)
    if(after){
     active=after;remaining=after.hp;last=null;gauge=0
     delete groups41.mist;delete groups41.debuff;bars45++
     if(F.carry46)notes.push(t('实验沿用异常与油膜','Experimental status and oil carry'))
     else{
      for(const ev of procs)ev.end=Math.min(ev.end,elapsed)
     queue50.length=0;eternalWake49=null;      stat.forEach(u=>{delete u.sleep48;delete u.lock43;u.n=0;u.v=0;delete u.at});oilUntil=0
      notes.push(t('独立血条默认重置异常和油膜','Independent bar resets status and oil by default'))
     }
     notes.push(t('新血条 ','New bar ')+(EN30?after.n:after.z)+' '+remaining)
    }
   }
   const phase=current=phase32(active,missing?null:remaining)
   if(remaining===0)notes.push(t('血条已空，仅算理论输出','Empty HP bar, theoretical damage only'));if(phase.part32)notes.push(t('阶段 ','Phase ')+phase.part32)
   if(phase.part32===2&&previousPhase===1&&shared32(active.id)){
    if(F.resetShared47){
     for(const ev of procs)ev.end=Math.min(ev.end,elapsed)
     queue50.length=0;eternalWake49=null;     stat.forEach(u=>{delete u.sleep48;delete u.lock43;u.n=0;u.v=0;delete u.at});oilUntil=0
     notes.push(t('共享血条换阶段，按选择重置异常和油膜','Shared phase reset by choice'))
    }else notes.push(t('共享血条默认沿用异常和油膜','Shared phase retains status and oil by default'))
   }
   if(phase.part32!==previousPhase&&previousPhase){last=null;gauge=0;notes.push(t('切换时架势按重置估算','Stance reset assumed'))}
   previousPhase=phase.part32||0
   if(prev!=null&&F.reset33>0&&elapsed-prev>=F.reset33)chain=0
   const before=prev==null?0:drain34(points,elapsed-prev)
   const autoTier=prev==null?(b.stack||0):until.reduce((level,end,j)=>elapsed+1e-8<end?j+1:level,0)
   const tier=s.stack32>=0?s.stack32:autoChain?autoTier:F.hits33>=1?Math.min(3,Math.floor(chain/Math.floor(F.hits33))):b.stack||0
   const compare=!!(raw41&&m&&autoChain&&F.multi36&&!(s.stack32>=0))
   let factors36
   if(m&&!m.goods44&&autoChain){
    const time=(+b.time||0)+elapsed
    const result=segments36(m,before,until,elapsed,time,compare,prev==null?b.stack:0,s.gap,F.frames37,compare&&F.cross38===true,[...b.tal,...b.mix])
    if(result.award){
     points=result.points;prev=elapsed+result.offset
     if(result.overlap)notes.push(t('帧窗重叠，本步连击按同时命中估算','Overlapping windows, simultaneous chain estimate'))
     if(result.offset)notes.push(t('段间计时至 +','Segment timing to +')+round(result.offset)+'s')
     if(new Set(m[6][1].map(z=>z[0])).size<m[6][1].length)notes.push(t('同编号不同帧窗，假定全中','Same ID in separate windows, all assumed to hit'))
     notes.push(t('连击点 ','Chain ')+points+' (+'+result.award+')')
     if(result.count)notes.push(t('第四档触发 ','Tier 4 events ')+result.count)
    }else notes.push(t('未匹配连击点','No point event'))
    if(compare){
     factors36=result.factors
     notes.push(t('分段试算（按动作列表顺序）','By listed segment')+' ×'+factors36.map(x=>+x.toFixed(5)).join(' / ×'))
    }
    if(m[6][1].some((z,j)=>(B.point36[z[0]]??B.point39[z[0]])!==m.at(-1)[j]))notes.push(rates36(m,F.point37))
   }else if(m&&!m.goods44)prev=elapsed
   const side=s.side41==='L'?'L':'R'
   function active41(h,g){
    const rec=coats41[h]
    if(!rec)return {}
    if(!g||rec.key!==[g.weapon,g.aff,g.ash,g.up].join('/')){if(elapsed<rec.end)notes.push(t('武器、战灰或强化变更，原增益不继承','Weapon, ash or upgrade changed. Buff cleared.'));delete coats41[h];return {}}
    const u=B.buffs41[rec.id],live=elapsed<rec.end
    if(live)notes.push(h+' '+artName41(g)+' '+round(rec.end-elapsed)+'s')
    else if(!rec.reported){notes.push(h+t(' 附魔到期',' coating expired'));rec.reported=true}
    const rule=B.inherit45[rec.id]?.[s.kind]
    if(live&&rule?.pending)notes.push(t('该战技强化继承未确认，暂不应用或消耗','Skill inheritance unknown, no application or consumption'))
    return {over41:true,buffData41:live&&(!u.once||rule?.apply&&raw41&&m)?u:null}
   }
   const effects41={...active41(side,s),other41:active41(side==='R'?'L':'R',s.left39),mercy41:elapsed<mercyEnd41}
   if(b.tal.includes('A8160')&&elapsed>=startSmile50&&elapsed<smileEnd49){
    effects41.nearSleep49=true
    notes.push(t('托莉娜的微笑 ×1.2 · 剩余 ','St. Trina’s Smile ×1.2 · remaining ')+round(smileEnd49-elapsed)+' s')
   }
   if(s.move?.includes('Hit 1 only'))notes.push(t('仅计第一段，第二段缺参数','First hit only. Missing second attack record.'))
   for(const [key,rec]of Object.entries(groups41)){
    if(rec.end<=elapsed){delete groups41[key];continue}
    const u=B.buffs41[rec.id]
    if(key==='debuff')effects41.magic41=u.magic
    else if(key==='oath')effects41.oath41=u.stats
    else{
     if(key==='shield'&&((rec.side===side?s.weapon:s.left39?.weapon)!==rec.weapon||s.two||m?.two41)){delete groups41[key];continue}
     effects41.auraPost41=(effects41.auraPost41||1)*u.post
     if(key==='aura'){effects41.aura='';effects41.holy41=u.holy}
    }
    notes.push(B.skills[rec.id][0]+' '+round(rec.end-elapsed)+'s')
   }
   const v=roll31({...s,effects41,factors36,stack32:compare?0:tier},phase,(+b.time||0)+elapsed)
   if(eternalWake49!=null){
    if(eternalWake49===Infinity&&v?.[0]>0){
     eternalWake49=round(elapsed+5)
     trace50.push([elapsed,t('首次直伤，假设保护期至 ','First direct hit. Assumed protection until ')+eternalWake49+' s'])
    }
    if(Number.isFinite(eternalWake49))notes.push(t('假设保护期至 ','Protection scenario until ')+eternalWake49+' s')
    if(m?.crit41)notes.push(t('永眠不提供处决资格。此步仅假设另有处决条件。','Sleep does not establish eligibility. Separate critical opening assumed.'))
   }







   const hits45=v?.[7]||[[v?.[0]||0,0]]
   function contact45(seg){
    const [direct,fire]=hits45[seg]||[0,0]
    let add=0
    if(fire>0&&stat[3].lock43>elapsed){delete stat[3].lock43;notes.push(t('火伤解冻，命中段 ','Fire thaw, hit ')+(seg+1))}
    else if(stat[3].lock43>elapsed&&direct>0){
     add=Math.floor(direct*(B.frost44[0]-1)+1e-7);frostBonus+=add
     if(F.proc43&&add)notes.push(t('冻伤易伤 +','Frost bonus +')+add)
    }
    if(fire>0&&oilUntil>elapsed){
     const bonus=Math.floor(fire*(oilRate-1)+1e-7);oilBonus+=bonus;add+=bonus;oilUntil=0
     if(F.proc43)notes.push(t('油膜火伤 +','Oil bonus +')+bonus)
    }
    entries45.push([elapsed,direct,add,i+1,n+1,seg+1])
   }
   if(s.kind==='goods'&&v?.[8]){
    const [rate,duration]=B.oil45[v[8]]
    oilRate=rate;oilUntil=elapsed+duration;notes.push(t('油膜生效 ','Oiled ')+duration+'s')
   }



   if(s.buff41&&s.kind==='skill'&&art41(s)===s.art33&&B.buffs41[s.art33]&&!s.low33){
    const u=B.buffs41[s.art33]
    if(u.group)groups41[u.group]={weapon:s.weapon,side,id:s.art33,end:elapsed+u.duration}
    else coats41[side]={id:s.art33,key:[s.weapon,s.aff,s.ash,s.up].join('/'),end:elapsed+u.duration}
    notes.push(side+t(' 附魔生效 ',' coated ')+u.duration+'s')
   }
   if(raw41&&m)for(const h of m.hands39?[...new Set(m.hands39)]:[m.left41?'L':'R']){
    const rec=coats41[h]
    if(rec&&elapsed<rec.end&&B.inherit45[rec.id]?.[s.kind]?.consume){rec.end=elapsed;rec.reported=true;notes.push(h+' · '+onceText46())}
   }
   if(m?.crit41&&b.tal.includes('A8230')){mercyEnd41=elapsed+20;notes.push(t('介错刀 20 秒','Blade of Mercy 20s'))}
   if(m?.fallback41)notes.push(t('蹲击按翻滚攻击试算','Crouch proxy'))
   if(s.state41==='stagger'&&!m?.crit41)notes.push(t('硬直假设 ×','Stagger assumption ×')+target41({},s).factor41)
   if(s.utility41)notes.push(t('仅记录动作与消耗，防御和位移效果未计','Action and cost only. Defense and movement excluded'))
   if(raw41?.parry41)notes.push(t('弹反成功条件待核','Parry eligibility unknown'))
   if(v?.[0]==null)missing=bad=true;else {hit+=v[0];remaining=Math.max(0,remaining-v[0])}
   if(v?.[1]==null)noSt=partial=true
   else{
    stance+=v[1]
    if(v[1]>0&&s.state41!=='stagger'){
     if(last!=null&&phase.delay>0&&elapsed-last>=phase.delay){
      const speed=(F.autoStance34??!F.regen33)?(phase.auto34?13:0):(+F.regen33||0)
      if(speed>0){const old=gauge;gauge=Math.max(0,gauge-speed*(elapsed-last-phase.delay));notes.push(((F.autoStance34??!F.regen33)?t('未实测 13/s · ','Untested 13/s · '):'')+t('架势恢复 ','Recovered ')+round(old-gauge))}
      else notes.push(t('未扣回架势','No stance recovery applied'))
     }
     gauge+=v[1];last=elapsed
     if(phase.poise>0&&gauge>=phase.poise){breaks++;gauge=0;notes.push(t('理论失衡','Stance threshold'))}
    }
   }
   if(v?.[2]){limited=invalid=true;notes.push(t('需求不足','Requirements unmet'))}
   if(v?.[3]){estimate=true;notes.push(t('含估算','Estimate'))}
   for(const msg of v?.[4]?.warnings||[])if(msg.includes('已结束'))notes.push(EN30?'Buff expired':msg)
   for(const [k,u] of stat.entries()){
    const speed=(F.autoDecay34??!F.decay33)?B.rules34.decay[k]:(+F.decay33||0)
    u.v=Math.max(0,u.v-speed*(elapsed-(u.tick??elapsed)));u.tick=elapsed;if(k===4&&!u.v&&eternalWake49==null)delete u.sleep48
   }
   if(!m)hits45.forEach((_,j)=>contact45(j))
   if(s.kind==='goods')notes.push(t('投掷不计武器连击档','Throw excludes weapon chain tiers'));else if(m&&!raw41)notes.push(t('按本机命中参数试算连击及已识别异常，独立弹道不继承武器异常','Local buildup and chain estimate. Projectiles exclude weapon buildup'));if(!m&&s.kind!=='goods')notes.push(t('本步不计连击点与异常','No point or status credit'));if(m){
    if(!m.goods44)chain+=m[1].length
    const rates=statusRates37(m,F.point37)
    if(Array.isArray(rates)&&rates.every(Number.isFinite)&&rates.length===m[1].length){
     for(const [seg,rate] of rates.entries()){
      contact45(seg)
      for(const [k,u] of stat.entries()){
       const power=v?.[4]?.data?.[k+5]||0


       const track=m.tracking42?.[seg]
       const amount39=track?(track[2]?power:0):(v[5]?.[seg].data[k+5]??power)
       const source=m.sources46?.[seg]||source43(track)
       const fixed42=source?.[0][k]||0
       if(!(amount39>0||fixed42>0))continue
       const added=amount39*rate/100+fixed42
       built43[k]+=added
       if(k===4||k===0&&s.kind==='goods'&&s.goods44==='G3580'){
        const side=m.hands39?.[seg]==='L'||m.left41?s.left39:s
        const eternal50=s.kind==='goods'?eternal(s.goods44):s.kind==='spell'?eternal(s.spell):eternal(side?.weapon)||eternal(side?.coat)
        const node=m.goods44&&B.goods44[s.goods44].graph[track?.[3]]
        const offset=node?.isEndlessHit?seg-m.tracking42.findIndex(x=>x[3]===track[3]):0
        const at=round(elapsed+(offset?offset*node.dmgHitRecordLifeTime:0))
        const x={at,start:elapsed,amount:added,k,phase,eternal50,max:active.maximum||active.hp,step:i+1,rep:n+1,hit:seg+1,id:source?.[1][k],notes}
        if(at>elapsed)queue50.push(x);else contact50(x)
        continue
       }
       if(u.lock43>elapsed)continue
       u.at=elapsed
       const limit=limit33(phase,k,u.n)




       if(!limit){notes.push((k===4?sleep48(u):t(elements[k+5],names33[k]))+(phase.res[k]==='Immune'?t(' · 免疫，原始值 ',' · immune, raw '):t(' · 阈值待核，原始值 ',' · unknown threshold, raw '))+round(added));continue}
       u.v+=added
       if(u.v>=limit){
        if(k<4){
         const g=m.hands39?.[seg]==='L'||m.left41?s.left39:s
         const id=source?.[1][k]||!m.goods44&&B.weaponProc43[g.weapon]?.[Math.max(0,g.aff)]?.[k]
         const event=assignProc43(phase,k,id,active.maximum||active.hp,elapsed)
         if(event){event.step=i+1;event.rep=n+1;event.hit=seg+1;procs.push(event);if(k!==2)u.lock43=event.end;if(F.proc43)notes.push('#'+id+' ×'+event.rate)}
         else notes.push(t('异常伤害未计','Unknown proc damage'))
        }





        u.n++;u.v=0;notes.push((k===4?sleep48(u):t(elements[k+5],names33[k]))+' #'+u.n+' ≥ '+round(limit))}
      }
     }
    }else {hits45.forEach((_,j)=>contact45(j));notes.push(t('异常未计','Buildup excluded'))}
   }
   if(queue50.length)queue50.sort((a,b)=>a.at-b.at)
   log.push([i+1,elapsed,esc(stepTitle31(s)),tier,f??t('待核','Unknown'),p??'—',round(gauge),missing?'—':remaining,esc([...new Set(notes)].join(' · '))])
   elapsed=round(elapsed+s.gap)
  }
  hp+=hit;st+=stance
  return {start,hit:bad?null:hit,stance:partial?null:round(stance),invalid}
 })
 const tail50=queue50.at(-1)?.at
 if(tail50!=null)drain50(tail50)
 procs.sort((a,b)=>a.at-b.at)
 const proc43=procTotals43(procs,Math.max(elapsed,tail50??0))
 const ledger=bars45===1&&!missing?ledger45(e.hp,entries45,procs,Math.max(elapsed,tail50??0)):null
 return {trace50,bars45,ledger45:ledger,oilBonus,frostBonus,built43,proc43,active:missing?current:{...current,hp:remaining},remaining,rows,hp,st:round(st),elapsed,missing,noSt,limited,estimate,stat,log,breaks,fp,sp,partialFP,partialSP}
}
function timeline32(arr,e,a){
 e=a.active
 const t=tx30,r=compute(b),meter=(v,max,partial)=>(partial?'≥ ':'')+round(v)+' / '+max+(v>max?' ⚠':'')
 return summary43(a)+'<h3>'+t('组合时间轴 · 参数估算','Timeline · parameter estimate')+'</h3><p class="gold">'+t('最后结算记录 ','Last resolved record ')+esc(e.record35||e.id)+' · '+t('异常衰减 ','Decay ')+((F.autoDecay34??!F.decay33)?5:+F.decay33||0)+'/s · '+t('架势恢复 ','Stance regen ')+((F.autoStance34??!F.regen33)?e.auto34?t('未实测 ≈13','Untested ≈13'):t('待核','pending'):+F.regen33||0)+'/s · '+t('连击 ','Chains ')+((F.autoChain34??!F.hits33)?t('按点数','points'):t('手动','manual'))+'</p>'+options34(e)+'<p>FP '+(a.partialFP?(a.fp?t('已知 ','Known ')+a.fp+t('，另有未知消耗',' plus unknown cost'):t('消耗待核','Unknown cost'))+' / '+r.fp:meter(a.fp,r.fp,false))+'　'+t('精力','Stamina')+' '+meter(a.sp,r.sp,a.partialSP)+'　'+t('理论失衡','Stance breaks')+' '+(a.noSt||!e.poise?'—':a.breaks)+'</p><div class="track32">'+arr.map((s,i)=>'<span style="flex:'+s.reps*s.gap+'">'+(i+1)+'</span>').join('')+'</div>'+
 table(['#','s',t('动作','Move'),t('起手最高档','Starting tier'),'FP',t('精力','Stamina'),t('架势累积','Stance'), 'HP',t('提示','Notes')],a.log)+
 '<small>'+t('单次输入按一次计费，多弹命中不重复扣费。派生起手需分步添加。同耗按一次试算，异耗或未知分支显示 —，≥ 仅为已知下限。已计部分 FP 减耗，未计资源恢复。','One input per action, not per projectile. Add openers separately. Conflicting or unknown costs show —. ≥ is a lower bound. Partial FP discounts. No resource regeneration.')+'</small><p>'+
 a.stat.map((u,k)=>u.at==null?'':(k===4?sleep48(u):t(elements[k+5],names33[k]))+' × '+u.n+' · '+(limit33(a.active,k,u.n)==null?t('原始累积 ','raw buildup ')+round(a.built43[k]):round(u.v)+' / '+limit33(a.active,k,u.n))).filter(Boolean).join('　')+'</p><small>'+
 t('按本机攻击与弹道试算，人物型仅首阈值，缺记录停算。架势达到阈值后清零。','Local attack and projectile estimates. Character records stop after one threshold. Stance resets on break.')+'</small>'+
 '<details><summary>'+t('对照记录与模型边界','Comparison and limits')+'</summary><p>'+t('未实测。输入自己记录的同条件直伤查看偏差。敌方招式削韧和自身剩余强韧未匹配，无法判定一定抗打断。','Not playtested. Enter observed damage under identical conditions. Incoming poise damage and remaining poise are unknown.')+'</p>'+(a.missing?'':'<label>'+t('记录直伤','Observed damage')+'<input type="number" min="0" oninput="this.nextElementSibling.textContent=this.value?('+a.hp+'-Number(this.value)):String()"><b></b></label>'+t('差值为试算减记录','Difference = estimate minus observed'))+'</details>'
}

function bars34(e){
 return B.rules34.bars.find(g=>g.includes(+e.id))
}
function threshold34(e){
 if(+e.id===21200056)return 1
 if(+e.id===47100038)return Math.floor(e.hp*.01)
 return 0
}
function next34(e){
 const g=bars34(e),index=g?.indexOf(+e.id)
 if(!g||index+1>=g.length)return null
 const t=targets.find(v=>+v.id===g[index+1])
 const ng=F.cycle>1?t.ng:null,c=B.ng[F.cycle-2]
 if(F.cycle>1&&!ng)return null
 const scale=ng?ng[0]*c[0]:1
 return {...t,bless:e.bless,d:t.d.map(v=>ng?Math.round(v*ng[1]*c[1]):v),...(t.phase29?stage29(t,scale):{hp:Math.floor(t.hp*scale)})}
}
function boundary34(e,first,scale){
 return e.boundary34?Math.floor(e.maximum*e.boundary34):e.maximum-Math.floor(first.hp*scale)+(+first.id===47200070?1:0)
}
function stackTier34(points){return points>=45?3:points>=30?2:points>=17?1:0}
function drain34(points,dt){
 while(points>0){
  const tick=[.5,1,.7,.4][stackTier34(points)]
  if(dt+1e-7<tick)break
  dt-=tick;points--
 }
 return points
}
function options34(e){
 const t=tx30
 const choice=(key,z,en,value)=>'<label>'+t(z,en)+'<input type="checkbox" '+((F[key]??value)?'checked':'')+' onchange="F.'+key+'=this.checked;render31()"></label>'
 const num=(k,z,en)=>'<label>'+t(z,en)+'<input type="number" min="0" max="9999" step="any" value="'+(+F[k]||0)+'" onchange="F.'+k+'=Math.min(9999,Math.max(0,+this.value||0));render31()"></label>'
 const group=bars34(e)
 const model=!(F.autoChain34??!F.hits33)?t('手动档位','Manual tiers'):F.multi36?t('近战叠乘与第四档当击均为争议试算，可能高估或低估。其他动作仍取最高档。','Stacking and instant tier 4 are unverified and may over- or underestimate. Other actions use highest tier.'):t('默认仅取最高档，不加第四档，可能低估。','Highest tier only, excludes tier 4 and may underestimate.')
 return (F.point37?'<p data-native class="gold">'+t('实验 · 异常累计按 byPoint 替代常规列，不重复相乘','Experimental · byPoint replaces the normal rate')+'</p>':'')+'<details><summary>'+t('架势与连击规则','Stance and combo rules')+'</summary>'+limits36(e)+'<p class="gold" data-native>'+model+(F.multi36&&(F.autoChain34??!F.hits33)?(F.cross38?t(' · 跳至60补第三档',' · Grant skipped tier 3'):t(' · 跳至60不补第三档',' · Skip tier 3 on jump')):'')+(F.frames37&&!F.multi36?t(' · 帧差仅计时与衰减',' · Frame timing and decay only'):'')+'</p></details><details data-native '+(F.settings33?'open':'')+' ontoggle="F.settings33=this.open"><summary>'+t('自动计算与手动调整','Automatic rules and overrides')+'</summary>'+
 choice('autoDecay34','异常自然恢复估算 · 5 点/秒','Estimated decay · 5/s',!F.decay33)+((F.autoDecay34??!F.decay33)?'':num('decay33','手动衰减 / 秒','Manual decay / s'))+
 choice('autoStance34','架势恢复 · '+(e.auto34?'延迟后按 13 点/秒估算，未实测':'速率待核，暂不扣减'),'Stance recovery · '+(e.auto34?'estimate 13/s after delay':'unknown, excluded'),!F.regen33)+((F.autoStance34??!F.regen33)?'':num('regen33','手动恢复 / 秒','Manual recovery / s'))+
 choice('autoChain34','按本机攻击点数计算连击','Successive attacks by local points',!F.hits33)+((F.autoChain34??!F.hits33)?'':num('hits33','每档命中数，0 随配装','Hits per tier, 0 uses build')+num('reset33','清零间隔，0 关闭','Reset gap, 0 off'))+
 coverage43()+
 choice('point37','异常试算 · 用 byPoint 替代常规列（作用待核）','Experimental buildup · substitute byPoint',false)+
 choice('frames37','连击按段间帧差试算（30 帧/秒）','Estimate chain timing from relative frames (30 fps)',false)+
 '<small data-native>'+t('帧差单开只调整连击计时与衰减。要按段改变当次伤害，需同时开启叠乘。','Frame timing alone adjusts chain timers and decay. Enable stacking for per-segment damage.')+'</small>'+
 choice('multi36','近战多档叠乘试算（需自动连击）','Experimental melee stacking (auto chains only)',false)+
 (F.multi36?choice('cross38','额外假设 · 从不足 45 直达 60 时补第三档（有争议）','Disputed · grant tier 3 when jumping from below 45 to 60',false):'')+
 '<small>'+t('17 / 30 / 45 点各计时 1.5 秒，只刷新落入的档位（10→30 不开首档，低于45直达60时默认不补第三档）。试算时已有档位相乘，达到或保持 60 点的得分段另乘第四档。各段按起始帧排序，默认同时计时。开启帧差后以首段为零点，跨度达到动作间隔时退回同时计时。相同编号和帧窗只计一次，其他帧窗假定全中。手动档位优先。','17 / 30 / 45 points refresh only the reached tier for 1.5 s. Experiment multiplies active tiers and adds tier 4 on each scoring segment reaching or holding 60. 10→30 skips tier 1. Jumping to 60 skips tier 3 by default. Default simultaneous. Frame mode uses first contact as zero, falling back to simultaneous if span reaches input gap. Identical ID and window counted once, all other windows assumed to hit. Manual tiers override.')+'</small>'+
 (group?choice('autoBars34','血条耗尽后进入下一形态','Advance to next health bar',true)+'<small>'+group.map(id=>esc(targets.find(v=>+v.id===id)[EN30?'n':'z'])).join(' → ')+'</small>':'')+'</details>'
}
function badge34(e){
 const t=tx30,group=bars34(e)
 let msg=e.part32?t('共享血条 · 自动切换','Shared HP · automatic'):group?t('独立或重置血条 · 组合内按顺序推算','Sequential HP bars · sequence estimate'):t('未映射自动转阶段规则','No transition rule mapped')
 if([20300124,20310024,21900078,22000078].includes(+e.id))msg=t('未核到事件触发阈值，请手动选择下一形态','No verified transition threshold. Select the next form manually.')
 if(+e.id===20300024)msg=t('屏障减伤 100%，请手动选择无屏障形态','100% barrier negation. Select the unshielded record manually.')
 if(/^52300[0-5]96$/.test(e.id))msg=t('幽影树化身 · 手动切换。仅处决条件满足时选择下一阶段 70% 试算','Avatar · manual phases. Use 70% next HP only when the critical condition applies.')
 if(+e.id===47100038)msg+=t(' · 事件 16002811 检查剩余 1%',' · Event 16002811 checks 1% remaining')
 if(+e.id===47200070)msg+=t(' · 事件 11052811 检查一阶段剩余 1 HP',' · Event 11052811 checks 1 HP on the first entity')
 if(e.chara)msg+=t(' · 人物型仅首阈值',' · Humanoid first threshold only')
 if(e.boundary34)msg+=' ≤ '+round(e.boundary34*100)+'%'
 return '<p data-native class="gold">'+msg+'</p><details data-native><summary>'+t('自动计算依据与待核项','Automatic rules and open questions')+'</summary><p>'+t('本机 PlayerCommonParam 的七种敌方恢复字段均为 5 点/秒。对可识别的命中计算，首次命中后按时间连续扣减，起始延迟和异常锁定待核。','Local PlayerCommonParam specifies 5/s for all seven enemy status meters. For identified hits. Continuous decay is assumed. Onset delay and lockouts remain unknown.')+'</p><p>'+(EN30?'279 excluded from automatic stance recovery (263 missing delay or threshold, 14 with rate 0, 2 with rate 99). ':'')+t('架势延迟核对本机 superArmorRecoverCorrection。279 条不自动恢复，其中 263 条缺延迟或上限、14 条速率为 0、2 条为特殊值 99。13 点/秒为外部估算，仅对 saRecoveryRate 为 0.29 且延迟与常驻倍率检查通过者启用。非引擎实测。','Delay checked against local superArmorRecoverCorrection. Community rate of 13/s used only for matching delays with saRecoveryRate 0.29 and no special recovery multiplier. Not playtested.')+'</p><p>'+t('连击读取攻击段效果的 accumuVal，未匹配的段不加点。战技、法术、投射物及多段实际接触顺序未核。转阶段在下次起手更新，不含过场、破盾或处决。','Chains use accumuVal on mapped melee attacks. Spells, projectiles, skill points and actual contact order remain unverified. Phases update next action, without cutscenes, barrier breaks or criticals.')+'</p><a target="_blank" rel="noopener" href="https://eldenring.wiki.gg/wiki/Stance">Stance ↗</a> · <a target="_blank" rel="noopener" href="https://eldenring.wiki.gg/wiki/Winged_Sword_Insignia">Winged Sword Insignia ↗</a></details>'
}
function explanation34(r){
 const [status,key,name,label,why,ext,local,proof]=r,i=B.review28.indexOf(r)
 const summary=[['0,8','Humanoid lightning negation is 0% versus −25% on the NPC record. Transformation inheritance is unknown.'],['1,6','Armor ending in 09 is absent. Using the base 00 row reproduces the reference, but lookup behavior is unknown.'],['5,7','Missing hand armor row 160200. Excluding it reproduces the reference.'],['2,3,4,9,10,11,12','Character and starting gear match the map. All eight negations agree.'],['13,14,15,18,19,20,21,22,23,29','Overlapping attack windows. Listed by start frame. Contact order is unverified.'],['16,17','Group 1421 lacks this hit. The generic row is provisional.'],['24,25,26,27','Attack 2200141 has zero physical motion value. Additional effects require verification.'],['28,30,31','Local final hit uses 80% and 8.25 stance damage. Origin of the 100% and 5 reference is unknown.'],['32','Local and Eldenpedia stamina cost 29. Fextralife lists 31.'],['33','Local stamina cost 32 normal, 42 charged. The reference does not distinguish them.'],['34','Local and Eldenpedia stamina costs 29 / 38. The other reference differs.'],['35','The effect chain and the reported 3.2 s explosion delay use different timing evidence. Trigger time is unverified.']].find(([ids])=>ids.split(',').includes(String(i)))?.[1]
 const title=book[key]?.en||targets.find(e=>e.id===key)?.n||key
 return '<details data-native><summary>'+esc([{'参数已核':'Parameters checked','机制待核':'Mechanism pending','来源待核':'Source pending'}[status],title,label.split(/[一-龥]/)[0]].join(' · '))+'</summary><p>'+esc(summary)+'</p><details><summary>Original evidence · '+esc(key)+'</summary><p>'+esc([name,label,why,ext,local,proof].join(' · '))+'</p></details></details>'
}

function defaultTarget38(){
 const i=B.enemies.findIndex(e=>e.key36==='16bb5e21-0390-4fbd-a2ee-fed430d06a76')
 return i<0?0:i
}
function resolve35(f){
 if(!f||typeof f!=='object'||!Number.isFinite(f.gap)||f.gap<=0||!Number.isInteger(f.part)||f.part<0||!Number.isInteger(f.bless)||B.bless[f.bless]==null||!Number.isInteger(f.up)||f.up<0||(f.steps31!=null&&!Array.isArray(f.steps31))||!Number.isInteger(f.cycle)||f.cycle<1||f.cycle>8||!book[f.spell]?.spell||!book[f.cast]?.w||!Number.isInteger(f.count)||f.count<1||f.count>99||!['weapon','spell','skill','events','goods'].includes(f.mode))return false
 if(['farSleep49','proc43','wake49','whole44','last45','carry46','resetShared47','point37','frames37','multi36','cross38','autoStance34'].some(k=>f[k]!=null&&typeof f[k]!=='boolean'))return false
 if(f.goods44!=null&&!valid45(f))return false
 if(f.targetKey36!=null)f.target=targets.findIndex(t=>t.key36===f.targetKey36||t.legacy36===f.targetKey36)
 else if(f.targetKey35!=null)f.target=targets.findIndex(t=>t.key35===f.targetKey35)
 else if(Number.isInteger(f.target))f.target=targets.findIndex(t=>t.legacy36?.endsWith(':'+f.target))
 if(!Number.isInteger(f.target)||!targets[f.target]||(f.targetKey35!=null&&f.targetKey35!==targets[f.target].key35))return false
 f.targetKey36=targets[f.target].key36;f.targetKey35=targets[f.target].key35
 return true
}
function statusRates37(m,alt){return m.goods44?m.at(-1):alt?m[6][1].map(z=>(B.point36[z[0]]??B.point39[z[0]])):m.at(-1)}
function rates36(m,alt=false){
 if(alt)return tx30('实验 · byPoint 替代常规，未核实 ','Experimental · byPoint instead of normal ')+statusRates37(m,true).join('% / ')+'%'
 const diff=m[6][1].filter((z,i)=>m.at(-1)[i]!==(B.point36[z[0]]??B.point39[z[0]])).length
 return (diff?tx30('两列不同的段数 ','Segments with different rates ')+diff:tx30('两列一致','Rates agree'))+' · '+tx30('异常补正 常规 / byPoint（仅计常规，另一列用途待核）','Buildup normal / byPoint (normal only, second field unverified)')+' '+m[6][1].map((z,j)=>z[0]+' '+m.at(-1)[j]+'% / '+((B.point36[z[0]]??B.point39[z[0]])??'—')+'%').join(' · ')
}
function gains36(m){
 const grouped=new Map()
 m[6][1].forEach((z,i)=>{
  const key=[z[0],z[5],z[6]].join('/')
  const v=grouped.get(key)
  grouped.set(key,{i:v?.i??i,start:z[5],gain:Math.max(v?.gain||0,m.at(-2)[i]||0)})
 })
 return [...grouped.values()].sort((a,b)=>a.start-b.start)
}
function points35(m){return gains36(m).reduce((a,v)=>a+v.gain,0)}
function track35(until,prior,value,time,cross=false){
 if(value===60){
  if(cross&&prior<45)until[2]=time+1.5
  return true
 }
 const tier=stackTier34(value)
 if(tier)until[tier-1]=time+1.5
 return false
}
function segments36(m,points,until,elapsed,time,compare,initial,gap=Infinity,frames=false,cross=false,gear=[]){
 const factors=m[6][1].map(()=>1)
 const groups=gains36(m),first=groups[0]?.start
 const timed=frames===true&&groups.every(x=>Number.isFinite(x.start))
 const overlap=timed&&groups.length>0&&(groups.at(-1).start-first)/30>=gap
 let count=0,award=0,offset=0
 for(const {i,gain,start} of groups){
  const dt=timed&&!overlap?(start-first)/30:0
  const tiers=until.map((end,j)=>elapsed+dt+1e-8<end?j+1:0).filter(Boolean)
  if(initial&&!tiers.length)tiers.push(initial)
  if(gain){
   points=drain34(points,dt-offset);offset=dt
   const prior=points
   points=Math.min(60,points+gain);award+=gain
   if(track35(until,prior,points,elapsed+dt,cross)){if(cross&&prior<45&&!tiers.includes(3))tiers.push(3);count++;tiers.push(4)}
  }
  if(compare)for(const id of gear){
   const row=series36[id]
   if(row&&(id!=='G11013'||time+dt<180))for(const n of tiers)factors[i]*=1+row[Math.min(3,n)-1]/100
  }
 }
 return {points,count,award,factors,offset,overlap}
}
function limits36(e){
 const t=tx30
 const reason=!(F.autoStance34??!F.regen33)?tx30('手动设置 ','Manual ')+(+F.regen33||0)+'/s':e.auto34?t('延迟后按 13 点/秒估算，未实测','Estimated 13/s after delay, untested'):e.mechanics33[0]===0?t('速率字段为 0，自动恢复关闭','Rate 0, automatic recovery off'):e.mechanics33[0]===99?t('特殊值 99，自动恢复关闭','Special rate 99, automatic recovery off'):t('缺延迟或架势上限，自动恢复关闭','Missing delay or threshold, automatic recovery off')
 return '<p data-native>'+t('架势 · ','Stance · ')+reason+'<br>'+t('异常按匀速衰减估算，爆发与持续伤害见单独试算。','Uniform decay estimate. Proc damage is shown separately.')+(e.chara?t('人物型只算首次阈值。',' Character model uses first threshold only.'):'')+'</p>'
}

// Active equipment stays in the legacy right-hand fields and spares[2].
const jump39='Jumping L1'
function name39(id){return book[id]?.[EN30?'en':'n']||tx30('空位','Empty')}
function bare39(id){return {weapon:id,up:0,aff:id?variants(book[id])[0].affinityId:0,ash:id==='W9010000'?'J10200':'',coat:'',correction:100}}
function copy39(o){const {weapon,up,aff,ash='',coat='',correction=100,coatCast101='',coatLevel101=0}=o;return {weapon,up,aff,ash,coat,correction,coatCast101,coatLevel101}}
function left39(c){
 const id=c.spares?.[2]||''
 return c.left39?.weapon===id?c.left39:bare39(id)
}
function leftBuild39(c,l=left39(c)){
 const spares=[...(c.spares||Array(5).fill(''))];spares[2]=c.weapon
 return {...c,...l,over41:false,buffData41:null,...c.other41,two:false,spares}
}
function shield39(id){return !!B.items[id]?.guards39}
function partner39(a,id){
 const x=B.items[a]?.dual39?.[jump39],y=B.items[id]?.dual39?.[jump39]
 return katana42(a,id)||!!(x&&y&&x[0]===y[0]&&x[2]===y[2])
}
function pairMoves39(c){
 const left=left39(c)
 if(c.two||leftGrip42(c)||!partner39(c.weapon,left.weapon))return []
 const pair=c.weapon===left.weapon?B.pair45[c.weapon]:null,right=pair?.moves||B.items[c.weapon].dual39,other=pair?.moves||(katana42(c.weapon,left.weapon)?B.wak42:B.items[left.weapon].dual39),out=[]
 for(const raw of [...B.moves[B.items[pair?.model||c.weapon].mv].paired,['Crouching L1']]){
  const key=raw[0],a=right[key],l=other[key]
  if(!a||!l||a[0]!==l[0]||a[2]!==l[2]||a[1].some((z,i)=>z[4]!==l[1][i][4]))continue
  const src=[...a[2]].map(h=>h==='L'?l:a),parts=src.map((v,i)=>v[1][i])
  const m=[key,parts.map(z=>z[1][0]),parts[0][3],raw[3],raw[4],raw[5]||null,[a[0],parts,'双持全中试算'],src.map((v,i)=>v[3][i]),src.map((v,i)=>v[4][i])]
  if(katana42(c.weapon,left.weapon)&&/^L1 /.test(key)&&m[5]){m[5]=round(m[5]*.8);m.wak43=true}
  m.dualWak45=!!pair;m.hands39=a[2];out.push(m)
 }
 return out
}
function pairCalc39(c,e,m){
 const action=actionIndex(m[0]),r=compute({...c,action,segment41:true}),l=compute({...leftBuild39(c),action,segment41:true})
 const rows=[...m.hands39].map(h=>h==='L'?l:r)
 const hits=m[6][1].map((z,j)=>{
  const a=rows[j]
  return strike41(c,e,m,a,j)
 })
 const st=round(m[6][1].reduce((v,z,i)=>v+z[2]*(rows[i].mul.saAttackPowerRate||1),0))
 return {hits,st:stance43(st,e),r:{...r,lack:[...new Set([...r.lack,...l.lack])]},rows39:rows,left39:l}
}
function pairDetails39(m,calc){
 const t=tx30
 return '<div data-native>'+(m.dualWak45?'<small>'+t('双胁差按太刀动作重查两手攻击参数，精力沿用太刀估算。','Twin Wakizashi use katana motion with both attacks resolved separately. Stamina estimated.')+'</small>':'')+(m.wak43?'<small>'+t('胁差配太刀精力按社区约八折试算，实际扣费待核。','Katana with Wakizashi: stamina ×0.8, community estimate.')+'</small>':'')+'<h3>'+t('双持分段 · 按勾选命中估算','Dual wield · selected hits')+'</h3><p>'+t('右手攻击力 ','Right attack ')+calc.r.ar+'　'+t('左手攻击力 ','Left attack ')+calc.left39.ar+'</p>'+
 table([t('出手','Hand'),t('帧窗','Frames'),t('物理倍率','Physical MV'),t('直伤','Damage'),t('削韧','Stance'),t('攻击编号','Attack ID')],m[6][1].map((z,i)=>[m.hands39[i]==='L'?t('左','Left'):t('右','Right'),z[5]+'–'+z[6],z[1][0]+'%',sumHits([calc.hits[i]]),stance43(z[2]*(calc.rows39[i].mul.saAttackPowerRate||1)),z[0]]))+
 '<small>'+t('按各手强化、质变和附魔分别结算。帧窗来自动作资料，攻击参数取自本机，实际命中及精力扣费待核。','Each hand uses its own upgrade, affinity and coating. Animation windows and local attack parameters are estimates. Contact and stamina remain unverified.')+'</small></div>'
}
function aff39(g){
 const o=book[g.weapon],ash=B.items[g.ash]
 return variants(o).filter(w=>!g.ash||ash?.affs?.includes(w.affinityId===-1&&[50,51,53,89].includes(B.items[g.weapon].typ)?0:w.affinityId))
}
function max39(g){
 const w=aff39(g).find(w=>w.affinityId===g.aff)
 return w?DB.reg.reinforceTypes[w.reinforceTypeId].length-1:-1
}
function valid39(g){
 if(!g?.weapon)return g?.weapon===''&&!g.ash&&!g.coat
 if(!book[g.weapon]?.w||!Number.isInteger(g.up)||g.up<0||g.up>max39(g))return false
 if(g.ash&&!ashes(book[g.weapon]).some(x=>x.id===g.ash))return false
 if(g.coat&&(!(B.items[g.coat]?.grease||B.items[g.coat]?.enchant)||!B.items[g.weapon].enh.includes(Math.max(0,g.aff))))return false
 return g.correction==null||Number.isFinite(g.correction)&&g.correction>=100&&g.correction<=999
}
function panel40(c){
 const {jump39,filter39,...gear}=c
 return {action:0,stack:0,guard:0,...gear,two:!!c.two,leftTwo42:leftGrip42(c)}
}
function sync39(){
 b.left39=left39(b);if(!b.left39.weapon||b.two)b.leftTwo42=false;b.reserve39??={}
 delete b.jump39;delete b.filter39
}
function assign39(side,g){
 if(side==='R')Object.assign(b,copy39(g))
 else{b.left39=copy39(g);b.spares[2]=g.weapon}
}
function edit39(side,k,v){
 const g=copy39(side==='R'?b:left39(b))
 if(k==='weapon'){
  assign39(side,bare39(v))
 }else{
  g[k]=v
  if(k==='coatCast101'){g.correction=100;g.coatLevel101=v?([b,left39(b)].find(x=>x.weapon===v)?.up||0):0}
  if(k==='coat')clearCoat101(g,v)
  if(k==='ash'||k==='aff'){
   if(!aff39(g).some(w=>w.affinityId===g.aff))g.aff=aff39(g)[0].affinityId
   clearCoat101(g);g.up=Math.min(g.up,max39(g))
  }
  assign39(side,g)
 }
 update()
}
function reserve39(i,id){
 if(id!=null){b.spares[i]=id;b.reserve39[i]=bare39(id)}
 else{
  const side=i<2?'R':'L',old=copy39(side==='R'?b:left39(b)),g=b.reserve39[i]?.weapon===b.spares[i]?b.reserve39[i]:bare39(b.spares[i])
  if(!g.weapon)return
  assign39(side,g);b.reserve39[i]=old;b.spares[i]=old.weapon
 }
 update()
}
function guard39(g){
 const t=tx30,values=B.items[g.weapon]?.guards39?.[g.aff]?.[g.up]
 if(!values)return '<small>'+t('此强化等级的防御数据待核','Guard values unavailable')+'</small>'
 return '<div class="guard39"><b>'+t('防御强度 ','Guard boost ')+values[5]+'</b><small>'+t('防御减伤率 · 本机参数估算，未计临时增益','Guard negation · estimated before buffs')+'</small>'+
 '<div>'+values.slice(0,5).map((v,i)=>'<span>'+t(elements[i],['Physical','Magic','Fire','Lightning','Holy'][i])+'<strong>'+v+'%</strong></span>').join('')+'</div></div>'
}
function handCard39(side){
 const left=side==='L',g=left?left39(b):b,t=tx30,id=g.weapon,o=book[id],shield=shield39(id)
 const weapons=all.filter(y=>y.w)
 const opts=(a,val,empty)=> (empty?opt('',t('未装备','Empty'),val):'')+a.map(y=>opt(y.id,name39(y.id),val)).join('')
 const input=(k,title,options,num=false)=>sel(title,options,"edit39('"+side+"','"+k+"',"+(num?'+':'')+"this.value)",k==='up'||k==='coatLevel101')
 let h='<section class="hand39" data-native id="'+(left?'left39':'right39')+'"><div class="between"><h3>'+t(left?'左手 · 副手':'右手 · 主手',left?'Left hand':'Right hand')+'</h3>'+
 '</div>'
 h+=input('weapon',t('装备','Equipment'),opts(weapons,id,left))
 if(!o)return h+'<small>'+t('可选择武器、盾牌或施法工具','Select a weapon, shield or catalyst')+'</small></section>'
 const v=aff39(g),max=max39(g),list=ashes(o),x=B.items[id]
 const r=compute(left?{...leftBuild39(b),two:leftGrip42(b)}:panel40(b))
 h+='<div class="fields39">'+input('up',t('强化','Upgrade'),Array.from({length:max+1},(_,i)=>opt(i,'+'+i,g.up)).join(''),true)+input('aff',t('质变','Affinity'),v.map(w=>opt(w.affinityId,t(affinities[w.affinityId]||'固有',['Standard','Heavy','Keen','Quality','Fire','Flame Art','Lightning','Sacred','Magic','Cold','Poison','Blood','Occult'][w.affinityId]||'Unique'),g.aff)).join(''),true)+'</div>'
 h+=input('ash',t('战灰','Ash of War'),opt('',t(!o.art||/dummy/i.test(o.art)?'原配 · 未装战灰':o.art,Object.keys(DB.dict30).find(k=>DB.dict30[k]===o.art)||'Default skill'),g.ash)+opts(list,g.ash,false))
 if(x.enh.includes(Math.max(0,g.aff)))h+=input('coat',t('附魔','Coating'),opts(all.filter(y=>B.items[y.id]?.grease||B.items[y.id]?.enchant),g.coat,true))
 else h+='<label>'+t('附魔','Coating')+'<span class="locked39">'+t('当前装备或质变不适用','Unavailable with this affinity or equipment')+'</span></label>'
 if(B.items[g.coat]?.enchant?.slice(0,5).some(Boolean)){
  const options=tools(book[g.coat]),tool=options.find(o=>o.id===g.coatCast101)
  h+=input('coatCast101',t('附魔触媒','Coating tool'),opt('',t('手动输入补正','Manual scaling'),g.coatCast101)+opts(options,g.coatCast101,false))
  if(tool){
   const max=DB.reg.reinforceTypes[variants(tool)[0].reinforceTypeId].length
   h+=input('coatLevel101',t('触媒强化','Tool upgrade'),Array.from({length:max},(_,i)=>opt(i,'+'+i,g.coatLevel101||0)).join(''),true)
   h+='<small>'+t('单属性补正估算 ','Estimated single-stat scaling ')+coatScale101(g,r.stats)+'</small>'
  }else h+='<label>'+t('单属性补正','Single-stat scaling')+'<input type="number" min="100" max="999" value="'+(+g.correction||100)+'" onchange="edit39(\''+side+'\',\'correction\',Math.min(999,Math.max(100,+this.value)))"></label>'
 }
 h+='<div class="stats39"><span>'+t('攻击力','Attack')+' <b>'+r.ar+'</b></span><span>'+t('增益后','Buffed')+' <b>'+r.power+'</b></span><span>'+t('重量','Weight')+' <b>'+o.weight+'</b></span></div>'
 if(r.lack.length)h+='<p class="warn">'+t('需求不足 ','Requires ')+r.lack.map(k=>t(attributes[3+keys.indexOf(k)],k.toUpperCase())+' '+r.w.requirements[k]).join(' · ')+'</p>'
 if(shield)h+=guard39(g)
 return h+'</section>'
}
function rack39(){
 const t=tx30,r=compute(panel40(b))
 return gripUI42()+'<div class="rack39" data-native><div class="toolbar39"><b>'+t('手持装备','Equipment')+'</b><span class="load39">'+t('总负重 ','Load ')+r.weight+' / '+r.capacity+' · '+t(r.roll,({轻:'Light',中:'Medium',重:'Heavy',超重:'Overloaded'})[r.roll])+'</span>'+(left39(b).weapon?btn(t('左右互换','Swap hands'),'swap39()','copy39'):'')+'</div><div class="hands39">'+handCard39('R')+handCard39('L')+'</div>'+
 '<details class="reserve39"><summary>'+t('备用装备','Reserve weapons')+' · '+[0,1,3,4].filter(i=>b.spares[i]).length+'/4　'+t('仅计负重，换入后可编辑','Weight only until swapped in')+'</summary><div class="hands39">'+[0,1,3,4].map(i=>'<div>'+sel(t(['右二','右三','','左二','左三'][i],['Right 2','Right 3','','Left 2','Left 3'][i]),opt('',t('未装备','Empty'),b.spares[i])+all.filter(o=>o.w).map(o=>opt(o.id,name39(o.id),b.spares[i])).join(''),'reserve39('+i+',this.value)')+(b.spares[i]?btn(t('换入','Swap in'),'reserve39('+i+')'):'')+'</div>').join('')+'</div></details></div>'
}
function fightHands39(){
 const t=tx30,l=left39(b)
 return '<div data-native class="fightHands39"><div class="between"><span>'+t('左手 ','Left ')+esc(name39(l.weapon))+(l.weapon?' +'+l.up:'')+'</span>'+'</div>'+
 (shield39(l.weapon)&&!b.two?guard39(l):'')+'</div>'+
 sel(t('右手','Right')+' +'+b.up,choices(all.filter(o=>o.w),b.weapon,false),'setWeapon(this.value);F.move="";fight()')+
 gripUI42()+pairHint42()
}

function swap39(){
 const l=left39(b),r=copy39(b)
 if(!l.weapon)return
 assign39('R',l);assign39('L',r);update()
}


// 3.9 — action metadata lives on reconstructed moves, never on imported steps.
const stanceArts102=[114,115,1019,1178,1200,4110,4120,5170]
function art41(c){return (B.items[c.ash]||B.items[c.weapon])?.skillId}
function artName41(c){const n=B.skills[art41(c)]?.[0];return n?(EN30?Object.keys(DB.dict30).find(k=>DB.dict30[k]===n)||book[c.ash]?.en||n:n):'—'}
function label41(k){
 if(EN30)return k
 return k.replace("Hit 1 only","仅第一段").replace('Left 2H · ','左手双手握持 · ').replace('Left · ','左手 · ').replace('Right · ','右手 · ').replace('Offhand L1','副手轻击').replace('1h Weak-Point Riposte','弱点处决').replace('Riposte','正面处决').replace('Backstab (Ground Stab, PvE)','倒地刺击').replace('Backstab','背刺').replace('Shieldpoke','举盾刺击').replace('Parry','弹反').replace('Mounted','骑乘').replace('Feint','变招').replace('Crouch R1','蹲击 / 蹲戳').replace('Crouching L1','双持蹲击').replace('Rolling','翻滚').replace('Running','跑动').replace('Backstep','后撤').replace('Jumping','跳跃').replace('Guard Counter','防御反击').replace('Charged','蓄满').replace('R1','轻击').replace('R2','重击').replace('1h ','单手 ').replace('2h ','双手 ')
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
 const ids=[],cats=m.spell42?[...(B.spellCategories[m.spell]||[]),...(B.spellHitCategories[z?.[0]]||[])]:B.tags41[z?.[0]]||[]
 let pre=(m.crit41||100)/100,post=smileRate49(c),physicalOnly=1,magicOnly=1
 if(!m.spell42&&cats.length){
  // Resident effects belong to the two active slots, including the stowed
  // weapon in a two-hand grip. Slot 2 alone is the current offhand.
  const seen=new Set()
  for(const id of [c.weapon,c.spares?.[2],...c.armor]){
   for(const rule of B.attackPassives102[id]||[]){
    if(!rule.tags.some(t=>cats.includes(t)))continue
    // Count category-0 duplicates once (Highland Axe); identical category-10
    // residents on distinct armor pieces, e.g. Death Knight, each contribute.
    if(rule.category===0&&seen.has(rule.id))continue
    seen.add(rule.id)
    pre*=rule.pre;post*=rule.post
    physicalOnly*=rule.physical;magicOnly*=rule.magic
    const channel=rule.physical!==1?tx30('物理','physical'):rule.magic!==1?tx30('魔力','magic'):''
    const stowed=c.two&&id===c.spares?.[2]||leftGrip42(c)&&id===c.weapon
    ids.push(item31(id)+' '+channel+'×'+(rule.pre*rule.post*rule.physical*rule.magic)+(stowed?tx30('（背负效果估算）',' (stowed, estimated)'):''))
   }
  }
 }
 const leda=B.equipment101[6500010]
 if(c.armor.includes('P5000100')&&leda.tags.some(t=>cats.includes(t))){post*=leda.post[0];ids.push(item31('P5000100')+' ×'+leda.post[0])}
 if(!m.spell42&&c.stance101&&c.tal.includes('A8220')&&stanceArts102.includes(+art41(c))&&cats.some(t=>t===111||t===112)){
  const rate=B.equipment101[20382204].post[0]
  post*=rate;ids.push(item31('A8220')+' ×'+rate)
 }
 for(const id of new Set([...c.tal,...c.mix,...c.armor])){
  const f=B.fx41[id];if(!f||f[0]===112||id==='G11014'&&c.time>=180)continue
  const plus=B.resident43[id]
  if(plus&&cats.includes(plus[1])){
   pre*=plus[2];post*=plus[3];ids.push(item31(id)+' ×'+(plus[2]*plus[3]));continue
  }
  if(id==='A8040'&&!c.two||id==='A8150'&&!c.aim42||id==='A3090'&&m.spell42)continue
  if(!(id==='A8230'?(c.mercy41||c.crit&&c.time<20):id==='A2090'?m.crit41:id==='A2060'?e.state41==='counter'&&!m.crit41&&z?.[3]==='pierce':(B.categories42[id]||[f[0]]).some(tag=>cats.includes(tag))))continue
  if(id==='A2060')physicalOnly*=f[1];else if(f[2])post*=f[1];else pre*=f[1]
  ids.push(item31(id)+' ×'+f[1])
 }
 return {pre,post,ids,physicalOnly,magicOnly}
}
function strike41(c,e,m,r,j,ammo=0){
 const z=m[6]?.[1]?.[j],f=bonus41(c,e,m,z)
 const u=r.coating41
 if(u?.once&&(!F.last45||j===(m.hands39?m.hands39.lastIndexOf(m.hands39[j]):m[1].length-1)))f.post*=u.once*(m.crit41?u.crit:1)
 f.post*=u?.post||1
 const vec=r.dmg.map((v,i)=>(v+(ammo?book[ammo].base[i]*r.atk[i]:0))*(z?.[1][i]??m[1][j])*.01*r.extra[i]*f.pre*(i===0?f.physicalOnly:i===1?f.magicOnly:1)*(c.factors36?.[j]??1))
 return damage(m.crit41?{...e,factor41:e.auraPost41||1}:e,vec,phys(z?.[3]??m[2]),r).map(x=>x*f.post)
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
function leftSkill41(){return ['skill','events'].includes(F.mode)&&!b.two&&(F.leftSkill41||leftGrip42(b))&&!!left39(b).weapon}
function withSkill41(fn){
 if(!leftSkill41())return fn()
 activeLeft42=true
 const old=b
 try{b={...leftBuild39(old),two:leftGrip42(old)||!shield39(left39(old).weapon),leftTwo42:false,left39:copy39(old)};return fn()}finally{b=old;activeLeft42=false}
}
function skillOptions41(){
 return [b,left39(b)].map((g,i)=>g.weapon&&(i?!b.two:!leftGrip42(b))&&B.skills[art41(g)]?opt('@'+i,tx30(i?'左手战技':'右手战技',i?'Left skill':'Right skill')+' · '+artName41(g),''):'').join('')
}
function pick41(k){
 if(k.startsWith('@')){F.leftSkill41=k==='@1';F.mode='skill';F.move=''}
 F.buff41=false;simulationKey='';fight()
}
function buffUI41(){
 const id=art41(b),u=B.buffs41[id],t=tx30
 if(F.mode!=='skill'||!u||skill31?.low)return ''
 const tip=({201:t('圣','Holy')+' +90',214:t('火','Fire')+' +90',217:t('雷','Lightning')+' +85',227:t('冻伤基础','Base frost')+' +30',228:t('毒基础','Base poison')+' +30',606:t('物理 +30、出血基础 +30，自伤另计','Physical +30, base bleed +30, self-damage excluded'),607:t('物理 ×1.15、削韧 ×1.10','Physical ×1.15, stance ×1.10')})[id]||[u.value?['PHY','MAG','FIRE','LIT','HOLY'][u.channel]+' +'+u.value:'',u.frost?'Frost +'+u.frost:'',u.sleep?'Sleep +'+u.sleep:'',u.magic?t('魔力、圣承伤 ×1.1','Magic and holy taken ×1.1'):'',u.stats?t('全能力 +5','All stats +5'):'',u.once?onceText46()+' ×'+u.once+t('，致命 ×',', critical ×')+round(u.once*u.crit):'',u.post?t('伤害 ×','Damage ×')+u.post:'',u.holy?'HOLY +'+u.holy:'',u.phys!==1?t('物理 ×','Physical ×')+u.phys+t('，咆哮重击变招未计',' (alternate heavies excluded)'):''].filter(Boolean).join(' · ')
 return (u.once?'<label data-native><input type="checkbox" '+(F.last45?'checked':'')+' onchange="F.last45=this.checked;fight()"> '+t('争议对照 · 只强化同手末段（默认整招强化，末段消耗）','Alternative: boost only the last hit per hand. Default boosts the move, consumed on final hit.')+'</label>':'')+'<label data-native>'+t(id===214?'已完成炎击重攻击派生':'本步施加战技增益',id===214?'Completed heavy follow-up':'Apply skill buff')+'<input type="checkbox" '+(F.buff41?'checked':'')+' onchange="F.buff41=this.checked;fight()"></label><small data-native>'+tip+(u.once?t(' · 同手同武器下一次普通攻击。精力攻击倍率不计入削韧，战技继承未确认。',' · Next regular hit with this weapon. Stamina damage does not count as stance. Skill transfer unconfirmed.'):'')+(u.status?t('（命中关联值 60，未叠加）',' (linked hit value 60 excluded)'):'')+' · '+u.duration+'s · #'+u.id+'<br>'+(u.group==='shield'?t('须持续持盾','Requires active shield'):['mist','debuff'].includes(u.group)?t('假定目标处于范围内','Assumed in range'):u.group?t('作用于后续动作，同类光环覆盖。仅算攻击效果。','Applies after this step. Replaces matching aura. Offense only.'):t('从本步后作用于同手武器，覆盖原附魔。只加附魔可将命中数留空。异常补正与同招命中时点待核。','Affects subsequent hits on this hand, replacing coatings. Leave hit counts at zero for buff only. Status scaling and timing uncertain.'))+'</small>'
}
function apply41(data,u,mul){
 if(!u)return data
 const d=[...data];d[0]*=u.phys;d[u.channel]+=u.value;d[7]+=u.bleed;d[8]+=u.frost||0;d[9]+=u.sleep||0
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
 g.ash=value;clearCoat101(g)
 const variants=aff39(g)
 if(!variants.length)return
 if(!variants.some(w=>w.affinityId===g.aff))g.aff=variants[0].affinityId
 g.up=Math.min(g.up,max39(g));assign39(side,g);F.buff41=false;simulationKey='';syncGear();store();fight()
}


let activeLeft42=false

function limits42(){
 const t=tx30
 return '<div data-native class="scope42"><b>'+t('PvE 单目标 · 参数试算','PvE · single target estimates')+'</b> · App 1.17.2 / Regulation 1.17.3<br>'+t('主结果只算直伤。可在组合中另算异常爆发和持续扣血。未模拟敌人反击、碰撞、连招可行性、联机或 PvP。','Direct damage first. Optional proc and periodic estimates in the sequence. No incoming attacks, collision, combo feasibility, online or PvP.')+'</div>'
}
function leftGrip42(g){return !!(g.leftTwo42&&!g.two&&left39(g).weapon)}
function grip42(g){return leftGrip42(g)?2:g.two?1:0}
function gripLabel42(g){return (EN30?['One hand / paired','Two-hand right','Two-hand left']:['单手使用 / 左右手配合','双手共握右手武器','双手共握左手武器'])[grip42(g)]}
function gripUI42(){
 return sel(tx30('握持','Grip'),[0,1,...(left39(b).weapon?[2]:[])].map(k=>opt(k,gripLabel42({...b,two:k===1,leftTwo42:k===2}),grip42(b))).join(''),'setGrip42(+this.value)')
}
function setGrip42(k){
 b.two=k===1;b.leftTwo42=k===2&&!!left39(b).weapon
 F.leftSkill41=b.leftTwo42;F.move='';F.buff41=false;simulationKey=''
 if(page==='build')update();else fight()
}
function pairHint42(){
 const l=left39(b),t=tx30
 if(!l.weapon||grip42(b)||shield39(l.weapon))return ''
 return '<small data-native>'+ (partner39(b.weapon,l.weapon)?t('可选双持 L1，按左右手各自武器结算。','Paired L1 available. Each hand uses its own weapon.'):t('暂无这组武器的配对动作。可单独选择副手攻击或改为双手握持。','No matching paired attacks. Try an offhand move or change grip.'))+'</small>'
}
function katana42(a,id){return id==='W1100000'&&B.items[a]?.typ===13&&B.items[a]?.dual39?.[jump39]?.[0]===B.wak42[jump39][0]}
function moves42(c){
 if(leftGrip42(c)){
  const l=left39(c)
  if(B.items[l.weapon]?.ammo29){
   const m=shot29(leftBuild39(c));m[0]='Left 2H · Shot';m.left41=m.special41=m.two41=true;return [m]
  }
  return extras41(c).filter(m=>m.left41&&(m.two41||m.crit41||m.parry41))
 }
 const base=B.items[c.weapon].ammo29?[shot29(c)]:(B.moves[B.items[c.weapon].mv]?.[c.two?'2h':'1h']||[])
 return [...base,...pairMoves39(c),...extras41(c).filter(m=>!m.left41||!c.two&&!m.two41&&!m.crit41)]
}
function options42(list){
 const t=tx30,groups=[[],[],[],[],[]]
 for(const m of list){
  const k=m[0]
  groups[m.crit41?3:m.hands39?1:m.left41?2:k.startsWith('Mounted')?4:0].push(opt(k,(EN30?k:friendly(k))+(m.fallback41?t('（估算）',' (estimate)'):''),F.move))
 }
 const arts=skillOptions41(),labels=EN30?['Right','Paired','Left','Critical','Mounted']:['右手','双持','左手','致命一击','骑乘']
 return (arts?'<optgroup label="'+t('装备战技','Equipped skills')+'">'+arts+'</optgroup>':'')+groups.map((a,i)=>a.length?'<optgroup label="'+labels[i]+'">'+a.join('')+'</optgroup>':'').join('')
}
function skillIndex42(){
 const t=tx30
 pop('<div data-native><h2>'+t('战技索引','Skill index')+'</h2><input id="query42" placeholder="'+t('输入战技、武器或战灰名','Skill, weapon or ash')+'" oninput="findArt42(this.value)"><div id="arts42"></div></div>')
 findArt42('');document.getElementById('query42').focus()
}
function findArt42(q){
 const t=tx30
 const needle=q.trim().toLowerCase()
 const rows=artIndex43().map(({id,v,gear,en,key})=>{
  if(!key.includes(needle))return null
  return [esc((EN30&&en?en:v[0])+' #'+id),gear.map(o=>esc(item31(o.id))).join(' / ')||t('仅文本','Text only'),v[1].map((x,i)=>x<0?'':['L2','R1','R2','L1'][i]+' '+x).filter(Boolean).join(' / ')||'—',B.profiles[id]?btn(t('机制','Details'),'profileBook('+id+')'):v[2].length]
 }).filter(Boolean)
 document.getElementById('arts42').innerHTML=table([t('战技','Skill'),t('来源','Source'),'FP',t('机制 / 候选段','Mechanic / rows')],rows)
}
function skillHint42(){
 const controls=btn(tx30('战技索引','Skill index'),'skillIndex42()')
 const t=tx30,g=leftSkill41()?left39(b):b,id=art41(g)
 const msg=[t('动作只列当前装备的战技。索引可查武器和战灰来源。','Actions show equipped skills. Open the index to find a source.')]
 if(F.mode==='skill'){
  if(!B.skills[id])msg.push(t('这只手没有可用战技，可在下方更换战灰。','No skill on this hand. Change its ash if available.'))
  if(leftSkill41()&&!leftGrip42(b)&&!shield39(g.weapon))msg.push(t('按切换至双手握持左武器试算，切换时间未计。','Assumes switching to two-hand left. Switch time excluded.'))
  if(!leftSkill41()&&!b.two&&shield39(left39(b).weapon)&&B.skills[art41(left39(b))])msg.push(t('左盾有战技，游戏中须先切走盾或共握右武器。','The shield takes priority. Swap it out or two-hand the right weapon first.'))
  if([1165,1166,5590,4990,8000].includes(id))msg.push(t('独有行为按本机参数或同名战技关联，派生覆盖待核。','Local or same-name skill mapping. Branch coverage provisional.'))
 }
 return '<div data-native>'+controls+' <small>'+msg.join(' ')+'</small></div>'
}
function stage42(z,id){
 const n=B.stageLabels[z[1]]?.[0]||'',low=/Lacking FP|Insufficient FP/i.test(n)||B.noFP25[id]?.includes(z[0])
 const input=n.match(/\b[RL][12]\b/)?.[0]||''
 return EN30?n:[B.skills[id]?.[0]||'',input,low?'（FP 不足）':'',/charged/i.test(n)?'蓄力':''].join(' ').trim()
}
function skillStats42(total,st,e,unknown){
 if(unknown||!total&&!st)return ''
 const t=tx30
 return '<small data-native>'+t('按当前自定间隔试算，非实际动作耗时 ','Uses specified interval, not animation length ')+F.gap+'s</small><div class="metrics" data-native>'+metric(t('直伤 / 秒','Direct DPS'),round(total/F.gap))+metric(t('仅直伤耗尽生命次数','Direct hits to deplete HP'),total&&!(F.cycle>1&&!e.ng)?Math.ceil(e.hp/total):'—')+metric(t('削韧 / 秒','Stance / s'),round(st/F.gap))+'</div>'
}
function skillMotion42(s){
 if(staleWheel45(s))return null
 if(s.kind==='goods'){
  const g=good45(s),hits=groups46(s).flatMap(([h,n])=>Array(n).fill(h)),n=hits.length
  if(!hits.some(h=>h.source[0].some(Boolean)))return null
  const m=['Goods',Array(n).fill(1),'',null,null,null,['',hits.map(h=>[h.id,null,0,'',0,null,0])],Array(n).fill(0),Array(n).fill(0)]
  m.tracking42=hits.map(h=>[h.id,[0,0],false,h.bullet]);m.goods44=g;m.sources46=hits.map(h=>h.source);return m



 }
 const rows=[]
 function push(id,n,weapon,bullet){
  const val=B.status42[id]
  if(!val||!Number.isInteger(n)||n<1||n>99||rows.length+n>2000)return false
  for(let i=0;i<n;i++)rows.push([id,val,weapon,bullet])
  return true
 }
 if(s.kind==='spell'){
  if(!push(B.items[s.spell].segments[s.part][0],s.count,false))return null
 }else if(s.parts?.length){
  for(const [z,n] of s.parts)if(!push(z[1],n,!s.flat&&!z[7]&&z[2].some(Boolean),z[7]))return null
 }else return null
 if(!rows.some(([id,v,w])=>v[1]||w||B.sources43[id]))return null
 const m=['Skill',rows.map(()=>1),'',null,null,null,['',rows.map(([id],j)=>[id,null,0,'',0,null,j])],rows.map(a=>a[1][1]),rows.map(a=>a[1][0])]
 m.tracking42=rows
 return m
}
function gear42(g){
 if(!g?.weapon)return '—'
 return esc([item31(g.weapon)+' +'+g.up,affinities[g.aff]||tx30('固有','Unique'),g.ash?item31(g.ash):artName41(g),g.coat?item31(g.coat):''].filter(Boolean).join(' · '))
}
function plans42(){
 if(F.mode==='weapon'&&!available(b).some(m=>m[0]===F.move))F.move=available(b)[0]?.[0]||''
 const t=tx30,e=target41(target(),F),step=F.mode==='weapon'?(EN30?F.move:friendly(F.move||'')):F.mode==='spell'?item31(F.spell):F.mode==='goods'?goodsName46(F):draft31?.title||'—'
 const subject=[EN30?e.n:e.z,step,'NG+'+(F.cycle-1)].join(' · ')
 const rows=[{name:t('当前配装','Current'),b},...plans].map((p,i)=>{
  const g=p.b,l=left39(g),r=compute(panel40(g)),a=l.weapon?compute({...leftBuild39(g),two:leftGrip42(g)}):null
  const result=result43(g,e),v=result.values,gear=[...g.tal,...g.mix,g.rune30,g.aura,g.body,...g.armor].filter(Boolean).map(item31)
  const out=v?v[0]??'—':'— '+(result.why||'')
  const cost=F.mode==='goods'?B.goods44[F.goods44].fp:F.mode==='spell'?book[F.spell].spell[3]:draft31?.kind===F.mode?baseFP42(draft31):null
  return [esc(p.name)+'<br>'+gripLabel42(g),out+(v?.[2]?' ⚠':'')+(v?.[3]?t(' · 估算',' · estimate'):''),v?.[1]??'—',v&&cost!=null?fpModel45(cost,F.mode,+g.time||0,g,F.mode==='skill'?draft31?.art33:null).rounded:'—',Number.isFinite(out)?round(out/F.gap):'—',gear42(g)+'<br>'+gear42(l),r.ar+' / '+(a?.ar??'—'),r.level+' · '+g.stats.join('/'),esc(gear.join(' · '))||'—',r.hp+' / '+r.poise+' / '+r.weight+' / '+r.capacity,i?btn(t('载入配装','Load build'),'load42('+(i-1)+')')+btn(t('删除配装','Delete build'),'remove42('+(i-1)+')'):'—']
 })
 app.innerHTML=warnings42()+'<div data-native><h2>'+t('方案对比','Build comparison')+'</h2>'+btn(t('选择目标和动作','Target and action'),"go('fight')")+' '+btn(t('编辑当前配装','Edit current build'),"go('build')")+'<p>'+esc(subject)+'</p><details><summary>'+t('对比条件与符号说明','Comparison assumptions and symbols')+'</summary><small>'+t('按各方案握持和当前动作试算。基础动作按各自握持比较。跨武器战技要求战技编号和分支兼容。法术共用当前施法工具。— 表示不适用或待核，⚠ 表示需求不足。','Saved grips, current action. Actions follow saved grip. Skills require a compatible ID and branch. Spells share the active catalyst. — unavailable, ⚠ unmet requirements.')+'</small>'+limits42()+'</details>'+table(EN30?['Build','Direct','Stance','FP','DPS','Right / left','Attack R / L','Level · stats','Gear and buffs','HP / Poise / Load / Max','']:['方案','直伤','削韧','FP','秒伤','右手 / 左手','攻击力 右 / 左','等级 · 八项属性','护符、灵药、大卢恩及装备','生命 / 强韧 / 负重 / 上限','操作'],rows)+'</div>'
}
function load42(i){b=structuredClone(panel40(plans[i].b));syncGear();F.leftSkill41=leftGrip42(b);F.buff41=false;simulationKey='';go('build')}
function remove42(i){if(confirm(tx30('删除该方案？','Delete build?'))){plans.splice(i,1);store();compare()}}

function partial42(m,omit){
 if(!m?.hands39||!Array.isArray(omit)||!omit.length)return m
 const keep=[...m.hands39].map((_,i)=>i).filter(i=>!omit.includes(i))
 if(!keep.length)return null
 const a=[...m],subset=list=>keep.map(i=>list[i])
 a[1]=subset(m[1]);a[6]=[m[6][0],subset(m[6][1]),m[6][2]]
 a[7]=subset(m[7]);a[8]=subset(m[8]);a.hands39=subset(m.hands39).join('')
 return a
}
function mask42(m){
 if(!m?.hands39)return []
 return F.maskKey42===[b.weapon,left39(b).weapon,m[0]].join('/')&&Array.isArray(F.omit42)?F.omit42:[]
}
function hitChoice42(m){
 if(!m?.hands39)return ''
 const t=tx30,skip=mask42(m)
 return '<div data-native><small>'+t('勾选实际命中段，至少保留一段','Connected hits (select at least one)')+'</small><div class="chips">'+[...m.hands39].map((h,i)=>'<label style="display:flex;gap:5px;align-items:center"><input type="checkbox" style="width:auto" '+(skip.includes(i)?'':'checked')+' onchange="toggle42('+i+',this.checked)">#'+(i+1)+' '+(h==='L'?t('左','L'):t('右','R'))+'</label>').join('')+'</div></div>'
}
function toggle42(i,on){
 const m=available(b).find(a=>a[0]===F.move)
 if(!m?.hands39)return
 const skip=new Set(mask42(m))
 if(on)skip.delete(i);else skip.add(i)
 if(skip.size<m.hands39.length){F.omit42=[...skip];F.maskKey42=[b.weapon,left39(b).weapon,m[0]].join('/')}
 fight()
}
function home42(){
 return '<div class="scope42" data-native>'+tx30('配装模拟选装备 → 战斗模拟选敌人和动作 → 加入组合。仅估算 PvE 单目标直伤。','Choose gear in Build → select target and action in Combat → add to sequence. PvE direct damage only.')+' '+btn(tx30('战技索引','Skill index'),'skillIndex42()')+'</div>'
}
function warnings42(){
 const t=tx30,items=compute(b).warnings.filter(s=>/未计入|未触发|已结束/.test(s)&&!Object.keys(B.fx41).some(k=>s.startsWith(book[k]?.n)))
 return cycleHint43(target())+(items.length?'<details data-native><summary>'+t('当前配装未计入或未触发的效果','Excluded or inactive effects')+' · '+items.length+'</summary>'+items.map(s=>esc(EN30?Object.values(book).find(o=>s.startsWith(o.n))?.en||s:s)).join(' · ')+'</details>':'')
}



function cycle43(){return B.cycle43[F.cycle-2]||Array(8).fill(1)}
function stance43(v,e=targets[F.target]){return v==null?null:round(v*(e?.ng?cycle43()[0]:1))}
function resist43(e,k){
 if(F.cycle<=1||!e.ng)return 1
 if(!e.res43)return null
 return cycle43()[1+k]*e.res43[k+1]
}
function cycleHint43(e){
 const t=tx30
 if(F.cycle===1)return ''
 if(!e.ng)return '<p data-native>'+t('目标无周目记录，沿用一周目数值。','No journey data. Using first journey values.')+'</p>'
 const x=cycle43()
 return '<p data-native>'+t('本周目削韧承伤 ×','Stance taken ×')+x[0]+' · '+t('出血抗性 ','Blood resistance ')+(e.res43?'×'+e.res43[3]+' ×'+x[3]+' (#'+e.res43[0]+')':t('目标周目记录缺失，异常阈值停算','No target scaling, thresholds unavailable'))+'<br><small>'+t('目标倍率和周目倍率分步向下取整，后加各档固定值。与合并取整可能相差 1，后档缩放待核。','Floor after each multiplier, then add flat increases. Single rounding can differ by 1. Later scaling provisional.')+'</small></p>'
}
function coverage43(){
 const t=tx30,[n,a,b,d,f,m]=B.stats43
 return '<details data-native><summary>'+t('数据覆盖与未匹配项','Data coverage and gaps')+'</summary><p>'+t('攻击编号 ','Attack IDs ')+n+t('。常规补正非 100% 的有 ',' · normal rates other than 100% ')+a+t('，byPoint 非 100% 的有 ',' · byPoint other than 100% ')+b+t('，两列不同 ',' · differing ')+d+t('。固定异常来源记录（非可用动作数） ',' · fixed buildup records, not usable moves ')+f+t(' 个编号，另有按弹号区分的记录 ',' · projectile-specific ')+m+'</p><p>'+t('其中 5 条同编号弹道效果未套给普通盾击或格斗术。其余 109 条包含战技与法术，不能视为普通近战覆盖数。有阶段资料的 Boss 记录 23 / 245，自动切换只覆盖有事件依据的部分。独立蹲击记录 94 / 457，沿用翻滚攻击的条目为估算。5 把镰刀副手第 5 击缺少行为记录。咒剑士圆刃刀倒地刺击仅第一段可算。1181 只有文本。','Five projectile effects excluded from same-ID melee hits. The other 109 include skills and spells. Boss phase records 23 / 245. Only event-supported transitions are automatic. Dedicated crouch records 94 / 457. Roll proxies are estimates. Unavailable: fifth offhand strike of five reapers and second ground stab hit of Curseblade’s Cirque. 1181 is text only.')+'</p></details>'
}
function source43(track){
 const x=B.sources43[track?.[0]]
 return x?.bullets?.[track?.[3]]||x?.base
}
function assignProc43(e,k,id,max,at){
 const p=B.proc43[id]
 if(!p||[2,5,6,260][k]!==p[0])return null
 const rate=k>=2?(e.burst43?.[k-2]??1):1
 return {at,k,id,rate,pct:Math.floor(max*p[1]*rate/100+1e-7)+p[2],whole:Math.floor((max*p[1]/100+p[2])*rate+1e-7),unit:Math.floor((max*p[1]/100+(F.whole44!==false?p[2]:0))*rate+1e-7)+(F.whole44!==false?0:p[2]),duration:p[3],period:p[4],end:at+p[3]}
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
 let h=timeline50(a)+smileUI49()+ruleUI46(a)+'<div data-native class="scope42"><label><input type="checkbox" '+(F.proc43?'checked':'')+' onchange="F.proc43=this.checked;fight()"> '+t('另算异常爆发与持续伤害（实验）','Estimate proc and periodic damage separately (experimental)')+'</label>'

 if(!F.proc43)return h+'</div>'
 h+='<label><input type="checkbox" '+(F.whole44!==false?'checked':'')+' onchange="F.whole44=this.checked;fight()"> '+t('采用整笔修正 · 取消勾选仅修正百分比。拉塔恩一周目社区样本支持整笔，其余目标仍可对照。','Scale entire burst (default, matches NG Radahn community sample). Uncheck for HP part only.')+'</label>'
 h+='<small>'+t('当前合计采用','Total uses ')+(F.whole44!==false?t('整笔修正','whole amount'):t('仅百分比修正','percentage only'))+'</small>'+"<small>"+t('同一时刻假设直伤先于异常结算，顺序待核。','Simultaneous hits assume direct damage before status. Order unverified.')+"</small>" 
 h+=table([t('直伤','Direct'),t('冻伤易伤','Frost bonus'),t('油膜','Oil'),t('出血 / 冻伤爆发','Bleed / frost'),t('毒 / 腐败持续伤害','Poison / rot'),t('含已知异常的理论合计','Theoretical sum')],[[a.missing?'—':a.hp,a.frostBonus,a.oilBonus,p.burst,p.dot,a.missing?'—':a.hp+a.oilBonus+a.frostBonus+p.burst+p.dot]])
 if(p.events.length)h+=table(['s',t('异常','Status'),t('效果编号','Effect'),t('百分比修正','HP rate factor'),t('仅百分比','HP part'),t('整笔','Whole'),t('已计 / 到期跳数','Ticks / full duration'),t('伤害','Damage')],p.events.map(v=>[v.at,t(elements[v.k+5],names33[v.k]),v.id,v.rate,v.pct,v.whole,v.k<2?v.count+' / '+Math.floor(v.duration/v.period):v.count,v.damage]))
 if(p.events.some(v=>v.k>=2&&v.pct!==v.whole))h+='<small>'+t('固定值是否随目标倍率变化仍有分歧。按两种公式对照（仅百分比 / 整笔） ','Flat component disputed. HP part / whole estimates ')+[...new Set(p.events.filter(v=>v.k>=2&&v.pct!==v.whole).map(v=>v.pct+' / '+v.whole))].join(' · ')+'</small>'
 h+=burstUI49(p.events)
 return h+ledgerUI45(a)+'<small>'+t('按起手时点和当前血条上限试算。持续伤害从第一个完整间隔起计至组合结束、到期或重置。中毒、腐败和冻伤期间暂停同类累积。冻伤后 30 秒内后续命中直伤另加 20%，含火命中按先解冻估算。按列表段序，同步内不拆帧，未计过量扣血截断及事件免疫。缺参数不计，不改变直伤时间轴的转阶段或剩余生命。','Uses action starts and max HP of the current bar. Full ticks only until expiry, reset or sequence end. Poison, rot and frost block reapplication while active. For 30s after frost, subsequent hits get +20% direct damage. Fire assumed to thaw first. No intra-step timing, overkill cap or scripted immunity. Missing effects omitted. Direct-only HP and phase timing unchanged.')+'</small></div>'
}
function preview43(){
 if(!draft31)return ''
 const t=tx30,e=target(),a=calculate31([{...draft31,reps:1}],e)
 const out=a.built43.map((v,k)=>{
  if(!v)return ''
  const lim=limit33(e,k,0)
  return (k===4?sleep48(a.stat[k]):t(elements[k+5],names33[k]))+' '+round(v)+' / '+(lim??'—')+(lim?t(' · 约 ',' · ~')+Math.ceil(lim/v)+t(' 次',' actions'):'')
 }).filter(Boolean)
 if(!out.length)return ''
 return '<small data-native>'+t('单次累积 / 首阈值（忽略衰减）','Buildup / first threshold (before decay)')+' · '+(out.join('　')||t('无已识别累积','No identified buildup'))+'</small>'
}
function key43(k){return k?.replace(/^Left 2H · /,'').replace(/^[12]h Crouch R1$/,'Crouch R1')}
function result43(g,e){
 const c={...panel40(g),aim42:!!F.aim42},t=tx30
 const fail=why=>({why})
 if(F.mode==='weapon'){
  const base=available(b),chosen=base.find(m=>m[0]===F.move)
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
 if(F.mode==='goods'){const v=batch46(c,e,F);return {values:[v.hp,v.st,false,true]}}
 if(F.mode!=='skill'||draft31?.kind!=='skill'||!draft31.parts?.length)return fail(t('请先选择战技命中段','Select skill hits first'))
 const from=draft31
 const side=leftGrip42(c)||(!c.two&&from.side41==='L')
 const hand=side?left39(c):c
 if(!hand.weapon||art41(hand)!==from.art33)return fail(t('当前出手武器战技不符','Different equipped skill'))
 const x=B.items[hand.weapon],v=x.weaponFields?.[0]
 if(from.ammo&&B.ammo29[from.ammo]?.[0]!==x.ammo29)return fail(t('弹药种类不符','Different ammo'))
 if(staleWheel45(from))return fail(t('请重选旋转刺轮','Reselect Spinning Wheel'))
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
 const pool=all.filter(o=>o.w&&(onlyOwned101?owned101.has(o.id):F.full32||fav.includes(o.id)||o.id===slot.weapon))
 ranked=[]
 for(const o of pool){
  const g=bare39(o.id)
  g.ash=''
  if(isSkill&&art41(g)!==draft31?.art33){
   const found=ashes(o).find(z=>B.items[z.id].skillId===draft31?.art33&&(!onlyOwned101||owned101.has(z.id)))
   if(!found)continue
   g.ash=found.id
  }
  for(const w of aff39(g)){
   const a={...g,aff:w.affinityId,up:Math.min(F.full32&&!onlyOwned101?99:slot.up,DB.reg.reinforceTypes[w.reinforceTypeId].length-1)}
   const c=left?{...b,left39:a,spares:b.spares.map((k,j)=>j===2?o.id:k)}:{...b,...a}
   if(compute(c).ratio>=.7)continue
   const v=compareResult42(c,e)
   if(v&&v[0]>0&&!v[2])ranked.push({c,hand:a,hit:v[0],st:v[1],estimate:v[3]})
  }
 }
 ranked.sort((a,b)=>b.hit-a.hit)
 pop('<div data-native><h2>'+t(left?'左手候选':'右手候选',left?'Left candidates':'Right candidates')+'</h2><p>'+poolNote101()+'</p>'+(ranked.length?table([t('装备','Equipment'),t('直伤','Direct'),t('削韧','Stance'),''],ranked.slice(0,10).map((v,i)=>[gear42(v.hand),v.hit+(v.estimate?' ≈':''),v.st??'—',btn(t('采用','Use'),'b=ranked['+i+'].c;dlg.close();fight()')])):t('无符合条件的候选','No matching candidates'))+'</div>')
}
function candidateButtons43(){
 if(F.mode==='spell')return ''
 if(F.mode==='weapon'&&motion33(draft31||{})?.hands39)return btn(tx30('比较右手候选','Compare right'),'recommend43(false)')+btn(tx30('比较左手候选','Compare left'),'recommend43(true)')
 return btn(tx30('比较候选武器','Compare weapons'),'recommend43()')
}


// Independent, read-only lookup. No changes to the current action or combo.
function advanced44(key){
 const t=tx30,keys=Object.keys(B.dlcEvents)
 if(!keys.includes(key))key=keys.find(k=>B.eventNames[k][0]===art41(leftSkill41()?left39(b):b))||keys[0]
 const name=k=>{const n=EN30?B.skills[B.eventNames[k][0]]?.[0]||B.eventNames[k][1]:B.eventNames[k][1];return (EN30?Object.keys(DB.dict30).find(x=>DB.dict30[x]===n)||n:n)+' · '+k}
 pop('<div data-native><h2>'+t('高级数据查询 · DLC 动画参数','Advanced data · DLC animation events')+'</h2>'+sel(t('战技与动画编号','Skill and animation'),keys.map(k=>opt(k,name(k),key)).join(''),'advanced44(this.value)')+'<p>'+t('仅供查阅，不改变当前组合。相同攻击编号可能重复引用，不能直接相加。','Read only. Repeated attack IDs do not imply multiple hits.')+'</p>'+table([t('帧','Frame'),t('行为','Behavior'),t('攻击','Attack'),t('倍率 %','Motion %'),t('基础值','Base')],B.dlcEvents[key].map(z=>[z[9],z[0],z[1],z[2].join('/'),z[3].join('/')]))+((B.eventNames[key][0]===art41(b))?poise31(b.weapon,'',null,key):'')+'</div>')
}
function throw44(c,e,key,g=B.goods44[key],step={}){
 const r=compute({...c,stack:0,action:-1,segment41:true,two:false,buffData41:null,over41:true})
 const [tag,base]=B.main44.A2210,[,tag2,extra]=B.resident43.A2210
 const helm=B.equipment101[({P1120000:6112000,P5320000:6532000})[c.armor[0]]]
 const helmRate=helm?.tags.some(t=>g.cats.includes(t))?helm.magic:1
 const jar=(c.tal.includes('A2210')?(g.cats.includes(tag)?base:g.cats.includes(tag2)?extra:1):1)*helmRate
 const vec=g.vec.map((x,j)=>x*jar*r.atk[j]*r.extra[j]*(1+g.scales[j].reduce((a,[i,m,k])=>a+m*interpolate(r.stats[i],DB.reg.calcCorrectGraphs[k]),0)))
 const [cat,boost]=B.fx41.A8110,smith=c.tal.includes('A8110')&&g.cats.includes(cat)?boost:1
 const h=key==='G2001710'?spear49(step):null
 const hit=damage(e,h?vec.map(x=>x*h.attack):vec,g.type,r).map(x=>x*smith*smileRate49(c)*(h?(e.harpoon47||1):1))
 return {hp:sumHits([hit]),st:stance43(g.sa*(h?(h.expired?0:h.rate):1)*(r.mul.saAttackPowerRate||1),e),r,jar,smith,fire:hit[2]>0,firePower:hit[2]}

}

// One branch per throw. A repeated hit is not a new cast.
function good45(s){
 const g=B.goods44[s.goods44]
 // Legacy steps stored the initial swarm, not the later bleed projectile.
 const legacy=s.kind==='goods'&&s.bullet45==null?({G340:10034002,G470:10047002,G2000340:210034002})[s.goods44]:null
 return g?.alts.find(x=>x.bullet===(legacy??s.bullet45))||g
}
function valid45(s){
 const g=B.goods44[s.goods44]
 return (s.quick49===undefined||typeof s.quick49==='boolean')&&(s.distance49===undefined||Number.isFinite(s.distance49)&&s.distance49>=0&&s.distance49<=150)&&extraValid46(s)&&Object.hasOwn(B.goods44,s.goods44)&&(!('contacts45'in s)||Number.isInteger(s.contacts45)&&s.contacts45>=1&&s.contacts45<=200)&&(!('bullet45'in s)||[g,...g.alts].some(x=>x.bullet===s.bullet45))
}
function goodsUI44(e){
 const t=tx30,key=F.goods44,base=B.goods44[key]
 if(!valid45(F)){delete F.distance49;delete F.quick49;delete F.more46;delete F.bullet45;F.contacts45=1}
 const g=good45(F),n=count50(g,F.contacts45||1),v=throw44(b,e,key,g,F),total=batch46(b,e,F)
 const graph=Object.entries(base.graph),q=base.graph[g.bullet]
 const label=x=>(x.oil?t('油膜 · ','Oil · '):'')+t('基础攻击力 ','Base ')+x.vec.reduce((a,v)=>a+v,0)+' · '+t('削韧 ','Stance ')+x.sa+x.source[0].map((a,i)=>a?' · '+(i===4&&eternal(key)?t('永眠','Eternal sleep'):t(elements[i+5],names33[i]))+' '+a:'').join('')+' · #'+x.bullet+ ' · '+volleyLabel47(base,x)
 let h='<div data-native>'+sel(t('消耗道具','Consumable'),Object.keys(B.goods44).map(k=>opt(k,item31(k),key)).join(''),'F.goods44=this.value;delete F.more46;delete F.bullet45;F.contacts45=1;fight()')
 if(base.alts.length)h+=sel(t('本次采用的命中段','Hit to model'),[base,...base.alts].map(x=>opt(x.bullet,label(x),g.bullet)).join(''),'delete F.more46;F.bullet45=+this.value;F.contacts45=1;fight()')
 h+=context48(key,base)
 const cloud=q.life>0&&q.dmgHitRecordLifeTime>0&&q.life>q.dmgHitRecordLifeTime
 h+='<small>'+t('已收录 ','Includes ')+Object.keys(B.goods44).length+t(' 种攻击及辅助道具，尚未覆盖全部道具和骨灰。',' attack and utility items. Partial coverage, no spirit summons.')+
 (cloud?t(' · 持续 ',' · Lifetime ')+q.life+' s / '+t('命中记录保留时间 ','hit record duration ')+q.dmgHitRecordLifeTime+' s':'')+'</small>'
 h+='<label>'+t('一次使用中该段命中次数','Hits of this segment per use')+'<input '+(capped50(g)?'readonly ':'')+'type="number" min="1" max="200" value="'+n+'" onchange="F.contacts45=Math.max(1,Math.min(200,Math.floor(+this.value)));fight()"></label>'
 h+=contactUI46(base,g,label)
 h+='<div class="metrics">'+metric(t('所选段每次直伤','Selected hit damage'),v.hp)+metric(t('本次合计直伤','Direct per use'),total.hp)+metric(t('本次削韧','Stance per use'),total.st)+metric('FP',fp33({kind:'goods',goods44:key}))+metric(t('所选段 · 友好壶','Selected · Jar'),'×'+v.jar)+metric(t('所选段 · 锻造术','Selected · Smithing'),'×'+v.smith)+'</div>'
 h+=detail47(e,key)
 if(total.oil)h+='<p>'+t('油膜 · 下次火伤倍率 ','Oil · next fire damage ×')+B.oil45[total.oil][0]+' · '+B.oil45[total.oil][1]+' s '+t('（另算，需命中）','(separate estimate on hit)')+'</p>'
 if(key==='G2000740')h+='<p>'+t('永眠仅按睡眠抗性估算累积，受击唤醒时点与能否处决待核。','Eternal sleep uses sleep resistance. Wake-up behavior unknown.')+'</p>'
 return h+'<small>'+t('默认命中一次。发射数不等于实际命中数，仅计已填命中段。一次使用只扣一次 FP。未计库存、鱼叉以外道具精力、自身异常、异常感应补正及未列出的种族加成。','One hit by default. Volley size does not guarantee hits. Only entered hits count. FP charged once. Inventory, non-harpoon stamina, self-buildup, Arcane status scaling and unlisted species bonuses excluded.')+'</small><details><summary>'+t('弹道参数 · 负数编号未指定，半径和距离为原始值，非实测范围','Projectile data · negative IDs unset, radius and distance are raw parameters')+'</summary>'+
 table(['Bullet','Atk',t('共享命中记录','Shared hit list'),t('连续命中标志','Repeated hit flag'),t('附加效果编号','Effect IDs'),t('生成数','Spawn count'),t('半径 / 最大值','Radius / max'),t('距离参数','Distance'),t('寿命 s','Life s'),t('记录保留 s','Record life s'),t('命中生成','On hit'),t('周期生成','Periodic'),t('生成间隔','Interval'),t('角度 / 间距','Angle / spread')],graph.map(([id,x])=>[id,x.atkId_Bullet,x.shared49,x.isEndlessHit,x.effects47.join(', ')||'—',x.numShoot,x.hitRadius+' / '+(x.hitRadiusMax===-1?t('同初始值','Same'):x.hitRadiusMax),x.dist,x.life===-1?'∞':x.life,x.dmgHitRecordLifeTime<=0?'∞':x.dmgHitRecordLifeTime,x.HitBulletID,x.intervalCreateBulletId,x.intervalCreateTimeMin+'–'+x.intervalCreateTimeMax,x.shootAngle+' / '+x.shootAngleInterval]))+'</details></div>'
}
function fpModel45(cost,kind,time,g=b,art=null,cast=F){
 const free=art!==1002&&g.mix.includes('G11025')&&time<B.fp43[1]
 const raw=free?0:kind==='spell'?cost*spellCost101(g,cast):kind==='goods'?cost:cost*(g.tal.includes('A6020')?B.crest42:1)*(g.armor.includes('P1900000')?B.fp43[0]:1)
 return {raw:round(raw),rounded:Math.ceil(raw-1e-8)}
}
function ledger45(hp,entries,events,end){
 const rows=entries.slice()
 for(const ev of events){
  if(ev.k>=2)rows.push([ev.at,0,ev.unit,ev.step,ev.rep,ev.hit])
  else for(let j=1;j<=ev.count;j++)rows.push([ev.at+j*ev.period,0,ev.unit,ev.step,ev.rep,0])
 }
 rows.sort((x,y)=>x[0]-y[0])
 let direct=hp,all=hp,baseKill=null,withKill=null;let baseAt,withAt
 for(const [time,x,y,step,rep,hit]of rows){
  if(time>end+1e-7)continue
  direct=Math.max(0,direct-x);all=Math.max(0,all-x-y)
  if(!direct&&baseKill==null){baseKill=round(time);baseAt=[step,rep,hit]}
  if(!all&&withKill==null){withKill=round(time);withAt=[step,rep,hit]}
 }
 return {baseAt,withAt,direct,all,baseKill,withKill}
}
function ledgerUI45(a){
 const t=tx30,x=a.ledger45
 if(!x)return '<p>'+t('跨血条或直伤不完整，暂不比较击杀时点。','Kill comparison unavailable across bars or with missing direct damage.')+'</p>'
 const show=(v,time,at)=>time==null?t('剩余 ','Remaining ')+v:t('约 ','~')+time+' s · '+t('来源步骤 ','Source step ')+at[0]+' ×'+at[1]+(at[2]?t(' 命中段 ',' hit ')+at[2]:t(' 持续扣血',' periodic tick'))
 return '<p>'+t('当前血条 · 仅直伤 ','Current bar · direct only ')+show(x.direct,x.baseKill,x.baseAt)+t('　计入已知异常及油膜 ',' · With known procs and oil ')+show(x.all,x.withKill,x.withAt)+'</p>'
}
function staleWheel45(s){
 if(s?.art33!==1039)return false
 return !Array.isArray(s.parts)||!s.parts.length||s.parts.some(([z])=>!B.skills[1039][2].some(row=>row[0]===z[0]&&row[1]===z[1])||B.noFP25[1039].includes(z[0])!==(s.low33===true))
}


// A spawning node can have zero attack power. Only trace ancestors of the selected projectile.
function volley46(base,hit){
 const graph=base.graph,seen=new Set(),queue=[hit.bullet]
 let count=1
 while(queue.length){
  const i=queue.shift()
  if(seen.has(i))continue
  seen.add(i)
  const x=graph[i]
  if(!x)continue
  count=Math.max(count,x.numShoot)
  for(const [j,v]of Object.entries(graph))if(v.HitBulletID===i||v.intervalCreateBulletId===i)queue.push(+j)
 }
 return count
}
function extraValid46(s){
 if(s.more46===undefined)return true
 const g=B.goods44[s.goods44]
 if(!g||!s.more46||typeof s.more46!=='object'||Array.isArray(s.more46))return false
 return Object.entries(s.more46).every(([id,n])=>[g,...g.alts].some(h=>String(h.bullet)===id&&h.bullet!==good45(s).bullet)&&Number.isInteger(n)&&n>=0&&n<=200)
}
function groups46(s){
 const base=B.goods44[s.goods44],first=good45(s)
 const out=[[first,count50(first,s.contacts45||1)]]
 for(const g of [base,...base.alts])if(g!==first&&s.more46?.[g.bullet])out.push([g,count50(g,s.more46[g.bullet])])
 return out
}
function batch46(c,e,s){
 const hits=[];let hp=0,st=0,r,oil
 for(const [g,n]of groups46(s)){
  const v=throw44(c,e,s.goods44,g,s)
  r=v.r;hp+=v.hp*n;st+=v.st*n;oil||=g.oil
  for(let i=0;i<n;i++)hits.push([v.hp,v.firePower])
 }
 return {hp,st:round(st),r,hits,oil}
}
function goodsName46(s){
 const base=B.goods44[s.goods44]
 return item31(s.goods44)+(s.goods44==='G2001710'?(s.quick49?tx30(' · 提前投出',' · Early'):tx30(' · 蓄满',' · Full'))+' · '+(s.distance49==null?tx30('旧档 · 30 米内','Legacy · within 30 m'):s.distance49+' m'):'')+' '+groups46(s).map(([g,n])=>(base.alts.length?'#'+g.bullet+' ':'')+'×'+n).join(' + ')+(s.kind==='goods'&&s.bullet45==null&&[340,470,2000340].includes(+s.goods44.slice(1))?tx30(' · 旧版初击无出血，可重选后续弹',' · Legacy initial hit, select swarm for bleed'):'')
}
function contactUI46(base,g,label){
 const t=tx30
 let h=branchesUI47(base,g,true)





 if(base.alts.length){
  const others=[base,...base.alts].filter(x=>x!==g)
  h+='<details '+(Object.values(F.more46||{}).some(Boolean)?'open':'')+'><summary>'+t('同一次使用的其他命中段','Other hits in this use')+'</summary><small>'+t('先算所选段，再按下列顺序计算。可能互斥的判定请保持 0。','Selected branch first, followed by these hits. Leave mutually exclusive hits at zero.')+'</small>'+others.map(x=>'<label>'+esc(label(x))+'<input type="number" min="0" max="'+(capped50(x)?1:200)+'" value="'+count50(x,F.more46?.[x.bullet]||0)+'" onchange="F.more46??={};F.more46['+x.bullet+']=Math.max(0,Math.min('+(capped50(x)?1:200)+',Math.floor(+this.value)));fight()"></label>'+branchesUI47(base,x,false)).join('')+'</details>'
 }
 if(base.oil||base.alts.some(x=>x.oil))h+='<small>'+t('只有标注油膜的命中段能附油。','Only branches marked Oil apply oil.')+'</small>'
 if(['G340','G470','G2000340'].includes(F.goods44))h+='<small>'+t('初击与出血弹分开。出血弹每次累积 70，不附加初击削韧。','The swarm adds 70 bleed per hit, without the initial hit’s stance damage.')+'</small>'
 return h
}
function ruleUI46(a){
 const t=tx30
 let h=''
 if((steps31().some(s=>B.inherit45[s.art33])||F.last45)&&!app.querySelector('.controls input[onchange*="F.last45="]'))h+='<label><input type="checkbox" '+(F.last45?'checked':'')+' onchange="F.last45=this.checked;fight()">'+t('全组合 · 决心与侍王只强化同手末段（假设）','Entire sequence · last-hit-only hypothesis')+'</label><small>'+onceText46()+'</small>'
 if(a.oilBonus)h+='<p>'+t('油膜追加火伤（另计） +','Oil fire bonus (separate) +')+a.oilBonus+'</p>'
 if(bars34(target())||a.bars45>1||F.carry46)h+='<label><input type="checkbox" '+(F.carry46?'checked':'')+' onchange="F.carry46=this.checked;fight()">'+t('换独立血条时沿用异常和油膜（实验）','Carry status and oil across HP bars (experimental)')+'</label><small>'+t('默认重置。开启后沿用累积、触发档位、剩余持续伤害和油膜，持续伤害沿用触发时的数值。','Reset by default. Carry buildup, proc tiers, remaining ticks at their initial value and oil.')+'</small>'
 if(shared32(target().id))h+='<label><input type="checkbox" '+(F.resetShared47?'checked':'')+' onchange="F.resetShared47=this.checked;fight()">'+t('共享血条换阶段时重置异常和油膜（实验）','Reset status and oil at shared phase change (experimental)')+'</label><small>'+t('共享血条默认沿用，独立血条默认重置。各敌人规则待核。','Shared phases retain effects by default. New bars reset them. Boss rules provisional.')+'</small>'
 return h
}
function onceText46(){
 return F.last45?tx30('仅同手末段增伤，末段消耗','Last hit boosted and consumed per hand'):tx30('同手整招增伤，末段消耗','Whole move boosted per hand, consumed on final hit')
}

// Count each acyclic route. A shared child inherits all incoming multiplicities.
function branches47(base,g){
 const rows=new Map(),path=new Set()
 let visits50=0
 function visit(id,parent){
  const q=base.graph[id]
  if(++visits50>4096)throw new Error('Projectile path budget exceeded')
  if(!q||path.has(id))return
  path.add(id)
  const count=parent*Math.max(1,q.numShoot)
  if(id===g.bullet||g.id>1&&q.atkId_Bullet===g.id){
   if(!rows.has(id))rows.set(id,{id,count:0,q})
   rows.get(id).count+=count
  }
  for(const next of [q.HitBulletID,q.intervalCreateBulletId])if(next>0)visit(next,count)
  path.delete(id)
 }
 visit(+base.root47,1)
 return [...rows.values()]
}
function volleyLabel47(base,g){
 const rows=branches47(base,g),n=rows.reduce((a,r)=>a+r.count,0)
 const parts=rows.length>1&&rows.length<=5?rows.map(r=>r.count).join('+')+'=':''
 return tx30('路径折算（非命中） ','Path estimate (not hits) ')+parts+n
}
function gap48(id){
 const t=tx30
 const hint=/^W19\d{6}$/.test(id)?t('镰刀动画 35040 引用 404、405，行为未匹配，第五段能否出手待核。','Reaper animation 5 lacks behaviors 404 and 405. Hits 1–4 available.'):id==='W64520000'?t('咒剑士圆刃刀倒地刺击仅计算第一段。后续事件引用 6400531，攻击表无记录，未计入。','Cirque ground stab includes hit 1 only. Attack 6400531 is missing.'):''
 return hint?'<small data-native>'+hint+'</small>':''
}
function sleep48(u){
 return u.sleep48===2?tx30('永眠','Eternal sleep'):u.sleep48===3?tx30('睡眠与永眠（共用抗性）','Sleep and eternal sleep (shared resistance)'):tx30('睡眠','Sleep')
}
function cloud48(both){
 F.bullet45=both?210074000:210074001
 F.contacts45=1
 F.more46=both?{210074001:1}:{}
 fight()
}
function context48(key,base){
 const t=tx30
 let h=''
 if(key==='G2000740')h+=t('默认只算云雾接触一次。初击另有 1 点基础物理、3 点削韧。下方预设会替换当前段数。','Default is one cloud contact. Impact adds 1 base physical and 3 stance. Presets replace current hit counts.')+'<br>'+btn(t('仅云雾一次','Cloud once'),'cloud48(false)')+' '+btn(t('初击 + 云雾一次','Impact + cloud once'),'cloud48(true)')
 if(key==='G3011')h+=t('本机追踪弹分支折算 4+4+6。wiki.gg 记载 3+3+4。实际生成与命中待核。','Local homing paths give 4+4+6. Wiki.gg reports 3+3+4. Actual spawns and hits unverified.')
 if(key==='G2003130')h+=t('首批生成 6 个，后续各引用一次同编号攻击。路径合计 12 包含后续节点。','Six initial spirits. Twelve path entries include the six follow-up references.')
 if(['G2000690','G2000700'].includes(key))h+=t('未模拟蔓延及持续效果。替换效果参数 ','Spread and persistence excluded. Replacement effect ')+(key==='G2000690'?'20500690 → 20500691':'20500700 → 20500701')+' (1.5 s)'
 if(key==='G2001710')h+=spearUI49()+'<small>'+t('未收录的弱点 NPC 编号数 ','Weakness NPC IDs outside target list ')+Object.keys(B.weakMissing48).length+'</small>'
 if(Object.values(base.graph).some(x=>x.effects47.length))h+='<p>'+t('弹道参数中列出附加效果编号。只计入下方已列出的效果，未对全部编号模拟。','Projectile details list effect IDs. Only explicitly modeled effects are counted.')+'</p>'
 return h?'<div data-native class="scope42">'+h+'</div>':''
}

function hitValue47(g,n){
 const key=good45(F).bullet
 if(key===g)F.contacts45=n
 else {F.more46??={};F.more46[g]=n}
 fight()
}
function branchesUI47(base,g,primary){
 const t=tx30,rows=branches47(base,g)
 let h='<p>'+volleyLabel47(base,g)+'</p>'+sharedUI49(base,g)
 if(capped50(g))return h+'<small>'+t('106 是路径引用合计。22 个节点共享命中记录，保留 99 秒。对当前目标按本段一次估算，旧组合也按此上限重算。','106 path references. 22 nodes share hit records for 99 s. Estimate one wave hit per target per use, including imported steps.')+'</small>'
 if(rows.length>1&&g.bullet!==210313000){
  h+='<details><summary>'+t('分支生成数和假设命中','Branch counts and assumed hits')+'</summary><small>'+t('按每条生成路径触发一次折算，父子弹可能互斥或共享判定。每段最多 200 次。可填各支命中并合并，保存时只保留合计。','One trigger per edge. Branches may be exclusive or share a hit limit. Max 200 per segment. Only the combined hit count is saved.')+'</small>'
  h+=table(['Bullet',t('生成参数','Spawn setting'),t('路径折算','Path estimate'),t('手填命中','Assumed hits')],rows.map(x=>[x.id,x.q.numShoot,x.count,'<input type="number" min="0" max="200" value="0" data-contact47>']))
  h+=btn(t('采用以上命中合计','Use summed hits'),'sum47(this,'+g.bullet+','+primary+')')+'</details>'
 }
 const used=new Set()
 for(const {id,q} of rows){
  const span=q.dmgHitRecordLifeTime
  if(!q.isEndlessHit||!(span>0&&q.life>span))continue
  const n=Math.ceil(q.life/span-1e-7)
  if(used.has(n))continue
  used.add(n)
  const gross=g.source[0].map((x,i)=>x?(i===4&&base===B.goods44.G2000740?t('永眠','Eternal sleep'):t(elements[i+5],names33[i]))+' '+x+' × '+n+' = '+x*n:'').filter(Boolean).join(' · ')
  h+='<p>#'+id+' · '+q.life+' s ÷ '+span+' s · '+t('假设接触 1–','Assumed contacts 1–')+n+'</p><small>'+t('仅对连续命中弹，假设从 0 秒起按记录保留时间接触，不含到期时刻，实际触发间隔未核实。','Repeated hits only. Start at zero, step by record duration, exclude expiry. Actual ticks unverified.')+(gross?t(' 毛累积（未扣恢复、未计感应） ',' Gross buildup before recovery and Arcane ')+gross+window50(g,n,span):'')+'</small>'
  if(n<=200)h+=btn(t('单次接触','One contact'),primary?'F.contacts45=1;fight()':'hitValue47('+g.bullet+',1)')+' '+btn(t('按窗口试算','Estimate window')+' ×'+n,primary?'F.contacts45='+n+';fight()':'hitValue47('+g.bullet+','+n+')')
  h+='<label>'+t('估算持续接触秒数（最少一次）','Estimated contact seconds (minimum one hit)')+'<input type="number" min="0" max="'+q.life+'" step="0.01" placeholder="0–'+q.life+'" onchange="contactSeconds49(this,'+g.bullet+','+q.life+','+span+')"></label>'
 }
 return h
}
function sum47(button,bullet,primary){
 const count=[...button.closest('details').querySelectorAll('[data-contact47]')].reduce((s,x)=>s+Math.max(0,Math.floor(+x.value)),0)
 if(count>200||primary&&!count)return toast(tx30('所选段填 1–200 次，其他段填 0–200 次','Use 1–200 hits for the primary and 0–200 for other hits'))
 hitValue47(bullet,count)
}
function detail47(e,key){
 const t=tx30,rows=groups46(F).map(([x,n])=>{
  const d=throw44(b,e,key,x,F)
  return ['#'+x.bullet,d.hp+' × '+n,d.hp*n,round(d.st*n),'×'+d.jar,'×'+d.smith]
 })
 let h=rows.length>1?table([t('命中段','Branch'),t('直伤 × 次数','Hit × count'),t('直伤小计','Direct'),t('削韧小计','Stance'),t('友好壶','Companion Jar'),t('锻造术','Smithing')],rows):''
 if(key==='G2002030')h+=t('喟叹者面具首次使用只变身。这里按已经变身后再次使用的头槌计算。','First use transforms only. Estimates the headbutt when already transformed.')
 if(key==='G2001710')h+=t('龙飨鱼叉按本机目标弱点计算，当前倍率 ×','Target weakness applied to harpoon ×')+(e.harpoon47||1)+t('。弱点 D ×1.5，C ×1.2。按所选出手和飞行距离试算。',' (D ×1.5, C ×1.2). Charge and flight distance estimated.')
 if(['G2003130','G2003140'].includes(key))h+=t('生成物可能共用命中判定。默认只算一次命中。','Spawned objects may share a hit limit. Defaults to one hit.')
 if(['G640','G2000740'].includes(key))h+=t('托莉娜的微笑需实际触发睡眠或永眠，单纯累积不生效。可在时间轴切换范围假设。','St. Trina’s Smile needs a sleep proc, not just buildup. Adjust proximity on the timeline.')
 return h?'<div class="scope42">'+h+'</div>':''
}
function wheelHint47(s){
 const t=tx30,low=B.noFP25[1039]
 if(!s.parts?.length||s.parts.some(([z])=>!B.skills[1039][2].some(r=>r[0]===z[0]&&r[1]===z[1])))return t('旧命中段失效，请重选旋转刺轮','Reselect obsolete Spinning Wheel hits')
 const n=s.parts.filter(([z])=>low.includes(z[0])).length
 return n===s.parts.length?t('请切换到 FP 不足，重选命中段并替换此步','Switch to low FP, reselect hits and replace this step'):n?t('请将 FP 充足与不足拆成两步','Split normal and low FP hits into separate steps'):t('请切换到 FP 充足并替换此步','Switch to normal FP and replace this step')
}

// Flight-time approximation in a straight line, beyond the attenuation threshold.
function spear49(s){
 const p=B.spear49,d=s.distance49??0,over=Math.max(0,d-p.dist),a=-p.accel
 const span=(p.speed-p.minimum)/a,brake=(p.speed+p.minimum)*span/2
 const sec=over<=brake?(p.speed-Math.sqrt(Math.max(0,p.speed*p.speed-2*a*over)))/a:span+(over-brake)/p.minimum
 const travel=Math.min(p.dist,d)/p.speed+sec
 const expired=travel>=p.life-1e-8,damp=expired?0:Math.max(0,1-sec*p.damp/100)
 const rate=s.quick49?p.quick:1
 return {expired,sec,travel,damp,rate,attack:damp*rate,sp:p.sp[+!!s.quick49]}
}
function spearUI49(){
 const t=tx30,p=spear49(F)
 return '<div class="scope42" data-native>'+sel(t('鱼叉出手','Harpoon throw'),opt(0,t('蓄满','Full charge'),+!!F.quick49)+opt(1,t('提前投出','Early release'),+!!F.quick49),'F.quick49=!!+this.value;fight()')+
 '<label>'+t('估算飞行距离（米）','Estimated travel (m)')+'<input type="number" min="0" max="150" step="0.5" value="'+(F.distance49??30)+'" onchange="F.distance49=Math.max(0,Math.min(150,+this.value));fight()"></label>'+
 '<p>'+t('攻击力与削韧 ×','Attack and stance ×')+p.rate+' · '+t('基础精力 ','Base stamina ')+p.sp+' · '+t('距离攻击力倍率 ×','Distance attack ×')+round(p.damp)+'</p>'+
 '<small>'+t('旧组合按蓄满、30 米内处理。30 米后物理攻击每秒衰减 30%。按初速 45 米/秒、超程减速 20 米/秒²、最低 15 米/秒、寿命 4 秒估算。未计重力、地形、目标移动和格挡。斧护符对应 100 类，鱼叉仅 119 类，未计斧护符。','Legacy steps use full charge within 30 m. Physical attack decays 30%/s beyond 30 m. Straight-line estimate at 45 m/s, slowing by 20 m/s² to 15 m/s, lifetime 4 s. Ignores gravity, terrain target motion and blocking. Axe Talisman (100) excluded. Harpoon has category 119 only.')+'</small>'+
 (p.expired?'<p class="warn">'+t('预计超过弹道寿命，仅计消耗。','Beyond estimated lifetime. Costs only.')+'</p>':'')+'</div>'
}
function smileRate49(c){
 return c.tal.includes('A8160')&&(c.nearSleep49||c.sleep&&(+c.time||0)<B.smile49.seconds)?B.smile49.mult:1
}
function smileUI49(){
 if(!b.tal.includes('A8160'))return ''
 const t=tx30
 return '<div class="scope42" data-native><label><input type="checkbox" '+(F.farSleep49===false?'checked':'')+' onchange="F.farSleep49=!this.checked;fight()">'+t('托莉娜的微笑 · 假定在触发范围内','St. Trina’s Smile · assume within trigger range')+'</label><small>'+
  t('7 米是睡眠弹 1010 的半径，护符范围待核。默认关闭自动触发。勾选后按当前目标睡眠或永眠触发时点计 30 秒，对敌伤害 ×1.2，从随后起手的动作生效。同一动作内不拆段。自身或友军触发请用配装预触发。','7 m is bullet 1010 radius, not a confirmed talisman range. Off by default. Target sleep grants ×1.2 for 30 s from estimated proc, on subsequent moves only. Manually preactivate for self or allies.')+'</small></div>'
}
function sharedUI49(base,g){
 const t=tx30,rows=branches47(base,g).filter(r=>r.q.shared49)
 if(!rows.length)return ''
 const intervals=[...new Set(rows.map(r=>r.q.dmgHitRecordLifeTime))].map(x=>x>0?x+' s':'∞')
 return '<small>'+t('本段启用共享命中记录的节点数 ','Nodes sharing hit records ')+rows.length+' · '+t('记录保留 ','Retention ')+intervals.join(' / ')+t('。仅统计本攻击段的共享节点。保留期内同目标可能去重，连续命中弹可按短窗口续算。',' per target. Counts cover this attack only. Shared hits may merge within retention. Repeating shots can recur after expiry.')+'</small>'
}
function contactSeconds49(el,bullet,life,span){
 const v=Math.min(life,Math.max(0,+el.value))
 hitValue47(bullet,Math.max(1,Math.min(200,Math.ceil(v/span-1e-7))))
}
function burstUI49(events){
 const t=tx30
 const bursts=events.filter(v=>v.k>=2)
 if(!bursts.length)return ''
 const a=bursts.reduce((x,y)=>x+y.pct,0),b=bursts.reduce((x,y)=>x+y.whole,0)
 if(a===b)return ''
 return '<p>'+t('本组合异常爆发合计 · 仅修正百分比 ','Combined bursts · HP portion only ')+a+t('，整笔修正 ',' · whole amount ')+b+t('，差值 ',' · gap ')+Math.abs(a-b)+'</p>'
}
function boss50(e){return /\[boss\]/i.test(e.n||'')||!!shared32(e.id)||!!bars34(e)}
function decay50(k){return (F.autoDecay34??!F.decay33)?B.rules34.decay[k]:(+F.decay33||0)}
function capped50(g){return g.bullet===10306001}
function count50(g,n){return capped50(g)?Math.min(1,n):n}
function timeline50(a){
 const t=tx30
 let h=''
 if(a.built43[4]||F.wake49)h+='<label data-native><input type="checkbox" '+(F.wake49?'checked':'')+' onchange="F.wake49=this.checked;fight()">'+t('永眠实验 · 可睡 Boss 首次受直伤后假设保护 5 秒。到时重置模拟量表，不保证苏醒或允许处决。','Eternal sleep scenario · susceptible bosses get 5 s protection from first direct hit. Resets modeled gauge only. No guaranteed wake or critical.')+'</label>'
 if(a.trace50.length)h+='<details data-native open><summary>'+t('接触与触发时点（估算）','Estimated contact and trigger times')+'</summary>'+table(['s',t('状态','Status')],a.trace50.slice(0,120))+(a.trace50.length>120?t('仅显示前 120 条','First 120 entries shown'):'')+'</details>'
 return h
}
function window50(g,n,span){
 const t=tx30
 return g.source[0].map((power,k)=>{
  if(!power||![0,4].includes(k))return ''
  const v=power*n-decay50(k)*span*(n-1)
  return t(' · 未触发前扣恢复约 ',' · Before procs, net estimate ')+round(Math.max(power,v))+t('（首末接触相隔 ',' (first to last ')+round(span*(n-1))+' s)'
 }).join('')
}

document.addEventListener('click',ev=>{
 const menu=document.querySelector('.audit51[open]')
 if(menu&&(!menu.contains(ev.target)||ev.target.closest('button')))menu.open=false
})
