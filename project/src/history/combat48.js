// Count each acyclic route. A shared child inherits all incoming multiplicities.
function branches47(base,g){
 const rows=new Map(),path=new Set()
 function visit(id,parent){
  const q=base.graph[id]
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
 const hint=/^W19\d{6}$/.test(id)?t('镰刀副手第 5 击未匹配，暂不计入。','Fifth offhand reaper hit unavailable.'):id==='W64520000'?t('咒剑士圆刃刀倒地刺击未匹配。','Ground stab unavailable for Curseblade’s Cirque.'):''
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
 if(key==='G2001710')h+=t('本机另有未收录进目标选单的弱点 NPC 编号数为 ','Weakness NPC IDs outside the target list: ')+Object.keys(B.weakMissing48).length
 if(Object.values(base.graph).some(x=>x.effects47.length))h+='<p>'+t('弹道参数中列出附加效果编号。只计入下方已列出的效果，未对全部编号模拟。','Projectile details list effect IDs. Only explicitly modeled effects are counted.')+'</p>'
 return h?'<div data-native class="scope42">'+h+'</div>':''
}
