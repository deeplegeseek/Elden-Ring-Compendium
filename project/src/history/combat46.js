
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
 return Object.entries(s.more46).every(([id,n])=>[g,...g.alts].some(h=>String(h.bullet)===id&&h.bullet!==good45(s).bullet)&&Number.isInteger(n)&&n>=0&&n<=99)
}
function groups46(s){
 const base=B.goods44[s.goods44],first=good45(s)
 const out=[[first,s.contacts45||1]]
 for(const g of [base,...base.alts])if(g!==first&&s.more46?.[g.bullet])out.push([g,s.more46[g.bullet]])
 return out
}
function batch46(c,e,s){
 const hits=[];let hp=0,st=0,r,oil
 for(const [g,n]of groups46(s)){
  const v=throw44(c,e,s.goods44,g)
  r=v.r;hp+=v.hp*n;st+=v.st*n;oil||=g.oil
  for(let i=0;i<n;i++)hits.push([v.hp,v.firePower])
 }
 return {hp,st:round(st),r,hits,oil}
}
function goodsName46(s){
 const base=B.goods44[s.goods44]
 return item31(s.goods44)+' '+groups46(s).map(([g,n])=>(base.alts.length?'#'+g.bullet+' ':'')+'×'+n).join(' + ')+(s.kind==='goods'&&s.bullet45==null&&[340,470,2000340].includes(+s.goods44.slice(1))?tx30(' · 旧版初击无出血，可重选后续弹',' · Legacy initial hit, select swarm for bleed'):'')
}
function contactUI46(base,g,label){
 const t=tx30,q=base.graph[g.bullet],shots=volley46(base,g)
 let h=''
 if(shots>1)h+='<p>'+t('所选段单批发射数 ','Selected branch volley ')+shots+t('，实际命中请自行填写。',' · enter actual hits.')+'</p>'
 if(['G640','G2000740'].includes(F.goods44)&&q.dmgHitRecordLifeTime>0&&g.source[0][4]){
  const n=Math.floor(q.life/q.dmgHitRecordLifeTime+1e-6)
  h+='<p>'+t('烟雾每次接触基础睡眠累积 ','Base sleep buildup per contact ')+g.source[0][4]+t('。按持续时间估算约 1–',' · estimated 1–')+n+t(' 次，未计离开范围和命中限制。',' contacts before range and hit limits.')+'</p>'+btn(t('单次接触','One contact'),'F.contacts45=1;fight()')+' '+btn(t('按完整窗口估算','Use full window')+' ×'+n,'F.contacts45='+n+';fight()')
 }
 if(base.alts.length){
  const others=[base,...base.alts].filter(x=>x!==g)
  h+='<details '+(Object.values(F.more46||{}).some(Boolean)?'open':'')+'><summary>'+t('同一次使用的其他命中段','Other hits in this use')+'</summary><small>'+t('先算所选段，再按下列顺序计算。可能互斥的判定请保持 0。','Selected branch first, followed by these hits. Leave mutually exclusive hits at zero.')+'</small>'+others.map(x=>'<label>'+esc(label(x))+'<input type="number" min="0" max="99" value="'+(F.more46?.[x.bullet]||0)+'" onchange="F.more46??={};F.more46['+x.bullet+']=Math.max(0,Math.min(99,Math.floor(+this.value)));fight()"></label>').join('')+'</details>'
 }
 if(base.oil||base.alts.some(x=>x.oil))h+='<small>'+t('只有标注油膜的命中段能附油。','Only branches marked Oil apply oil.')+'</small>'
 if(['G340','G470','G2000340'].includes(F.goods44))h+='<small>'+t('初击与出血弹分开。出血弹每次累积 70，不附加初击削韧。','The swarm adds 70 bleed per hit, without the initial hit’s stance damage.')+'</small>'
 return h
}
function ruleUI46(a){
 const t=tx30
 let h=''
 if(steps31().some(s=>B.inherit45[s.art33])||F.last45)h+='<label><input type="checkbox" '+(F.last45?'checked':'')+' onchange="F.last45=this.checked;fight()">'+t('全组合 · 决心与侍王只强化同手末段（假设）','Entire sequence · last-hit-only hypothesis')+'</label><small>'+onceText46()+'</small>'
 if(a.oilBonus)h+='<p>'+t('油膜追加火伤（另计） +','Oil fire bonus (separate) +')+a.oilBonus+'</p>'
 if(bars34(target())||a.bars45>1||F.carry46)h+='<label><input type="checkbox" '+(F.carry46?'checked':'')+' onchange="F.carry46=this.checked;fight()">'+t('换独立血条时沿用异常和油膜（实验）','Carry status and oil across HP bars (experimental)')+'</label><small>'+t('默认重置。开启后沿用累积、触发档位、剩余持续伤害和油膜，持续伤害沿用触发时的数值。','Reset by default. Carry buildup, proc tiers, remaining ticks at their initial value and oil.')+'</small>'
 return h
}
function onceText46(){
 return F.last45?tx30('仅同手末段增伤，末段消耗','Last hit boosted and consumed per hand'):tx30('同手整招增伤，末段消耗','Whole move boosted per hand, consumed on final hit')
}
