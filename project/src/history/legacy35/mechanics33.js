function fp33(s){
 if(s.kind==='weapon')return 0
 if(s.kind==='spell')return book[s.spell].spell[3]
 if(s.low33)return null
 const costs=B.skills[s.art33]?.[1]
 if(!costs)return null
 const i=s.branch33??(costs.filter(x=>x>=0).length===1?costs.findIndex(x=>x>=0):-1)
 return costs[i]>=0?costs[i]:null
}
function choose33(s){
 if(!s?.parts)return ''
 const t=tx30,c=B.skills[s.art33]?.[1]||[]
 if(s.low33)return '<small>'+t('FP 不足分支，实际扣费待核','Low FP branch · cost pending')+'</small>'
 const k=c.filter(x=>x>=0).length===1?c.findIndex(x=>x>=0):-1
 s.branch33=k
 return sel(t('本步消耗分支','Cost per input'),opt(-1,t('待核','Unknown'),k)+c.map((x,i)=>x<0?'':opt(i,['L2','R1','R2','L1'][i]+' · '+x+' FP',k)).join(''),'draft31.branch33=+this.value')
}
function motion33(s){
 if(s.kind!=='weapon'||s.ammo)return null
 return B.moves[B.items[s.weapon].mv]?.[s.two?'2h':'1h']?.find(m=>m[0]===s.move)
}
function sp33(s,m){
 if(s.kind==='spell')return s.charged&&B.items[s.spell].charge25||book[s.spell].spell[4]
 if(s.parts){
 const ids=[...new Set(s.parts.map(([z])=>z[0]))]
 return ids.length===1?B.costs[ids[0]]??null:null
 }
 return m?.[5]??null
}
function trial33(e){
 const t=tx30
 return '<details data-native '+(F.settings33?'open':'')+' ontoggle="F.settings33=this.open"><summary>'+t('试算条件 · 可选假设','Optional assumptions')+'</summary><small>'+t('默认不衰减。恢复速度和连击规则仅用于比较假设，不代表游戏常数。每次普通近战按攻击段数计，跨档从下一动作生效，手动档位优先。','No decay by default. Rates and tiers are scenarios, not game constants. Melee segments affect the next action. Manual tiers override.')+'</small>'+
 [['regen33','延迟后架势恢复 / 秒','Stance recovery / s after delay'],['decay33','异常衰减 / 秒','Buildup decay / s'],['hits33','每档命中数，0 关闭','Hits per tier, 0 disables'],['reset33','连击清零间隔，0 关闭','Reset gap in s, 0 disables']].map(([k,z,en])=>'<label>'+t(z,en)+'<input type="number" min="0" max="9999" step="any" value="'+(+F[k]||0)+'" onchange="F.'+k+'=Math.min(9999,Math.max(0,+this.value||0));F.settings33=true;render31()"></label>').join('')+'<small>saRecoveryRate = '+e.mechanics33[0]+' · '+t('该字段单位未核，不直接当作每秒恢复量。','Unconfirmed units. Not treated as points per second.')+'</small></details>'
}
const names33=['Poison','Rot','Blood loss','Frost','Sleep','Madness','Death']
function limit33(e,k,count){
 if(F.cycle!==1)return null
 const first=Number(String(e.res[k]).replaceAll(',',''))
 if(!(first>0))return null
 if(!count)return first
 const row=B.res33[e.mechanics33[1][k]]
 return count<=5&&row&&row[count+4]===1?first+row[count-1]:null
}
function calculate31(arr,e){
 const t=tx30
 let elapsed=0,hp=0,st=0,missing=false,noSt=false,limited=false,estimate=false,chain=0,prev=null,last=null,gauge=0,breaks=0,fp=0,sp=0,partialFP=false,partialSP=false
 const stat=names33.map(()=>({n:0,v:0})),log=[]
 const rows=arr.map((s,i)=>{
  const start=elapsed,m=motion33(s),f=fp33(s),p=sp33(s,m)
  if(f==null)partialFP=true;else fp+=f*s.reps
  if(p==null)partialSP=true;else sp+=p*s.reps
  let hit=0,stance=0,bad=false,invalid=false,partial=false
  for(let n=0;n<s.reps;n++){
   const notes=[],phase=phase32(e,missing?null:e.hp-hp-hit)
   if(phase.part32)notes.push(t('阶段 ','Phase ')+phase.part32)
   if(F.reset33>0&&prev!=null&&elapsed-prev>=F.reset33)chain=0
   const tier=s.stack32>=0?s.stack32:F.hits33>=1?Math.min(3,Math.floor(chain/Math.floor(F.hits33))):b.stack||0
   const v=roll31({...s,stack32:tier},phase,(+b.time||0)+elapsed)
   if(v?.[0]==null)missing=bad=true;else hit+=v[0]
   if(v?.[1]==null)noSt=partial=true
   else{
    stance+=v[1]
    if(v[1]>0){
     if(last!=null&&e.delay>0&&elapsed-last>=e.delay){
      if(F.regen33>0)gauge=Math.max(0,gauge-F.regen33*(elapsed-last-e.delay))
      else notes.push(t('未扣回架势','No stance recovery applied'))
     }
     gauge+=v[1];last=elapsed
     if(e.poise>0&&gauge>=e.poise){breaks++;gauge=0;notes.push(t('理论失衡','Stance threshold'))}
    }
   }
   if(v?.[2]){limited=invalid=true;notes.push(t('需求不足','Requirements unmet'))}
   if(v?.[3]){estimate=true;notes.push(t('含估算','Estimate'))}
   for(const msg of v?.[4]?.warnings||[])if(msg.includes('已结束'))notes.push(EN30?'Buff expired':msg)
   if(m){
    chain+=m[1].length;prev=elapsed
    const rates=m.at(-1)
    if(Array.isArray(rates)&&rates.every(Number.isFinite)&&rates.length===m[1].length&&F.cycle===1){
     v?.[4]?.data.slice(5,12).forEach((power,k)=>{
      if(!(power>0))return
      const u=stat[k]
      u.v=Math.max(0,u.v-(+F.decay33||0)*(elapsed-(u.at??elapsed)));u.at=elapsed
      for(const rate of rates){
       const limit=limit33(e,k,u.n)
       if(!limit)break
       u.v+=power*rate/100
       if(u.v>=limit){u.n++;u.v=0;notes.push(t(elements[k+5],names33[k])+' #'+u.n+' ≥ '+round(limit))}
      }
     })
    }else notes.push(t('异常未计','Buildup excluded'))
   }
   log.push([i+1,elapsed,esc(stepTitle31(s)),tier,f??'—',p??'—',round(gauge),missing?'—':Math.max(0,e.hp-hp-hit),esc(notes.join(' · '))])
   elapsed=round(elapsed+s.gap)
  }
  hp+=hit;st+=stance
  return {start,hit:bad?null:hit,stance:partial?null:round(stance),invalid}
 })
 return {rows,hp,st:round(st),elapsed,missing,noSt,limited,estimate,stat,log,breaks,fp,sp,partialFP,partialSP}
}
function timeline32(arr,e,a){
 const t=tx30,r=compute(b),meter=(v,max,partial)=>(partial?'≥ ':'')+round(v)+' / '+max+(v>max?' ⚠':'')
 return '<h3>'+t('组合时间轴 · 参数估算','Timeline · parameter estimate')+'</h3>'+trial33(e)+'<p>FP '+meter(a.fp,r.fp,a.partialFP)+'　'+t('精力','Stamina')+' '+meter(a.sp,r.sp,a.partialSP)+'　'+t('理论失衡','Stance breaks')+' '+(a.noSt||!e.poise?'—':a.breaks)+'</p><div class="track32">'+arr.map((s,i)=>'<span style="flex:'+s.reps*s.gap+'">'+(i+1)+'</span>').join('')+'</div>'+
 table(['#','s',t('动作','Move'),t('档位','Tier'),'FP',t('精力','Stamina'),t('架势累积','Stance'), 'HP',t('提示','Notes')],a.log)+
 '<small>'+t('单次输入按一次计费，多弹命中不重复扣费。派生起手需分步添加。多行为精力、未知分支显示 —，≥ 仅为已知下限。未计资源恢复或减耗。','One input per action, not per projectile. Add openers separately. Multiple behaviors or unknown costs show —. ≥ is a lower bound. No discounts or resource regeneration.')+'</small><p>'+
 a.stat.map((u,k)=>u.at==null?'':t(elements[k+5],names33[k])+' × '+u.n+' · '+round(u.v)+' / '+(limit33(e,k,u.n)??'—')).filter(Boolean).join('　')+'</p><small>'+
 t('异常仅估算一周目近战，按本机逐段倍率。首阈值用资料记录，后续试用首阈值加对应档加点，非单位倍率或缺表停止。触发后清零，忽略锁定、免疫期和额外伤害。架势达到阈值按清零估算。','NG melee only, using local segment rates. Later thresholds use the recorded first threshold plus the corresponding flat adjustment. Unknown rates stop prediction. Reset at threshold. No lockouts or proc damage. Stance resets on break.')+'</small>'+
 '<details><summary>'+t('对照记录与模型边界','Comparison and limits')+'</summary><p>'+t('未实测。输入自己记录的同条件直伤查看偏差。敌方招式削韧和自身剩余强韧未匹配，无法判定一定抗打断。','Not playtested. Enter observed damage under identical conditions. Incoming poise damage and remaining poise are unknown.')+'</p>'+(a.missing?'':'<label>'+t('记录直伤','Observed damage')+'<input type="number" min="0" oninput="this.nextElementSibling.textContent=this.value?('+a.hp+'-Number(this.value)):String()"><b></b></label>'+t('差值为试算减记录','Difference = estimate minus observed'))+'</details>'
}
