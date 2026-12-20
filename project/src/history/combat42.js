
function limits42(){
 const t=tx30
 return '<div data-native class="scope42"><b>'+t('PvE 单目标 · 参数试算','PvE · single target estimates')+'</b> · App 1.17.2 / Regulation 1.17.3<br>'+t('仅算直伤。异常另列累积，不含爆发和持续扣血。未模拟敌人反击、碰撞、连招可行性、联机或 PvP。','Direct damage only. Buildup excludes bursts and damage over time. No incoming attacks, collision, combo feasibility, online or PvP.')+'</div>'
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
 const rows=Object.entries(B.skills).map(([id,v])=>{
  const gear=all.filter(o=>(o.w||o.t==='战灰')&&B.items[o.id]?.skillId==id)
  const en=Object.keys(DB.dict30).find(k=>DB.dict30[k]===v[0])||''
  if(![id,en,v[0],...gear.flatMap(o=>[o.n,o.en])].join(' ').toLowerCase().includes(q.trim().toLowerCase()))return null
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
 return '<div class="metrics" data-native>'+metric(t('直伤 / 秒','Direct DPS'),round(total/F.gap))+metric(t('仅直伤耗尽生命次数','Direct hits to deplete HP'),total&&!(F.cycle>1&&!e.ng)?Math.ceil(e.hp/total):'—')+metric(t('削韧 / 秒','Stance / s'),round(st/F.gap))+'</div>'
}
function skillMotion42(s){
 const rows=[]
 function push(id,n,weapon){
  const val=B.status42[id]
  if(!val||!Number.isInteger(n)||n<1||n>99||rows.length+n>2000)return false
  for(let i=0;i<n;i++)rows.push([id,val,weapon])
  return true
 }
 if(s.kind==='spell'){
  if(!push(B.items[s.spell].segments[s.part][0],s.count,false))return null
 }else if(s.parts?.length){
  for(const [z,n] of s.parts)if(!push(z[1],n,!s.flat&&!z[7]&&z[2].some(Boolean)))return null
 }else return null
 if(!rows.some(([id,v,w])=>v[1]||w||B.fixed42[id]))return null
 const m=['Skill',rows.map(()=>1),'',null,null,null,['',rows.map(([id],j)=>[id,null,0,'',0,null,j])],rows.map(a=>a[1][1]),rows.map(a=>a[1][0])]
 m.tracking42=rows
 return m
}
function gear42(g){
 if(!g?.weapon)return '—'
 return esc([item31(g.weapon)+' +'+g.up,affinities[g.aff]||tx30('固有','Unique'),g.ash?item31(g.ash):artName41(g),g.coat?item31(g.coat):''].filter(Boolean).join(' · '))
}
function compareResult42(g,e){
 const c={...panel40(g),aim42:!!F.aim42}
 try{
  if(F.mode==='weapon'){
   const m=available(c).find(x=>x[0]===F.move)
   if(!m||m.ammo&&m.ammo!==F.ammo&&F.ammo||m.parry41)return null
   const v=calcWeapon(c,e,partial42(m,mask42(available(b).find(a=>a[0]===F.move)))||m)
   return [sumHits(v.hits),v.st,v.r.lack.length]
  }
  if(F.mode==='spell'){
   const v=castSpell(c,e)
   return v.hits.length?[sumHits(v.hits),v.st,v.lack]:null
  }
  if(F.mode==='skill'&&draft31?.parts?.length){
   const side=draft31.side41==='L',g0=side?left39(c):c
   if(g0.weapon!==draft31.weapon||art41(g0)!==draft31.art33||grip42(c)!==grip42(b))return null
   const old=b
   try{b=c;return roll31({...draft31,...copy39(g0),left39:copy39(side?c:left39(c)),spares:side?leftBuild39(c).spares:c.spares},e,c.time||0)}finally{b=old}
  }
 }catch{return null}
 return null
}
function plans42(){
 const t=tx30,e=target41(target(),F),step=F.mode==='weapon'?(EN30?F.move:friendly(F.move||'')):F.mode==='spell'?item31(F.spell):draft31?.title||'—'
 const subject=[EN30?e.n:e.z,step,'NG+'+(F.cycle-1)].join(' · ')
 const rows=[{name:t('当前配装','Current'),b},...plans].map((p,i)=>{
  const g=p.b,l=left39(g),r=compute(panel40(g)),a=l.weapon?compute({...leftBuild39(g),two:leftGrip42(g)}):null
  const v=compareResult42(g,e),gear=[...g.tal,...g.mix,g.rune30,g.aura,g.body,...g.armor].filter(Boolean).map(item31)
  const out=v?v[0]??'—':'—'
  return [esc(p.name)+'<br>'+gripLabel42(g),out+(v?.[2]?' ⚠':''),v?.[1]??'—',Number.isFinite(out)?round(out/F.gap):'—',gear42(g)+'<br>'+gear42(l),r.ar+' / '+(a?.ar??'—'),r.level+' · '+g.stats.join('/'),esc(gear.join(' · '))||'—',r.hp+' / '+r.poise+' / '+r.weight+' / '+r.capacity,i?btn(t('载入','Load'),'load42('+(i-1)+')')+btn(t('删除','Delete'),'remove42('+(i-1)+')'):'—']
 })
 app.innerHTML='<div data-native><h2>'+t('方案对比','Build comparison')+'</h2>'+btn(t('选择目标和动作','Target and action'),"go('fight')")+' '+btn(t('继续配装','Edit build'),"go('build')")+'<p>'+esc(subject)+'</p><small>'+t('按各方案握持和当前动作试算。战技要求同手、同武器与同战技，法术共用当前施法工具。— 表示不适用或待核，⚠ 表示需求不足。','Saved grips, current action. Skills require matching hand, weapon and skill. Spells share the active catalyst. — unavailable, ⚠ unmet requirements.')+'</small>'+table(EN30?['Build','Direct','Stance','DPS','Right / left','Attack R / L','Level · stats','Gear and buffs','HP / Poise / Load / Max','']:['方案','直伤','削韧','秒伤','右手 / 左手','攻击力 右 / 左','等级 · 八项属性','护符、灵药、大卢恩及装备','生命 / 强韧 / 负重 / 上限','操作'],rows)+'</div>'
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
 return (F.cycle>1?'<p data-native class="warn">'+t('多周目仅按已有数据调整生命和防御。异常阈值及架势变化待核，不推算异常触发。','NG+ HP and defense only. Stance and resistances unverified. No status procs predicted.')+'</p>':'')+(items.length?'<details data-native><summary>'+t('当前配装未计入或未触发的效果','Excluded or inactive effects')+' · '+items.length+'</summary>'+items.map(s=>esc(EN30?Object.values(book).find(o=>s.startsWith(o.n))?.en||s:s)).join(' · ')+'</details>':'')
}

