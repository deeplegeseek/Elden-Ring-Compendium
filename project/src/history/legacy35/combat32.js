function shared32(id){return [47200070,47210070].includes(+id)?[47200070,47210070]:[47600050,47601050]}
function source32(e){
 const t=tx30,[code,x,rates,y]=e.source32
 return '<details data-native><summary>'+t('一周目实体生命 · 本机复算','NG entity HP · local calculation')+' '+y+'</summary><p>'+(code==='chara'?'CharaInitParam · 100':'NpcParam.hp')+' · '+x+rates.map(([id,m])=>' × '+Number(m.toPrecision(8))+' (#'+id+')').join('')+' → '+y+'</p><small>'+t('使用单精度结果截断。共享血条、周目、转阶段和实际扣血另算。','Single precision, truncated. Shared bars, NG scaling, transitions and damage are separate.')+'</small></details>'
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
 const x=B.items[c.weapon],key=(c.two?'2h ':'1h ')+m[0]
 return !!(m.ammo||[33,57,61].includes(x.typ)||/待核|估算/.test(x.check29?.[key]||'')||x.moves28?.[key])
}
function gap32(){return '<label>'+tx30('新增步骤间隔（秒）','New step gap (s)')+'<input type="number" min=".05" max="60" step=".05" value="'+draft31.gap+'" onchange="draft31.gap=F.nextGap32=Math.max(.05,Math.min(60,+this.value||1));saveFight()"></label>'}
function compare32(saved,e){
 const t=tx30
 if(!saved.length)return ''
 return '<details><summary>'+t('按当前目标对比已存组合','Compare saved sequences on current target')+'</summary>'+table([t('名称','Name'),t('直伤','Damage'),t('削韧','Stance'),'s','DPS',t('提示','Notes')],saved.map(o=>{
 const a=calculate31(o.steps,e)
 return [esc(o.name),a.missing?'—':a.hp,a.noSt?'—':a.st,a.elapsed,a.missing||!a.elapsed?'—':round(a.hp/a.elapsed),a.limited?t('需求不足','Requirements'):a.estimate?t('含估算','Estimate'):'—']
 }))+'</details>'
}
function timeline32(arr,e,a){
 const t=tx30,stats=compute(b),rows=[],totals=Array(7).fill(0),seen=new Set()
 let fp=0,sp=0,next=0,partialFP=false,partialSP=false,stance=0,last=null,risk=false,hp=e.hp
 const bars=arr.map((s,i)=>'<span title="'+esc(stepTitle31(s))+'" style="flex:'+s.reps*s.gap+'">'+(i+1)+'</span>').join('')
 for(const [i,s]of arr.entries()){
  const w=B.items[s.weapon],m=s.kind==='weapon'&&!s.ammo?B.moves[w.mv]?.[s.two?'2h':'1h']?.find(m=>m[0]===s.move):null
  const spell=s.kind==='spell'?book[s.spell]:null
  const spendFP=spell?spell.spell[3]:s.kind==='weapon'?0:null
  const spendSP=spell?(s.charged&&B.items[s.spell].charge25||spell.spell[4]):m?.[5]||null
  let notes=new Set(),cost=(cost)=>cost==null?'—':round(cost*s.reps)
  if(spendFP==null)partialFP=true;else fp+=spendFP*s.reps
  if(spendSP==null)partialSP=true;else sp+=spendSP*s.reps
  for(let j=0;j<s.reps;j++){
   const phase=phase32(e,hp),v=roll31(s,phase,(+b.time||0)+next);if(phase.part32)notes.add(t("阶段 ","Phase ")+phase.part32)
   if(v?.[0]!=null&&hp!=null)hp=Math.max(0,hp-v[0]);else hp=null
   if(v?.[1]>0){
    if(last!=null&&e.delay>0&&next-last>=e.delay){risk=true;notes.add(t('可能恢复架势','Recovery possible'))}
    stance+=v[1];last=next
    if(e.poise>0&&stance>=e.poise){notes.add(t('达到理论失衡阈值','Stance threshold'));stance=0}
   }
   for(const msg of v?.[4]?.warnings||[])if(msg.includes('已结束')&&!seen.has(msg)){seen.add(msg);notes.add(next+'s '+(EN30?msg.replace('已结束','expired'):msg))}
   if(m&&v?.[4]&&F.cycle===1)v[4].data.slice(5,12).forEach((n,k)=>{
    const limit=Number(String(e.res[k]).replaceAll(',',''))
    if(n>0&&limit>0){const prev=totals[k];totals[k]+=n*m[1].length
     if(prev<limit&&totals[k]>=limit)notes.add(t(elements[k+5],['Poison','Rot','Bleed','Frost','Sleep','Madness','Death'][k])+' ≥ '+limit)}
   })
   next=round(next+s.gap)
  }
  if(a.rows[i].invalid)notes.add(t('需求不足','Requirements unmet'))
  rows.push([i+1,a.rows[i].start+'–'+next,esc(stepTitle31(s)),cost(spendFP),cost(spendSP),hp??'—',esc([...notes].join(' · ')||'—')])
 }
 const meter=(value,max,partial)=>(partial?'≥ ':'')+round(value)+' / '+max+(value>max?' ⚠':'')
 return '<h3>'+t('组合时间轴 · 资源预算','Timeline · resource budget')+'</h3><div class="track32">'+bars+'</div><p>FP '+meter(fp,stats.fp,partialFP)+'　'+t('精力','Stamina')+' '+meter(sp,stats.sp,partialSP)+'</p>'+
 table(['#','s',t('动作','Move'),'FP',t('精力','Stamina'),'HP',t('提示','Notes')],rows)+
 '<small>'+t('按一次施法或动作计费，不扣除恢复。缺失段显示 —，≥ 为已知下限。限时增益按起手检查。失衡按无恢复累计，超过延迟仅提示。异常仅估算一周目普通近战每段 100% 面板累积，不计衰减与抗性增长。','Per cast or action, without recovery. Missing costs use — and lower bounds use ≥. Buffs checked at action start. Stance assumes no recovery. NG melee status uses 100% per hit with no decay or resistance growth.')+'</small>'+
 (risk?'<p class="warn">'+t('动作间隔可能让目标恢复架势，失衡结论待核。','Stance recovery may invalidate the estimate.')+'</p>':'')+
 '<p>'+totals.map((n,i)=>n?t(elements[i+5],['Poison','Rot','Bleed','Frost','Sleep','Madness','Death'][i])+' '+round(n)+' / '+esc(e.res[i]):'').filter(Boolean).join(' · ')+'</p>'
}

function phase32(e,remaining){
 if(!e.phase29?.[0].includes('共享')||remaining==null)return e
 const [i,j]=shared32(e.id),first=targets.find(t=>+t.id===i),scale=F.cycle>1&&first.ng?first.ng[0]*B.ng[F.cycle-2][0]:1
 const boundary=e.maximum-Math.floor(first.hp*scale)+(i===47200070?1:0)
 const part=remaining<=boundary?2:1
 const t=part===1?first:targets.find(t=>+t.id===j)
 const def=F.cycle>1&&t.ng?t.ng[1]*B.ng[F.cycle-2][1]:1
 return {...e,part32:part,cut:t.cut,d:t.d.map(v=>Math.round(v*def))}
}
function stack32(i,s){
 return '<select aria-label="'+tx30('连击档位','Stack tier')+'" onchange="changeStep31('+i+',&quot;stack32&quot;,this.value)">'+[-1,0,1,2,3].map(k=>opt(k,k<0?tx30('随配装','Build'):k,s.stack32??-1)).join('')+'</select>'
}
function timerPanel32(){
 const t=tx30,items=[...b.armor,...b.tal,...b.mix,b.aura,b.body,b.coat].filter(Boolean)
 const out=items.map(id=>{
 const o=book[id],x=B.items[id],seconds=['A8230','P680000'].includes(id)?20:o.effect?.effectEndurance||x?.duration
 if(!seconds||id==='A8230'&&!b.crit||id==='P680000'&&!b.blood)return ''
 const remain=round(seconds*(b.tal.includes('A3060')&&(o.spell||x?.enchant)?1.3:1)-b.time)
 return esc(item31(id))+' · '+(remain>0?remain+' s':t('已结束','Expired'))
 }).filter(Boolean)
 return out.length?'<p data-native>'+t('起手时限时效果剩余','Timed effects at start')+' · '+out.join(' / ')+'</p>':''
}

