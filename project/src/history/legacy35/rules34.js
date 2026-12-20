function bars34(e){
 return B.rules34.bars.find(g=>g.includes(+e.id))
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
 return '<details data-native '+(F.settings33?'open':'')+' ontoggle="F.settings33=this.open"><summary>'+t('自动计算与手动调整','Automatic rules and overrides')+'</summary>'+
 choice('autoDecay34','异常自然恢复 · 5 点/秒','Status decay · 5/s',!F.decay33)+((F.autoDecay34??!F.decay33)?'':num('decay33','手动衰减 / 秒','Manual decay / s'))+
 choice('autoStance34','架势恢复 · '+(e.auto34?'延迟后按 13 点/秒估算':'速率待核，暂不扣减'),'Stance recovery · '+(e.auto34?'estimate 13/s after delay':'unknown, excluded'),!F.regen33)+((F.autoStance34??!F.regen33)?'':num('regen33','手动恢复 / 秒','Manual recovery / s'))+
 choice('autoChain34','按本机攻击点数计算连击','Successive attacks by local points',!F.hits33)+((F.autoChain34??!F.hits33)?'':num('hits33','每档命中数，0 随配装','Hits per tier, 0 uses build')+num('reset33','清零间隔，0 关闭','Reset gap, 0 off'))+
 '<small>'+t('连击门槛 17 / 30 / 45 / 60，最后两档同倍率。普通近战每动作取一次最高点，点数衰减与 1.5 秒持续时间按参数估算。手动指定档位优先。','Thresholds 17 / 30 / 45 / 60. The last two share a bonus. One peak point award per melee action. Point loss and 1.5 s duration are estimates. Manual tiers override.')+'</small>'+
 (group?choice('autoBars34','血条耗尽后进入下一形态','Advance to next health bar',true)+'<small>'+group.map(id=>esc(targets.find(v=>+v.id===id)[EN30?'n':'z'])).join(' → ')+'</small>':'')+'</details>'
}
function badge34(e){
 const t=tx30,group=bars34(e)
 let msg=e.part32?t('共享血条 · 自动切换','Shared HP · automatic'):group?t('独立或重置血条 · 组合内按顺序推算','Sequential HP bars · sequence estimate'):t('单一实体 · 不推断额外阶段','Single record · no inferred transitions')
 if(e.boundary34)msg+=' ≤ '+round(e.boundary34*100)+'%'
 return '<p data-native class="gold">'+msg+'</p>'
}
function explanation34(r){
 const [status,key,name,label,why,ext,local,proof]=r,i=B.review28.indexOf(r)
 const summary=[['0,8','Humanoid lightning negation is 0% versus −25% on the NPC record. Transformation inheritance is unknown.'],['1,6','Armor ending in 09 is absent. Using the base 00 row reproduces the reference, but lookup behavior is unknown.'],['5,7','Missing hand armor row 160200. Excluding it reproduces the reference.'],['2,3,4,9,10,11,12','Character and starting gear match the map. All eight negations agree.'],['13,14,15,18,19,20,21,22,23,29','Overlapping attack windows. Listed by start frame. Contact order is unverified.'],['16,17','Group 1421 lacks this hit. The generic row is provisional.'],['24,25,26,27','Attack 2200141 has zero physical motion value. Additional effects require verification.'],['28,30,31','Local final hit uses 80% and 8.25 stance damage. Origin of the 100% and 5 reference is unknown.'],['32','Local and Eldenpedia stamina cost 29. Fextralife lists 31.'],['33','Local stamina cost 32 normal, 42 charged. The reference does not distinguish them.'],['34','Local and Eldenpedia stamina costs 29 / 38. The other reference differs.'],['35','The effect chain and the reported 3.2 s explosion delay use different timing evidence. Trigger time is unverified.']].find(([ids])=>ids.split(',').includes(String(i)))?.[1]
 const title=book[key]?.en||targets.find(e=>e.id===key)?.n||key
 return '<details data-native><summary>'+esc([{'参数已核':'Parameters checked','机制待核':'Mechanism pending','来源待核':'Source pending'}[status],title,label.split(/[一-龥]/)[0]].join(' · '))+'</summary><p>'+esc(summary)+'</p><details><summary>Original evidence · '+esc(key)+'</summary><p>'+esc([name,label,why,ext,local,proof].join(' · '))+'</p></details></details>'
}
