let ready32=false,timer32,last32='',backupError32=false
const keys32=k=>/^desk\.(b|plans|fav|selected|cat|term|only|combat2|chains31|locale|safe32|simple32)$/.test(k)||/^fextralife-offline-v1:[\w-]+$/.test(k)
function snapshot32(){
 const state=Object.fromEntries(Object.keys(localStorage).filter(keys32).map(k=>[k,localStorage.getItem(k)]))
 return {...B.meta,created:new Date().toISOString(),port:location.port,state}
}
async function write32(doc){
 const r=await fetch('/desk-snapshots',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(doc)})
 if(!r.ok)throw Error('HTTP '+r.status)
}
function schedule32(){
 if(!ready32)return
 clearTimeout(timer32)
 timer32=setTimeout(async()=>{
  const data=snapshot32(),sig=JSON.stringify(data.state)
  if(last32===sig)return
  try{await write32(data);last32=sig;backupError32=false}catch{if(!backupError32)toast(T32('本机快照失败，请导出备份','Snapshot failed. Export a backup.'));backupError32=true}
 },1800)
}
function exportVault32(){
 download32('RingDesk-'+new Date().toISOString().slice(0,10)+'.json',JSON.stringify(snapshot32()),'application/json')
}
async function vault32(){
 const t=T32
 pop('<article data-native><h2>'+t('我的数据','My data')+'</h2><p>'+t('当前端口','Port')+' '+location.port+' · '+plans.length+' '+t('套配装','builds')+' · '+fav.length+' '+t('件收藏','favorites')+' · '+load('chains31',[]).length+' '+t('套组合','sequences')+'</p><p>'+t('包含本端口的配装、战斗设置、组合、收藏、语言和攻略地图手动进度。游戏存档不会写入。地图操作后请回到研习录导出。','Includes local planner, combat, sequences, favorites, language and guide progress. No game saves. Return here after editing map progress.')+'</p>'+
 btn(t('导出全部','Export all'),'exportVault32()','primary')+' '+btn(t('立即备份','Back up now'),'manual32()')+' '+btn(t('导入文件','Import file'),'document.getElementById("file32").click()')+
 '<input id="file32" type="file" hidden accept=".json" onchange="import32(this.files[0])"><h3>'+t('本机最近 16 份快照 · 可跨端口恢复','Last 16 local snapshots · restore across ports')+'</h3><div id="snap32"></div></article>')
 try{
  const list=await (await fetch('/desk-snapshots')).json()
  if($('#snap32'))$('#snap32').innerHTML=list.map(k=>'<p>'+esc(k)+' '+btn(t('预览恢复','Preview'),"preview32('"+k+"')")+'</p>').join('')||t('尚无快照','No snapshots')
 }catch{if($('#snap32'))$('#snap32').textContent=t('无法读取本机快照，请使用文件备份。','Snapshots unavailable. Use file backups.')}
}
async function manual32(){
 try{await write32(snapshot32());vault32()}catch{alert(T32('快照失败，请导出文件','Snapshot failed. Export a file.'))}
}
async function preview32(name){
 try{const r=await fetch('/desk-snapshots?'+encodeURIComponent(name));await restore32(await r.json())}catch(e){alert(String(e))}
}
async function import32(file){
 if(!file)return
 try{if(file.size>4194304)throw Error('4 MB');await restore32(JSON.parse(await file.text()))}catch(e){alert(String(e))}
}
function validate32(doc){
 const fail=()=>{throw Error(T32('备份版本或内容无效','Invalid backup or schema'))}
 if(doc?.schemaVersion!==32||doc.appVersion!=='3.0.0'||doc.sha256!==B.meta.sha256||!doc.state?.['desk.b'])fail()
 const data={}
 for(const [k,s]of Object.entries(doc.state)){
  if(!keys32(k)||typeof s!=='string')fail()
  if(k==='desk.locale'){if(!['zh','en'].includes(s))fail();continue}
  const v=data[k]=JSON.parse(s,(key,val)=>{
   if(['__proto__','prototype','constructor'].includes(key)||typeof val==='string'&&/[<>]/.test(val)&&!['name','q','title'].includes(key)&&k!=='desk.term')fail()
   if(typeof val==='number'&&!Number.isFinite(val))fail()
   return val
  })
  if(v==null)fail()
 }
 function build(x){
  if(!book[x?.weapon]?.w||!Array.isArray(x.stats)||x.stats.length!==8||!x.stats.every(n=>Number.isInteger(n)&&n>=1&&n<=99)||!Array.isArray(x.armor)||x.armor.length!==4||x.tal?.length!==4||x.mix?.length!==2||!Number.isInteger(x.up)||!Number.isInteger(x.action))fail()
  for(const id of [...x.armor,...x.tal,...x.mix,...(x.spares||[]),x.ash,x.coat,x.aura,x.body,x.rune30])if(id&&!book[id])fail()
  const r=compute(x);if(!Number.isFinite(r.power)||x.up<0||x.up>r.max)fail()
 }
 build(data['desk.b'])
 for(const p of data['desk.plans']||[])build(p.b)
 for(const id of data['desk.fav']||[])if(!book[id])fail()
 const f=data['desk.combat2']
 if(f&&(!targets[f.target]||!book[f.spell]?.spell||!book[f.cast]?.w||!Number.isInteger(f.cycle)||f.cycle<1||f.cycle>8||!Number.isInteger(f.count)||f.count<1||f.count>99))fail()
 for(const a of [...(data['desk.chains31']||[]),{steps:f?.steps31||[]}]){
  for(const s of a.steps){
   if(!book[s.weapon]?.w||!Number.isInteger(s.reps)||s.reps<1||s.reps>99||!(s.gap>=.05&&s.gap<=60)||!Number.isInteger(s.up))fail()
   if(s.kind==='spell'&&(!B.items[s.spell]?.segments?.[s.part]||!Number.isInteger(s.count)||s.count<1||s.count>99))fail()
   stepTitle31(s);roll31(s,target(),0)
  }
 }
 return data
}
async function restore32(doc){
 const t=T32,d=validate32(doc)
 if(!confirm(t('仅恢复可信备份。将替换当前数据，先自动备份。','Only restore trusted backups. Current data will be backed up and replaced.')+'\n'+doc.created+' · '+doc.port+'\n'+(d['desk.plans']||[]).length+t(' 套配装，',' builds, ')+(d['desk.fav']||[]).length+t(' 件收藏，',' favorites, ')+(d['desk.chains31']||[]).length+t(' 套组合',' sequences')))return
 clearTimeout(timer32)
 const old=snapshot32()
 await write32(old)
 function apply(state){for(const k of Object.keys(localStorage).filter(keys32))localStorage.removeItem(k);for(const [k,v]of Object.entries(state))localStorage.setItem(k,v)}
 try{apply(doc.state)}catch(e){apply(old.state);throw e}
 location.reload()
}
