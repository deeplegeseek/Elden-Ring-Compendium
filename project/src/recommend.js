function gearSuggest(){
 const c=structuredClone(b),e=target(),mage=F.mode==='spell',m=available(c).find(v=>v[0]===F.move)
 if(mage&&!B.items[F.spell].segments.length||!mage&&!m)return toast('请选择已解析直接伤害的招式')
 const score=x=>{
  const res=mage?castSpell(x,e):calcWeapon(x,e,m)
  if(res.r.ratio>=.7||res.lack||!mage&&res.r.lack.length)return -1
  return sumHits(res.hits)
 }
 const before=score(c)
 for(const [key,t,n] of [['tal','护符',4],['mix','灵药',2]]){
  const list=all.filter(o=>o.t===t),saved=list.filter(o=>fav.includes(o.id)),pool=saved.length?saved:list
  c[key]=Array(n).fill('')
  for(let i=0;i<n;i++){
   let best=score(c),pick=''
   for(const o of pool){
    if(c[key].some(k=>k&&(o.id===k||key==='tal'&&o.group===book[k].group)))continue
    c[key][i]=o.id
    const v=score(c)
    if(v>best){pick=o.id;best=v}
    c[key][i]=''
   }
   c[key][i]=pick
  }
 }
 const after=score(c)
 if(after<0)return toast('当前能力或负重不满足条件，请先调整装备与加点')
 proposed=c
 pop('<h2>护符与灵药建议</h2><p>按本次动作、当前触发条件和增益时间逐槽筛选，要求负重低于 70%。已收藏的类别只使用收藏项。只选能继续提升预估直伤的物品，未优化生存能力和副作用。</p><p>'+[...c.tal,...c.mix].filter(Boolean).map(k=>esc(book[k].n)).join('　')+'</p><h3>预计直伤 '+(before<0?'条件不足':before)+' → '+after+'</h3>'+btn('采用建议','b=proposed;dlg.close();fight()','primary'))
}
