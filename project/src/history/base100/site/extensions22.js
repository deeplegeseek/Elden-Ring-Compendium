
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
 if(alts.length)html+='<h3>另一组判定</h3><small>分支触发条件未证实，可单独比较。此组不加入默认伤害。</small>'+table(['攻击 ID','倍率 %','削韧','直伤'],alts.map(([id,m,sa,t,base])=>[id,m.join('/'),sa,base.some(Boolean)||!t?'待核':sumHits(calcWeapon(b,e,[move[0],[m[0]],t,0,0,0,['',[[id,m,sa,t]]]]).hits)]))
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
  return [kind,id,hit?sumHits([hit]):'未定',round(sa*(calc.r.mul.saAttackPowerRate||1)),hit?hitInput(i,start):'—']
 })
 return html+'<h3>自选命中组合</h3><small>下表单独计算。后续弹可能替代初击或共用命中限制，默认 0 次。按实际命中填写，不叠加到右侧标准动作。</small>'+table(['来源','攻击 ID','单次直伤','削韧','次数'],rows)+'<p class="gold">组合直伤 '+total+'　削韧 '+round(stance*(calc.r.mul.saAttackPowerRate||1))+'</p>'
}
function cyclePanel(e,r){
 const cycles=B.cycles[F.spell]
 if(!cycles)return ''
 selectScenario('spell/'+F.spell)
 const seconds=scenario.seconds??cycles[0][1]
 return '<h3>持续效果估算</h3><label>观察时长（秒）<input type="number" min="0" step="0.1" value="'+seconds+'" onchange="scenario.seconds=Math.max(0,+this.value);fight()"></label>'+cycles.map(([kind,duration,gap,fixed,pct,id])=>{
  const max=kind==='恢复'?r.hp:e.hp, n=Math.floor((Math.min(duration,seconds)+1e-7)/gap)
  return '<p>'+kind+' · #'+id+'　'+duration+' 秒，每 '+gap+' 秒 '+fixed+(pct?' + 最大生命 '+pct+'%':'')+'。按 '+max+' 生命估算，'+n+' 次共 '+Math.floor(n*(fixed+max*pct/100))+' HP。</p>'
 }).join('')+'<small>按完整间隔估算一次效果，不计反复刷新、逐跳取整和溢出。毒与腐败需先触发。区域效果按单次附着显示。独立于直伤。</small>'
}
function skillView(e){
 const weapon=B.items[b.weapon],id=(B.items[b.ash]||weapon).skillId,skill=B.skills[id]
 const [v,sa,p1,p2]=weapon.weaponFields||[]
 const raw=F.mode==='events'
 const keys=Object.keys(B.dlcEvents)
 if(!keys.includes(F.anim))F.anim=keys[0]
 const title=raw?'DLC 动画事件':skill?.[0]||book[b.weapon].art||'未匹配战技'
 let html='<h2>'+esc(title)+'</h2><p>'+esc(book[b.weapon].n)+' +'+b.up+'</p>'
 if(raw)html+=sel('动画编号',keys.map(k=>opt(k,k,F.anim)).join(''),'F.anim=this.value;fight()')+'<small>按本机动画判定号检索。未确认动画名称与当前装备的关联，仅供参数对照。</small>'
 else if(skill)html+='<p>FP　'+skill[1].map((n,i)=>n<0?'':['L2','R1','R2','L1'][i]+' '+n).filter(Boolean).join('　')+'</p>'
 const allRows=raw?B.dlcEvents[F.anim]:skill?.[2]||[]
 const filter=([h])=>[0,v,Math.floor(v/100)*100].includes(Math.floor(h/1000)%10000)
 const applicable=allRows.filter(filter)
 const rows=raw?applicable:applicable.filter((z,i)=>applicable.findIndex(x=>x[0]===z[0]&&x[1]===z[1])===i)
 if(applicable.length>rows.length)html+='<small>同一行为下重复引用相同攻击参数的弹道已合并，列出首个弹号。</small>'
 if(!rows.length||v==null)return html+'<p>未找到适用于此装备的攻击参数。可在配装中更换武器或战灰。</p>'
 selectScenario([F.mode,b.weapon,b.ash,raw?F.anim:id].join('/'))
 const r=compute({...b,action:-1}),boost=raw?1:b.tal.includes('A1231')?1.15:b.tal.includes('A1230')?1.1:1
 let total=0,st=0,unknown=false
 const body=rows.map(([h,aid,m,base,at,rate,add,bullet,num,frame,j],i)=>{
  const type=[2,1,3,0][at===253?p1:at===252?p2:at]
  const stance=round((sa*rate*.01+add)*(r.mul.saAttackPowerRate||1))
  const can=!base.some(Boolean)&&m.some(Boolean)&&(type!=null||!m[0])
  const hit=can?sumHits([damage(e,r.dmg.map((a,k)=>a*m[k]*.01*boost),type??0)]):null
  const n=scenario[i]??0
  if(n&&!can)unknown=true
  total+=(hit||0)*n;st+=stance*n
  return [(raw?'帧 '+frame+' / '+j+'<br>':'精力 '+(B.costs[h]??'—')+'<br>')+h+'<br>'+aid,bullet?'弹 '+bullet+' × '+num:'本体',new Set(m).size===1?m[0]:m.join('/'),base.some(Boolean)?base.join('/'):'—',hit??'待核',stance,hitInput(i)]
 })
 return html+'<p class="gold">选中段直伤 '+(unknown?'含未定项，已知 '+total:total)+'　削韧 '+round(st)+'</p><small>按实际命中填写次数。各行可能是不同派生、无 FP 分支或同一弹道的不同阶段。'+(skill?.[3]&&!raw?'同名战技需核对攻击编号。':'')+'倍率和基础值按物理、魔力、火、雷、圣排列。仅纯面板倍率段估算直伤，独立基础值的强化与补正待核。战技标签参考 Smithbox，数值取自本机。</small>'+table(['行为 / 攻击 ID','来源','倍率 %','基础值','直伤','削韧','次数'],body)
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

