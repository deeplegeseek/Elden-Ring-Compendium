
// Each reachable node is visited once. One creation per edge is hypothetical, not a hit cap.
function branches47(base,g){
 const graph=base.graph,root=base.root47
 const seen=new Set(),queue=[[+root,1]],rows=[]
 while(queue.length){
  const [id,parent]=queue.shift(),q=graph[id]
  if(!q||seen.has(id))continue
  seen.add(id)
  const count=parent*Math.max(1,q.numShoot)
  if(id===g.bullet||g.id>1&&q.atkId_Bullet===g.id)rows.push({id,count,q})
  for(const next of [q.HitBulletID,q.intervalCreateBulletId])if(next>0)queue.push([next,count])
 }
 return rows
}
function volleyLabel47(base,g){
 const t=tx30,rows=branches47(base,g),n=rows.reduce((a,r)=>a+r.count,0)
 return rows.length>1?t('同攻击节点折算 ','Same attack estimate ')+rows.map(r=>r.count).join('+')+'='+n:t('单批生成 ','Volley ')+n
}
function hitValue47(g,n){
 const key=good45(F).bullet
 if(key===g)F.contacts45=n
 else {F.more46??={};F.more46[g]=n}
 fight()
}
function branchesUI47(base,g,primary){
 const t=tx30,rows=branches47(base,g)
 let h='<p>'+volleyLabel47(base,g)+'</p>'
 if(rows.length>1){
  h+='<details><summary>'+t('分支生成数和实际命中','Branch counts and assumed hits')+'</summary><small>'+t('按每条生成路径触发一次折算，父子弹可能互斥或共享判定。可填各支命中并合并，保存时只保留合计。','One trigger per edge. Branches may be exclusive or share a hit limit. Only the combined hit count is saved.')+'</small>'
  h+=table(['Bullet',t('生成参数','Spawn setting'),t('路径折算','Path estimate'),t('手填命中','Assumed hits')],rows.map(x=>[x.id,x.q.numShoot,x.count,'<input type="number" min="0" max="99" value="0" data-contact47>']))
  h+=btn(t('采用以上命中合计','Use summed hits'),'sum47(this,'+g.bullet+','+primary+')')+'</details>'
 }
 const used=new Set()
 for(const {id,q} of rows){
  const span=q.dmgHitRecordLifeTime
  if(!(q.life>0&&span>0&&q.life>=span*2))continue
  const n=Math.floor(q.life/span+1e-6)
  if(used.has(n))continue
  used.add(n)
  const gross=g.source[0].map((x,i)=>x?t(elements[i+5],names33[i])+' '+x+' × '+n+' = '+x*n:'').filter(Boolean).join(' · ')
  h+='<p>#'+id+' · '+q.life+' s ÷ '+span+' s · '+t('假设接触 1–','Assumed contacts 1–')+n+'</p><small>'+t('按寿命与命中记录保留时间推算，实际触发间隔未核实。','Lifetime divided by hit record duration. Actual ticks unverified.')+(gross?t(' 毛累积（未扣恢复、未计感应） ',' Gross buildup before recovery and Arcane ')+gross:'')+'</small>'
  if(n<=99)h+=btn(t('单次接触','One contact'),primary?'F.contacts45=1;fight()':'hitValue47('+g.bullet+',1)')+' '+btn(t('按窗口试算','Estimate window')+' ×'+n,primary?'F.contacts45='+n+';fight()':'hitValue47('+g.bullet+','+n+')')
 }
 return h
}
function sum47(button,bullet,primary){
 const count=[...button.closest('details').querySelectorAll('[data-contact47]')].reduce((s,x)=>s+Math.max(0,Math.floor(+x.value)),0)
 if(count>99||primary&&!count)return toast(tx30('所选段填 1–99 次，其他段填 0–99 次','Use 1–99 hits for the primary and 0–99 for other hits'))
 hitValue47(bullet,count)
}
function detail47(e,key){
 const t=tx30,rows=groups46(F).map(([x,n])=>{
  const d=throw44(b,e,key,x)
  return ['#'+x.bullet,d.hp+' × '+n,d.hp*n,round(d.st*n),'×'+d.jar,'×'+d.smith]
 })
 let h=rows.length>1?table([t('命中段','Branch'),t('直伤 × 次数','Hit × count'),t('直伤小计','Direct'),t('削韧小计','Stance'),t('友好壶','Companion Jar'),t('锻造术','Smithing')],rows):''
 if(key==='G2002030')h+=t('喟叹者面具首次使用只变身。这里按已经变身后再次使用的头槌计算。','First use transforms only. Estimates the headbutt when already transformed.')
 if(key==='G2001710')h+=t('龙飨鱼叉按本机目标弱点计算，当前倍率 ×','Target weakness applied to harpoon ×')+(e.harpoon47||1)+t('。弱点 D ×1.5，C ×1.2。蓄力和距离衰减未计。',' (D ×1.5, C ×1.2). Charge and distance excluded.')
 if(['G2003130','G2003140'].includes(key))h+=t('生成物可能共用命中判定。默认只算一次命中。','Spawned objects may share a hit limit. Defaults to one hit.')
 if(['G640','G2000740'].includes(key))h+=t('「托莉娜的微笑」按配装中的手动触发状态计算，不因本次累积自动生效。','St. Trina’s Smile uses the manual equipment trigger. Buildup does not activate it automatically.')
 return h?'<div class="scope42">'+h+'</div>':''
}
function wheelHint47(s){
 const t=tx30,low=B.noFP25[1039]
 if(!s.parts?.length||s.parts.some(([z])=>!B.skills[1039][2].some(r=>r[0]===z[0]&&r[1]===z[1])))return t('旧命中段失效，请重选旋转刺轮','Reselect obsolete Spinning Wheel hits')
 const n=s.parts.filter(([z])=>low.includes(z[0])).length
 return n===s.parts.length?t('请切换到 FP 不足，重选命中段并替换此步','Switch to low FP, reselect hits and replace this step'):n?t('请将 FP 充足与不足拆成两步','Split normal and low FP hits into separate steps'):t('请切换到 FP 充足并替换此步','Switch to normal FP and replace this step')
}

