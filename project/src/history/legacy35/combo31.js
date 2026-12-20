let draft31=null,skill31=null
const action31=(z,en,fn,cls='')=>btn(tr31(z,en),fn,cls)
function steps31(){return F.steps31??=[]}
function item31(id){return book[id]?(EN30?book[id].en:book[id].n):id}
function stepTitle31(s){
 const hand=tr31(s.two?'双手':'单手',s.two?'2H':'1H')
 if(s.kind==='weapon')return hand+' · '+(s.ammo?item31(s.ammo):EN30?s.move:friendly(s.move))
 if(s.kind==='spell')return item31(s.spell)+' · #'+B.items[s.spell].segments[s.part][0]+' ×'+s.count+(s.charged?tr31(' 蓄满',' Charged'):'')
 return (EN30?(Object.keys(DB.dict30).find(k=>DB.dict30[k]===s.title)||s.title):s.title)+' · '+s.parts.map(a=>'#'+a[0][1]+' ×'+a[1]).join(' / ')
}
function setup31(calc){
 const t=tr31
 const {weapon,up,aff,two,ash,coat,correction}=b
 const data={weapon,up,aff,two,ash,coat,correction,kind:F.mode,reps:1,gap:Math.max(.05,Math.min(60,+F.gap||1))}
 draft31=null
 if(F.mode==='weapon'&&calc?.hits?.length){
  const m=available(b).find(x=>x[0]===F.move)
  if(m)draft31={...data,move:F.move,ammo:m.ammo}
 }else if(F.mode==='spell'&&calc?.hits?.length){
  draft31={...data,spell:F.spell,part:F.part,count:F.count,charged:F.charged,cast:F.cast,level:F.up}
 }else if(skill31){
  const parts=skill31.rows.map((z,i)=>[z,scenario[i]??0]).filter(z=>z[1]>0)
  if(parts.length)draft31={...data,parts,title:skill31.title,ammo:skill31.ammo,flat:skill31.flat}
 }
 const ready=!!draft31
 const warn=skill31?t('先填写本次实际命中的战技段次数。','Enter the hit count for the skill segments to include.'):t('此分支没有可独立结算的直伤。','No direct-damage segment to queue.')
 return '<div data-native class="add31">'+(ready?action31('＋ 加入动作组合','+ Add to sequence','add31()','primary'):'<small>'+warn+'</small>')+action31('查看组合','View sequence','document.getElementById("chain31").scrollIntoView({block:"start"})')+'</div>'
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
 else if(how==='reps')s.reps=Math.max(1,Math.min(99,Math.floor(+value)||1))
 else if(how==='gap')s.gap=Math.min(60,Math.max(.05,+value||.05))
 else if(how==='replace'&&draft31)arr[i]={...structuredClone(draft31),reps:s.reps,gap:s.gap}
 render31()
}
function roll31(s,e,time){
 const c={...b,weapon:s.weapon,up:s.up,aff:s.aff,two:s.two,ash:s.ash,coat:s.coat,correction:s.correction,time,action:-1}
 if(s.kind==='weapon'){
  const m=s.ammo?shot31(c,s.ammo):available(c).find(m=>m[0]===s.move)
  if(!m)return null
  const a=calcWeapon(c,e,m)
  return [sumHits(a.hits),a.st,a.r.lack.length>0]
 }
 if(s.kind==='spell'){
  const a=castSpell(c,e,s.part,s.count,{spell:s.spell,cast:s.cast,up:s.level,charged:s.charged})
  return [sumHits(a.hits),a.st,a.lack]
 }
 if(s.flat)c.two=false
 const r=compute(c),boost=c.tal.includes('A1231')?1.15:c.tal.includes('A1230')?1.1:1
 if(s.flat)r.dmg=r.dmg.map((x,i)=>x+s.flat[i]*r.atk[i])
 let hp=0,st=0,unknown=false,estimate=false
 for(const [z,n]of s.parts){
  const v=skillAttack(c,r,z,e,boost)
  if(v.hit==null)unknown=true
  if(v.note)estimate=true
  hp+=n*(v.hit||0);st+=n*v.stance
 }
 return [unknown?null:hp,round(st),r.lack.length>0,estimate]
}
function calculate31(arr,e){
 let elapsed=0,hp=0,st=0,missing=false,noSt=false,limited=false,estimate=false
 const rows=arr.map(s=>{
  const start=elapsed
  let hit=0,stance=0,bad=false,invalid=false,partial=false
  for(let n=0;n<s.reps;n++){
   const result=roll31(s,e,(+b.time||0)+elapsed)
   if(!result||result[0]==null)missing=bad=true
   else hit+=result[0]
   if(result?.[1]==null)noSt=partial=true
   else stance+=result[1]
   if(result?.[2])limited=invalid=true
   if(result?.[3])estimate=true
   elapsed=round(elapsed+s.gap)
  }
  hp+=hit;st+=stance
  return {start,hit:bad?null:hit,stance:partial?null:round(stance),invalid}
 })
 return {rows,hp,st:round(st),elapsed,missing,noSt,limited,estimate}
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
 let html='<div class="between"><h2>'+t('动作组合','Action sequence')+' · '+arr.length+'</h2><div>'+(arr.length?action31('保存组合','Save sequence',"keep31('save')")+' '+action31('清空','Clear',"changeStep31(0,'clear')"):'')+'</div></div>'
 if(saved.length)html+='<div class="saved31"><label>'+t('已存组合','Saved')+'<select id="saved31">'+saved.map((r,i)=>opt(i,r.name,saved.length-1)).join('')+'</select></label>'+action31('载入','Load',"keep31('load')")+action31('删除','Delete',"keep31('delete')")+'</div>'
 html+=action31('返回动作选择','Back to action selection',"document.querySelector('.controls').scrollIntoView({block:'start'})")
 if(!arr.length)html+='<p>'+t('在下方选择动作，点「加入动作组合」。例如先加入跳跃重击，再加入两次轻击。可穿插法术和战技命中段。','Choose actions below and add them here. Try a jumping heavy followed by two light attacks. Spells and selected skill hits can be mixed in.')+'</p>'
 else{
  html+='<div class="metrics">'+metric(t('组合直伤','HP damage'),a.missing?'—':a.hp)+metric(t('累计削韧','Stance damage'),a.noSt?'—':a.st)+metric(t('循环用时','Cycle time'),a.elapsed+' s')+metric(t('平均每秒直伤','Damage per second'),a.missing?'—':round(a.hp/a.elapsed))+metric(t('目标剩余生命','Remaining HP'),a.missing?'—':Math.max(0,e.hp-a.hp))+'</div>'
  html+=table(['#',t('起点','Start'),t('动作与武器','Action and gear'),t('重复','Repeat'),t('间隔','Gap')+' (s)',t('直伤','Damage'),t('削韧','Stance'),t('编辑','Edit')],arr.map((s,i)=>{
   const r=a.rows[i],cmd="changeStep31("+i+","
   return [i+1,r.start+' s','<b>'+esc(stepTitle31(s))+'</b><br><small>'+esc(item31(s.kind==='spell'?s.cast:s.weapon))+' +'+(s.kind==='spell'?s.level:s.up)+(r.invalid?' · '+t('需求不足','Requirements unmet'):'')+'</small>',n(s,i,'reps'),n(s,i,'gap'),r.hit??'—',r.stance??'—','<div class="edit31">'+(i?btn('↑',cmd+"'move',-1)"):'')+(i+1<arr.length?btn('↓',cmd+"'move',1)"):'')+action31('复制','Copy',cmd+"'duplicate')")+(draft31?action31('换为当前','Replace',cmd+"'replace')"):'')+action31('移除','Remove',cmd+"'remove')")+'</div>']
  }))
  if(a.limited||a.missing||a.noSt||a.estimate)html+='<p class="warn">'+t('存在需求不足、估算或缺失的结果。缺失的合计用横线标出。','Some results are estimates, missing or below requirements. Unknown totals use a dash.')+'</p>'
  html+='<small>'+t('间隔指本次起手到下一次起手，含最后一步到下轮的间隔。按当前目标、加点和增益重新计算，保留各步武器、握持、强化与攻击段。按每次起手时刻更新已建模的限时效果。','Intervals run between action starts, including the next cycle. Each step keeps its weapon, grip, upgrade and hits. Current target, stats and timed buffs are evaluated at each start.')+'</small><p><small>'+t('这是伤害试算，不保证动作能无缝衔接。假设所选段全中，不自动触发异常、连击层数、换装耗时、架势恢复、转阶段或资源耗尽。','Damage estimate only. No guaranteed combos. Assumes selected hits connect. No automatic status procs, stack changes, swaps, stance recovery, phase transitions or resource limits.')+'</small></p>'
 }
 panel.innerHTML=html
 const link=document.querySelector('.add31 button:last-child')
 if(link)link.textContent=t('查看组合','View sequence')+' ('+arr.length+')'
 saveFight()
}

