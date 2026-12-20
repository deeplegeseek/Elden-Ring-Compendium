function loot32(){
 const p=doc?.profiles?.[char.selectedIndex]
 if(!p)return
 const dialog=el('ledger32'),en=localStorage.getItem('desk.locale')==='en',t=(z,e)=>en?e:z
 dialog.replaceChildren()
 const close=document.createElement('button');close.textContent=t('关闭','Close');close.onclick=()=>dialog.close();dialog.append(close)
 const title=document.createElement('h2');title.textContent=t('当前角色 · 四层固定拾取','Fixed pickups · current character');dialog.append(title)
 const by=document.createElement('select')
 for(const [key,z,e]of [['master','地图层','Layer'],['cat','物品类别','Category'],['map','地图编号','Map ID']])by.add(new Option(t(z,e),key))
 dialog.append(by)
 const box=document.createElement('div');dialog.append(box)
 function render(){
  const rows=new Map(),reasons=[0,0,0],total=t('全部','All')
  doc.markers.forEach((m,i)=>{
   const s=p.states[i],k=m[by.value]||'—'
   const idx=s==='已拾取'?0:s==='未拾取'?1:2
   if(idx===2)reasons[m.multi?0:m.flag===11007850?1:2]++
   for(const key of [total,by.value==='master'?(en?k:layerNames[k]):k]){
    if(!rows.has(key))rows.set(key,[0,0,0])
    rows.get(key)[idx]++
   }
  })
  const table=document.createElement('table');table.style.cssText='width:100%;text-align:right;border-spacing:12px 6px'
  function insert(cols){const tr=table.insertRow();for(const v of cols)tr.insertCell().textContent=v}
  insert([t('分组','Group'),t('总计','Total'),t('已拾取','Taken'),t('遗漏','Missing'),t('未知','Unknown'),t('可判定完成率','Known %')])
  for(const [k,[a,b,c]] of rows)insert([k,a+b+c,a,b,c,a+b?(100*a/(a+b)).toFixed(1)+'%':'—'])
  const note=document.createElement('p')
  note.textContent=t('未知不计入分母。多点共用 / 共享旗标 / 其他读取限制分别为 ','Unknowns excluded. Multiple placements / shared flag / other unknowns ')+reasons.join(' / ')+t('。事件旗标未逐点实测，任务与随机掉落不在统计内。',' · Flags not playtested. Excludes quests and random drops.')
  box.replaceChildren(note,table)
 }
 by.onchange=render;render();dialog.showModal()
}
