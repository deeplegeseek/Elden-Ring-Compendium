(()=>{
 const q=new URLSearchParams(location.search),dest=q.get('target')
 const home=document.createElement('a')
 home.href='/book/';home.textContent='‹  研习录'
 home.style.cssText='position:fixed;z-index:17;right:16px;top:calc(50% - 20px);font:14px Microsoft YaHei;background:#181818;color:#e0c284;border:1px solid #555;border-radius:8px;padding:10px;text-decoration:none'
 document.body.append(home)
 if(!dest)return
 if(location.pathname==='/loot'){
  let tries=0
  const t=setInterval(()=>{
   if(++tries>100){clearInterval(t);return}
   if(!doc||!map)return
   clearInterval(t);filter.value='全部';query.value=dest;update()
   const r=visible.find(x=>String(x.m.lot)===dest);if(r)showMarker(r)
  },120)
  return
 }
 let tries=0
 const timer=setInterval(()=>{
  const m=window[window.OFFLINE_ACTIVE_MAP_ID]
  if(++tries>100){clearInterval(timer);return}
  if(!m?.forge?.markerContainer||!m.panzoom||!m.markerClickEvent)return
  clearInterval(timer)
  const marker=m.getMarkerByUid(dest)
  let point=marker?{x:marker.x,y:marker.y}:{x:Number(q.get('x'))/16384,y:Number(q.get('y'))/16384}
  if(!marker&&(!point.x||!point.y))return
  setTimeout(()=>{
   m.setState({point,zoom:Math.min(48,m.getMaxScale())})
   if(marker){
    m.visibilityController.setIsolatedMarkerUid(marker.uid);m.hideLayersForDeepLink();m.updateMarkers()
    m.selectedMarker=marker;m.markerClickEvent.trigger(marker)
   }else{
    if(!window.markersOff)document.getElementById('eye').click()
    const pin=document.createElement('div');pin.textContent=q.get('name')||'固定拾取点'
    pin.style.cssText='position:absolute;pointer-events:none;background:#171612;color:#fff4d2;padding:6px 11px;border:1px solid #e8c16e;border-radius:5px;z-index:2;transform:translate(-50%,calc(-100% - 10px));white-space:nowrap'
    const dot=document.createElement('i');dot.style.cssText='position:absolute;left:50%;bottom:-18px;transform:translateX(-50%);width:15px;height:15px;border-radius:50%;background:white;border:3px solid #ad7426;box-shadow:0 0 0 2px black'
    pin.append(dot);m.element.append(pin)
    function draw(){let {x,y,scale}=m.state;pin.style.left=x+256*point.x*scale+'px';pin.style.top=y+256*point.y*scale+'px';requestAnimationFrame(draw)}
    draw()
   }
  },400)
 },80)
})()
