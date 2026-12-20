function stage29(e,scale){
 const [label,reason,[base,ix]]=e.phase29
 const maximum=Math.floor(base*scale),record=Math.floor(e.hp*scale)
 const shared=label.includes('共享'),flower=label.includes('独立'),rot=e.id==='21202056'
 const key=e.id+'_'+F.cycle
 const percent=F.phasePercent?.[key]??(rot?80:100)
 const hp=Math.max(1,Math.floor(maximum*percent/100))
 const start=shared&&ix===1&&percent===100?'未指定剩余量，按满条试算':percent+'%'
 const control=sel('本次模拟生命占比', [...new Set([100,80,70,60,50,40,30,20,10,percent])].map(v=>opt(v,v+'%',percent)).join(''),'F.phasePercent??={};F.phasePercent["'+key+'"]=+this.value;saveFight();go(page)')
 const numbers=flower?'一周目三阶段上限 7,560 / 13,608 / 12,403。触发阶段扣血时可选 70%。':shared?'每个阶段沿用同一总血条，切勿相加。':rot?'按 80% 估计时一周目为 14,778。':''
 return {hp,maximum,stageHtml:'<h3>'+label+'</h3><small>'+esc(reason)+' '+numbers+'</small><p>阶段记录 '+record+' · 血条上限 '+maximum+' · '+start+'</p>'+control}
}
function evidence29(e){
 return (e.stageHtml||'')+[e.hp29,e.def29,e.ng29,e.sa29].filter(Boolean).map(s=>'<p class="'+(s.includes('待核')?'warn':'gold')+'">'+esc(s)+'</p>').join('')
}
function audit29(){
 const categories=[...new Set(B.ledger29.map(r=>r[0]))]
 pop('<h2>2.7 数据核验</h2><small>按记录统计，同一对象可能涉及多个字段。已核限于列出的本机参数。76 条倍率总和差异与 14 条段序差异分列。来源为本机 1.17.3 和 Fextralife Motion Values。</small>'+sel('核验状态',['待核','已核','全部'].map(s=>opt(s,s,'待核')).join(''),'filter29.state=this.value;rows29()')+sel('分类',['全部',...categories].map(s=>opt(s,s,'全部')).join(''),'filter29.kind=this.value;rows29()')+'<input type="search" placeholder="名称、编号或证据" oninput="filter29.q=this.value;rows29()"><div id="ledger29"></div>')
 filter29={state:'待核',kind:'全部',q:''};rows29()
}
let filter29
function rows29(){
 const rows=B.ledger29.filter(([kind,name,state,why])=>(filter29.kind==='全部'||filter29.kind===kind)&&(filter29.state==='全部'||filter29.state===state)&&fmt(name+why).includes(fmt(filter29.q)))
 $('#ledger29').innerHTML='<p>'+rows.length+' 条</p>'+rows.map(([k,n,s,d])=>'<details><summary>'+esc(k+' · '+n+' · '+s)+'</summary><p>'+esc(d)+'</p></details>').join('')
}
function shot29(c){
 const type=B.items[c.weapon].ammo29
 const ids=Object.keys(B.ammo29).filter(id=>B.ammo29[id][0]===type)
 const id=ids.includes(F.ammo)?F.ammo:ids[0]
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
 if(!e.phase29||F.mode!=='weapon')return ''
 const group=[[47600050,47601050],[47200070,47210070],[21200056,21202056],[52300096,52300296,52300396],[52300196,52300496,52300596]].find(g=>g.includes(+e.id))
 if(!group)return ''
 const move=available(b).find(m=>m[0]===F.move)
 if(!move)return ''
 const shared=e.phase29[0].includes('共享')
 let rest=0
 const rows=group.map((id,i)=>{
  const t=targets.find(o=>+o.id===id),ng=F.cycle===1?null:t.ng,c=B.ng[F.cycle-2]
  const scale=ng?ng[0]*c[0]:1
  const state=stage29(t,scale)
  const calc=calcWeapon(b,{...e,d:t.d.map(v=>ng?Math.round(v*ng[1]*c[1]):v),cut:t.cut},move)
  const damage=sumHits(calc.hits)
  let hp=state.hp
  if(shared){
   if(!i){hp=Math.floor(t.hp*scale)-(id===47200070?1:0);rest=state.maximum-hp}
   else hp=rest
  }
  return [i+1,hp,damage,damage?Math.ceil(hp/damage):null]
 })
 return '<h3>整场试算 · 同一武器动作</h3><small>'+(shared?'独立于上方百分比。按第一阶段实体的生命门槛分摊共享血条，后阶段取余额。':'各阶段使用对应记录的模拟占比。')+'不跨阶段结转溢出，不计恢复、部位与过场扣血，结果待核。</small>'+table(['阶段','预计需扣','单次直伤','动作数'],rows.map(r=>r.map(v=>v??'—')))+'<p>总计 '+rows.reduce((n,r)=>n+r[1],0)+' HP · '+(rows.every(r=>r[3])?rows.reduce((n,r)=>n+r[3],0):'待核')+' 次动作</p>'
}
