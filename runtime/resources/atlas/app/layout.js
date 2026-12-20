// Offline adaptation of Fextralife's full-viewport controls
(()=>{
 const $=id=>document.getElementById(id), body=document.body, loot=!!$('workspace')
 body.classList.add(loot?'loot':'atlas')
 const narrow=matchMedia('(max-width:999px)')
 const names={A:'地表',B:'地下',C:'灰城',D:'幽影之地'}
 const wiki='https://eldenring.wiki.fextralife.com/Interactive_Map'
 const mode=loot?'存档查漏':'全图攻略'
 const active=()=>window[window.OFFLINE_ACTIVE_MAP_ID]
 const div=document.createElement('div')
 div.id='chrome'
 div.innerHTML=`
 <div id="fex-top"><a id="switchMode"></a><nav id="tabs" aria-label="地图层级"></nav><select id="choice" aria-label="切换地图"></select></div>
 <button id="filters" aria-expanded="false">☰　筛选</button>
 <div id="tools"><button id="eye" aria-label="隐藏标记" aria-pressed="false"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12Q12 -3 22 12Q12 27 2 12Z"/><circle cx="12" cy="12" r="3"/><path id="slash" d="M3 3L21 21"/></svg></button></div>
 <section id="card"><button id="openGuide"><b>地图指南</b>　›</button><a href="${wiki}#join-discussion" target="_blank" rel="noopener noreferrer">官网评论 ↗</a></section>
 <aside id="drawer" hidden aria-label="地图指南"><button id="dismiss" aria-label="关闭地图指南">×</button><small>ELDEN RING　 /　 ${mode}</small><h2>地图指南</h2>
 <p>拖动地图平移，滚轮缩放。顶部可切换地图层，选择“幽影之地”即可查看 DLC。点击眼睛可以暂时隐藏或恢复标记，不改变筛选条件。</p>
 ${loot?'<h3>存档查漏</h3><p>选择角色和状态，按名称、地图编号或道具批次搜索。点击列表项会放大并定位。游戏保存完成后，点击“重读存档”。</p><p>白点为未拾取，绿点为已拾取，金点为无法可靠判断。仅统计已映射的固定拾取点，包含尚未到达的区域。程序只读存档。</p>':'<h3>全图攻略</h3><p>选择分类或搜索英文名称。点击标记查看说明，在点位卡片中勾选完成。进度保存在当前浏览器，建议定期导出备份。</p><div id="backup"></div>'}
 <h3>两种模式</h3><p>全图攻略的手动进度与存档判定相互独立。切换模式时保留地图层，两边共用本机高清地图。</p>
 <h3>Fextralife</h3><p><a href="${wiki}" target="_blank" rel="noopener noreferrer">在线地图与完整攻略 ↗</a>　<a href="${wiki}#join-discussion" target="_blank" rel="noopener noreferrer">进入评论区 ↗</a></p><small>外部链接需要联网。地图及标记来自 Fextralife / Valnet。</small></aside>`
 body.append(div)
 const modeLink=$('switchMode')
 modeLink.textContent=loot?'← 全图攻略':'← 存档查漏'
 let current
 window.syncLayer=k=>{
  current=k
  $('choice').value=k
  modeLink.href=(loot?'/?layer=':'/loot?layer=')+k
  for(const btn of $('tabs').children)btn.setAttribute('aria-pressed',btn.dataset.key===k)
 }
 function choose(k){
  if(k===current)return
  if(!loot){location.assign('/?layer='+k);return}
  if(!manifest)return
  layer.value=k;changeLayer();history.replaceState(null,'','/loot?layer='+k)
 }
 for(const [k,name] of Object.entries(names)){
  const btn=document.createElement('button')
  btn.textContent=name;btn.dataset.key=k;btn.onclick=()=>choose(k)
  $('tabs').append(btn);$('choice').add(new Option(name,k))
 }
 $('choice').onchange=()=>choose($('choice').value)
 const key=new URLSearchParams(location.search).get('layer')
 syncLayer(Object.hasOwn(names,key)?key:'A')
 function guide(on){
  $('drawer').hidden=!on;$('card').hidden=on
  $('openGuide').setAttribute('aria-expanded',on)
  if(on){if(narrow.matches)fold(true);$('dismiss').focus()}
  else $('openGuide').focus()
 }
 $('openGuide').onclick=()=>guide(true)
 $('dismiss').onclick=()=>guide(false)
 function reflect(closed){
  body.classList.toggle('fold',closed)
  $('filters').setAttribute('aria-expanded',!closed)
  $('filters').textContent=closed?'☰　筛选':'×　收起'
 }
 function fold(closed){
  if(!loot){
   const panel=active()?.sidebarContainer
   if(panel && panel.classList.contains('open')===closed)panel.querySelector('.valnet-map-sidebar-close').click()
  }
  reflect(closed)
 }
 $('filters').onclick=()=>fold(!body.classList.contains('fold'))
 narrow.onchange=()=>fold(narrow.matches)
 document.addEventListener('keydown',e=>{
  if(e.key!=='Escape'||document.querySelector('dialog[open]'))return
  if(!$('drawer').hidden)guide(false)
  else if(narrow.matches)fold(true)
 })
 function hide(off){
  window.markersOff=off
  const eye=$('eye')
  eye.setAttribute('aria-pressed',off)
  eye.title=off?'恢复标记':'隐藏标记'
  eye.setAttribute('aria-label',eye.title)
  if(loot)map?.requestDraw()
  else{
   const m=active(),f=m.forge
   f.markerContainer.visible=f.textContainer.visible=!off
   if(off){m.hideTooltip();m.element.querySelector('.valnet-map-popup .valnet-map-close')?.click()}
   f.app.render()
  }
 }
 $('eye').title='隐藏标记'
 $('eye').onclick=()=>hide(!window.markersOff)
 if(loot){
  const panel=$('side')
  panel.prepend(document.querySelector('header'))
  $('layer').parentElement.hidden=true
  $('guide').hidden=true
  $('fit').hidden=true
  for(const [label,tip,fn] of [['−','缩小',()=>map?.zoomBy(.67)],['+','放大',()=>map?.zoomBy(1.5)],['◎','全图',()=>map?.fit()],['⛶','全屏',()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()]]){
   const b=document.createElement('button');b.textContent=label;b.title=tip;b.onclick=fn
   $('tools').append(b)
  }
  const resize=TileMap.prototype.resize
  TileMap.prototype.resize=function(){
   const fitted=this.fitScale && Math.abs(this.scale-this.fitScale*.98)<.0001
   resize.call(this)
   if(fitted)this.fit()
  }
  window.revealPoint=()=>{hide(false);if(narrow.matches)fold(true)}
  fold(narrow.matches)
 }else{
  $('backup').append($('export'),$('import'),$('help'))
  $('card').prepend($('offline-count'))
  $('eye').disabled=true
  function setup(){
   const m=active()
   if($('loading')?.textContent.includes('失败'))return
   if(!m?.forge?.markerContainer||!m.sidebarContainer||!m.mapControls){setTimeout(setup,80);return}
   $('eye').disabled=false
   const f=m.forge, hit=f.getMarkerAtPoint.bind(f)
   f.getMarkerAtPoint=(...args)=>window.markersOff?undefined:hit(...args)
   const panel=m.sidebarContainer
   const watch=()=>reflect(!panel.classList.contains('open'))
   new MutationObserver(watch).observe(panel,{attributes:true,attributeFilter:['class']})
   fold(narrow.matches)
   let rect=m.element.getBoundingClientRect()
   new ResizeObserver(()=>{
    const next=m.element.getBoundingClientRect()
    const dw=next.width-rect.width,dh=next.height-rect.height
    if(dw||dh){
     const wasFit=Math.abs(m.state.scale*256-Math.min(rect.width,rect.height))<2
     rect=next
     if(wasFit)m.resize(true)
     else m.pan(m.state.x+dw/2,m.state.y+dh/2)
    }
   }).observe(m.element)
   panel.querySelector('.valnet-map-sidebar-close').title='收起筛选'
   const full=m.mapControls.querySelector('.valnet-map-fullscreen-toggle')
   if(full)full.addEventListener('click',e=>{
    e.stopImmediatePropagation()
    if(document.fullscreenElement)document.exitFullscreen()
    else document.documentElement.requestFullscreen()
   },true)
  }
  setup()
 }
})()

