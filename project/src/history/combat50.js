function boss50(e){return /\[boss\]/i.test(e.n||'')||!!shared32(e.id)||!!bars34(e)}
function decay50(k){return (F.autoDecay34??!F.decay33)?B.rules34.decay[k]:(+F.decay33||0)}
function capped50(g){return g.bullet===10306001}
function count50(g,n){return capped50(g)?Math.min(1,n):n}
function timeline50(a){
 const t=tx30
 let h=''
 if(a.built43[4]||F.wake49)h+='<label data-native><input type="checkbox" '+(F.wake49?'checked':'')+' onchange="F.wake49=this.checked;fight()">'+t('永眠实验 · 可睡 Boss 首次受直伤后假设保护 5 秒。到时重置模拟量表，不保证苏醒或允许处决。','Eternal sleep scenario · susceptible bosses get 5 s protection from first direct hit. Resets modeled gauge only. No guaranteed wake or critical.')+'</label>'
 if(a.trace50.length)h+='<details data-native open><summary>'+t('接触与触发时点（估算）','Estimated contact and trigger times')+'</summary>'+table(['s',t('状态','Status')],a.trace50.slice(0,120))+(a.trace50.length>120?t('仅显示前 120 条','First 120 entries shown'):'')+'</details>'
 return h
}
function window50(g,n,span){
 const t=tx30
 return g.source[0].map((power,k)=>{
  if(!power||![0,4].includes(k))return ''
  const v=power*n-decay50(k)*span*(n-1)
  return t(' · 未触发前扣恢复约 ',' · Before procs, net estimate ')+round(Math.max(power,v))+t('（首末接触相隔 ',' (first to last ')+round(span*(n-1))+' s)'
 }).join('')
}
