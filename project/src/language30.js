const EN30=localStorage.getItem('desk.locale')==='en'
const tx30=(zh,en)=>EN30?en:zh
function change30(){
 localStorage.setItem('desk.locale',EN30?'zh':'en')
 if(typeof page!=='undefined'&&location.pathname.startsWith('/book')){store();saveFight();sessionStorage.setItem('page30',page)}
 location.reload()
}
function mount30(data,atlas=false){
 const button=document.createElement('button')
 button.id='lang30';button.textContent=tx30('English','简体中文')
 button.setAttribute('aria-label','English / 简体中文');button.onclick=change30
 document.documentElement.lang=tx30('zh-CN','en')
 if(atlas){
  button.style.cssText='position:fixed;right:14px;top:calc(50% + 32px);z-index:101;color:#e0c284;background:#181818;border:1px solid #867351;border-radius:8px;padding:9px;cursor:pointer'
  document.body.append(button)
 }else{
  document.querySelector('header').append(button)
  document.title=tx30('法环研习录','Elden Ring Compendium')+' 2.8'
 }
 const labels=Object.fromEntries(WORDS30.trim().split('\n').map(s=>s.split('=')))
 const exact=new Map(),reverse=new Map(),key=s=>s.trim().replace(/\s+/g,' ')
 for(const [en,zh] of Object.entries(data.dict30)){exact.set(key(zh),en);reverse.set(key(en),zh)}
 for(const o of Object.values(data.items)){
  exact.set(key(o.n),o.en)
  for(const k of ['info','desc'])if(o[k]&&o[k+'EN'])exact.set(key(o[k]),o[k+'EN'])
  if(o.detail29&&o.numbers30)exact.set(key(o.detail29),o.numbers30.flatMap(g=>g[3].map(a=>a[1]+' '+a[2])).join(' · '))
 }
 for(const [zh,en] of Object.entries(labels))exact.set(key(zh),en)
 const common={Locations:'地点',Landmarks:'地标',Items:'物品',Weapons:'武器',Armor:'防具',Talismans:'护符',Enemies:'敌人',Bosses:'首领',Boss:'首领',NPCs:'角色',Materials:'材料',Merchants:'商人',Collectibles:'收集品',Other:'其他',Miscellaneous:'其他',Search:'搜索','Show All':'全部显示','Hide All':'全部隐藏','Sites of Grace':'赐福','Site of Grace':'赐福',Dungeons:'地下城',Caves:'洞窟',Maps:'地图',Filter:'筛选',Filters:'筛选','Show all':'全部显示','Hide all':'全部隐藏',Completed:'已完成',Complete:'完成','Mark as Complete':'标记完成','Search...':'搜索…'}
 for(const [en,z]of Object.entries(common))reverse.set(en,z)
 const phrases=Object.entries(labels).filter(([k])=>k.length>4).sort((a,b)=>b[0].length-a[0].length)
 const parts=Object.keys(labels).filter(x=>x.length>1&&/^[一-龥]+$/.test(x)).sort((a,b)=>b.length-a.length)
 const token=new RegExp(parts.join('|'),'g')
 const translate=s=>{
  const t=key(s);if(!t)return s
  if(!EN30)return atlas&&reverse.has(t)&&!/[一-龥]/.test(t)?s.replace(s.trim(),reverse.get(t)):s
  if(!/[一-龥]/.test(t))return s
  let v=exact.get(t)
  if(!v){
    v=t
    if(t.length>4)for(const [a,b]of phrases)if(v.includes(a))v=v.replaceAll(a,' '+b+' ')
    v=v.replace(/[一-龥]+/g,m=>exact.get(m)||m.replace(token,k=>' '+labels[k]+' ')).replace(/\s+/g,' ').trim()
    if(/[一-龥]/.test(v))return s
  }
  return s.slice(0,s.indexOf(s.trim()))+v+s.slice(s.trimEnd().length)
 }
 const walk=el=>{
  if(el.nodeType===3){
   const p=el.parentElement
   if(!p||p.closest('script,style,textarea,[data-native],#lang30')||p.isContentEditable)return
   const s=el.data,t=translate(s)
   if(s!==t){if(p.tagName==='OPTION'&&!p.hasAttribute('value'))p.value=s;el.data=t}
   return
  }
  if(el.nodeType!==1||el.matches('script,style,textarea,[data-native],#lang30'))return
  for(const k of ['title','placeholder','aria-label'])if(el.hasAttribute(k)){
   const v=el.getAttribute(k),t=translate(v);if(v!==t)el.setAttribute(k,t)
  }
  for(const c of el.childNodes)walk(c)
 }
 if(EN30||atlas){
  walk(document.body)
  new MutationObserver(rs=>{for(const r of rs){if(r.type==='childList')r.addedNodes.forEach(walk);else walk(r.target)}}).observe(document.body,{subtree:true,childList:true,characterData:true})
 }
}

