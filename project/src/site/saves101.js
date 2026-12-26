// Character and inventory references stay in this page's memory, outside all backups.
let owned101=new Set(),onlyOwned101=false
function importSave101(){
 return btn(tx30('从存档导入角色','Import character'),'characterDialog101()')
}
async function characterDialog101(){
 const t=tx30
 pop('<article data-native id="save101"><h2>'+t('从存档导入角色','Import character')+'</h2><p>'+t('只读本机存档，导入出身和八项属性。保留当前装备。','Read a local save. Import origin and stats, keeping your loadout.')+'</p><label>'+t('选择或更换存档副本','Select or replace save copy')+'<input type="file" accept=".sl2,.bak"></label><p role="status"></p><div></div></article>')
 const box=document.getElementById('save101'),file=box.querySelector('input'),state=box.querySelector('[role=status]'),list=box.querySelector('div')
 async function read(save){
  file.disabled=true
  state.textContent=t('正在读取…','Reading…')
  list.replaceChildren()
  try{
   if(save){
    if(!save.size||save.size>64*1024*1024)throw Error('size')
    const response=await fetch('/api/select-save',{method:'POST',headers:{'Content-Type':'application/octet-stream'},body:save})
    if(!response.ok)throw Error('upload')
    owned101.clear();onlyOwned101=false;armorPref101.bag=false
   }
   const r=await fetch('/api/save/characters',{cache:'no-store'})
   if(!r.ok)throw Error('profiles')
   const {profiles,snapshot}=await r.json()
   state.textContent=!profiles.length?t('请选择 ER0000.sl2 或其副本。','Choose ER0000.sl2 or a copy.'):snapshot?t('正在使用所选副本。游戏进度更新后，请重新选择文件。','Using the selected copy. Choose it again to refresh.'):''
   for(const p of profiles){
    const row=document.createElement('section'),head=document.createElement('strong')
    head.textContent='#'+p.slot+' · '+p.name+' · Lv. '+p.level;row.append(head)
    const ok=!p.error&&Array.isArray(p.stats)&&p.stats.length===8&&DB.stats[p.origin]&&p.stats.every((n,i)=>Number.isInteger(n)&&n>=DB.stats[p.origin][i]&&n<=99)&&p.stats.reduce((a,n)=>a+n,0)===79+p.level
    if(!ok){row.append(document.createElement('br'),t('未能核实该角色属性，已停用导入。','Cannot verify stats. Import unavailable.'));list.append(row);continue}
    const ids=new Set((p.owned||[]).filter(id=>book[id]))
    const info=document.createElement('p')
    info.textContent=className101(p.origin)+' · '+p.stats.join(' / ')+' · '+(ids.size?t('随身已识别 ','Recognized in bag ')+ids.size:t('未识别随身物品','Bag unavailable'))
    const apply=document.createElement('button');apply.className='primary';apply.textContent=t('应用加点与随身清单','Apply stats and bag')
    apply.onclick=()=>{
     owned101=ids;onlyOwned101=false;armorPref101.bag=false
     b.origin=p.origin;b.stats=p.stats.slice()
     dlg.close();update();toast(t('已导入加点。战斗推荐可按随身清单筛选。','Stats imported. Filter battle suggestions by inventory.'))
    }
    row.append(info,apply);list.append(row)
   }
  }catch{state.textContent=t('无法读取。请在桌面版选择有效的原版 PC 存档副本。','Open the desktop app and choose a valid PC save copy.')}
  finally{file.value='';file.disabled=false}
 }
 file.onchange=()=>{if(file.files.length)read(file.files[0])}
 await read()
}
function poolNote101(){
 const t=tx30
 return (onlyOwned101?t('仅按已导入的随身物品种类，武器按当前手强化等级试算，不检查数量与实际质变。','Imported bag types only, at the selected upgrade. Counts and actual affinities are not checked.'):F.full32?t('全库候选，武器按满强化。','All candidates at maximum weapon upgrade.'):t('候选限当前装备与收藏。','Equipped and favorite items.'))+t(' 要求负重低于 70%，以直伤为准。',' Load below 70%, ranked by direct damage.')
}
function ownedFilter101(){
 const t=tx30
 return '<div data-native>'+sel(t('装备推荐范围','Recommendation pool'),opt('fav',t('当前装备和收藏','Equipped and favorite'),onlyOwned101?'bag':F.full32?'all':'fav')+opt('all',t('全库 · 武器满强化','All · max upgrade'),!onlyOwned101&&F.full32?'all':'')+(owned101.size?opt('bag',t('仅导入角色随身物品','Imported bag only'),onlyOwned101?'bag':''):''),"onlyOwned101=this.value==='bag';F.full32=this.value==='all';saveFight();this.closest('div').querySelector('small').textContent=poolNote101()")+'<small>'+poolNote101()+'</small></div>'
}
// IDs are from runtime/resources/atlas/app/mapD.js. One location can give two items.
const collection101=[
 ['幽影树碎片','Scadutree fragments',[655417,655416,655418,655420,655419,655511,655621,655595,655487,655641,655347,655655,655649,655205,658994,655821,655751,655206,655428,655041,658932,654915,658999,659077,654904,659069,655838,655837,659078,654984,654902,658955,655048,655622,659076,654885,654882,659046,659073,654879,655039,659008,655722,658901,659062,659063]],
 ['灵灰','Revered spirit ashes',[655614,655610,655636,655791,655797,655785,655424,658931,655085,659382,655833,659143,654932,654969,654961,654953,659110,654889,659101,655225,654837,659120,659122]],
 ['推进剧情前备忘','Quest reminders',[
 ['前往巨人火焰大锅前，检查柯林与金面具的王城进度','Before the Forge, review Corhyn and Goldmask in Leyndell'],
 ['打败黑剑前，检查王城拾取与未完成对话','Before Maliketh, check Leyndell pickups and dialogue'],
 ['燃烧封印树前，检查安帕赫、芙蕾亚与休里耶支线','Before burning the sealing tree, review Ansbach, Freyja and Thiollier']]],
 ['追忆兑换核对（每次兑换消耗一份）','Remembrance rewards (one copy per trade)',[]]
]
function checklistRows101(){
 return collection101.map(([z,en,items],i)=>{
  const rows=i===3?Object.entries(B.remembrance101).flatMap(([key,trades])=>trades.map(([id,rewards])=>({id:'trade'+id,label:name39(key)+' · '+rewards.map(name39).join(' + ')}))):items.map((v,j)=>i<2?{id:v,label:'#'+String(j+1).padStart(2,'0'),n:[655347,655205,659073,654879,655833,654889].includes(v)?2:1,href:'/?layer=D&target='+v}:{id:'memo'+j,label:tx30(...v)})
  return {name:tx30(z,en),rows}
 })
}
function validChecklist101(v){
 if(!Array.isArray(v)||v.length>180||new Set(v).size!==v.length)return false
 const keys=new Set(checklistRows101().flatMap(x=>x.rows.map(y=>String(y.id))))
 return v.every(id=>keys.has(id))
}
function mark101(input){
 const picked=[...document.querySelectorAll('#lists101 input:checked')].map(x=>x.value)
 try{localStorage.setItem('desk.check101',JSON.stringify(picked));schedule32()}catch{input.checked=!input.checked;toast(tx30('保存失败','Save failed'))}
 const root=input.closest('details')
 root.querySelector('b').textContent=[...root.querySelectorAll('input:checked')].reduce((sum,n)=>sum+(+n.dataset.count),0)
}
function checklists101(){
 const t=tx30,v=load('check101',[]),picked=new Set(validChecklist101(v)?v:[])
 return '<section data-native id="lists101"><h3>'+t('手动清单','Manual checklist')+'</h3><small>'+t('此浏览器共用，随研习录备份。仅手动记录，不读取角色拾取状态。数字可跳转地图。','Shared in this browser and included in backups. Manual only. Click a number to open the map.')+'</small>'+checklistRows101().map(({name,rows},i)=>{
  const sum=ls=>ls.reduce((n,r)=>n+(r.n||1),0)
  return '<details><summary>'+name+' · <b>'+sum(rows.filter(r=>picked.has(String(r.id))))+'</b> / '+sum(rows)+'</summary><div class="list101 '+(i<2?'spots101':'')+'">'+rows.map(r=>'<div><input type="checkbox" id="todo'+r.id+'" aria-label="'+esc(name+' '+r.label)+'" data-count="'+(r.n||1)+'" value="'+r.id+'" '+(picked.has(String(r.id))?'checked':'')+' onchange="mark101(this)">'+(r.href?'<a href="'+r.href+'">'+r.label+(r.n===2?' ×2':'')+' ↗</a>':'<label for="todo'+r.id+'">'+esc(r.label)+'</label>')+'</div>').join('')+'</div></details>'
 }).join('')+'</section>'
}
