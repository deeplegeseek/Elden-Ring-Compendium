(() => {
 'use strict';
 const maps=window.OFFLINE_MAPS, prefix='fextralife-offline-v1:';
 const layer=new URLSearchParams(location.search).get('layer')||'A';
 const chosen=maps[layer]?layer:'A', meta=maps[chosen];
 window.OFFLINE_ACTIVE_MAP_ID=meta.id;
 let storageError=false;
 const toast=(s)=>{const e=document.getElementById('toast');e.textContent=s;e.hidden=false;clearTimeout(toast.timer);toast.timer=setTimeout(()=>e.hidden=true,6000)};
 const read=(id)=>{try{return JSON.parse(localStorage.getItem(prefix+id)||'null')}catch{return null}};
 const write=(id,state)=>{try{localStorage.setItem(prefix+id,JSON.stringify(state))}catch{storageError=true;toast('浏览器无法保存进度，请使用“导出进度”备份。')}};
 // Restore before the original renderer builds sprites, avoiding a second render pass.
 const OriginalMap=window.ValnetMap;
 window.ValnetMap=class OfflineMap extends OriginalMap{
   constructor(id,config){
     const state=read(id);
     if(state&&state.markers&&typeof state.markers==='object'){
       for(const marker of config.markers||[]){
         if(state.markers[marker.uid]?.status==='complete')marker.status='complete';
       }
     }
     super(id,config);
   }
 };
 window.addEventListener('vn_user_map:save',e=>write(e.detail.map_id,e.detail.state));
 document.querySelector(`[data-layer="${chosen}"]`).setAttribute('aria-current','page');
 document.getElementById('offline-count').textContent=`${meta.markers.toLocaleString()} 个标记 · 本地保存`;
 document.getElementById('help').onclick=()=>document.getElementById('help-dialog').showModal();
 function snapshot(){
   const progress={};
   for(const m of Object.values(maps))progress[m.id]=read(m.id)||{markers:{}};
   const active=window[meta.id];
   if(active&&window.valnet_interactivemaps)progress[meta.id]=window.valnet_interactivemaps.getUserState(meta.id);
   return {format:'fextralife-offline-progress',version:1,exportedAt:new Date().toISOString(),progress};
 }
 function download(data,name){const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}
 document.getElementById('export').onclick=()=>{download(snapshot(),`EldenRing-进度-${new Date().toISOString().slice(0,10)}.json`);toast('已导出四层地图的完成进度。')};
 const file=document.getElementById('import-file');
 document.getElementById('import').onclick=()=>{file.value='';file.click()};
 file.onchange=async()=>{
   if(!file.files[0])return;
   try{
     if(file.files[0].size>5*1024*1024)throw Error('进度文件过大。');
     const data=JSON.parse(await file.files[0].text());
     if(data.format!=='fextralife-offline-progress'||data.version!==1||!data.progress||typeof data.progress!=='object')throw Error('请选择由此离线地图导出的进度文件。');
     const clean={};let total=0;
     for(const m of Object.values(maps)){
       const incoming=data.progress[m.id];
       if(!incoming)continue;
       if(!incoming.markers||typeof incoming.markers!=='object'||Array.isArray(incoming.markers))throw Error('进度内容格式有误。');
       const markers={};
       for(const [uid,value] of Object.entries(incoming.markers)){
         if(!/^[a-zA-Z0-9_-]{1,100}$/.test(uid)||!value||value.status!=='complete')throw Error('进度内容格式有误。');
         markers[uid]={status:'complete'};total++;
       }
       clean[m.id]={markers};
     }
     if(!Object.keys(clean).length)throw Error('文件中没有匹配的地图。');
     if(!confirm(`导入后将替换 ${Object.keys(clean).length} 层地图的完成进度（共 ${total} 项）。继续吗？`))return;
     for(const [id,state] of Object.entries(clean))write(id,state);
     if(storageError)throw Error('进度未能保存，请检查浏览器存储设置。');
     location.reload();
   }catch(e){toast('导入失败：'+e.message)}
 };
 // Keep online article links explicit; all resources needed to render the map are local.
 document.addEventListener('click',e=>{
   const a=e.target.closest('a[href]');if(!a)return;
   if(/^\?layer=[ABCD]$/.test(a.getAttribute('href'))){a.target='_self'}
   if(/^https?:\/\//i.test(a.getAttribute('href'))){a.target='_blank';a.rel='noopener noreferrer';a.title='在线 Wiki 链接，需要网络'}
 });
 if(location.protocol==='file:'){
   document.getElementById('loading').innerHTML='请先关闭此页，在文件夹中双击“交界地拾遗志.exe”。';return;
 }
 // An open map remains available during long game sessions; a closed browser stops pinging.
 setInterval(()=>fetch('/__health',{cache:'no-store'}).catch(()=>toast('本机地图服务已关闭，请重新双击“交界地拾遗志.exe”。')),300000);
 const script=document.createElement('script');script.id='script-'+meta.id;script.src='app/map'+chosen+'.js';
 script.onload=()=>{document.getElementById('loading')?.remove()};
 script.onerror=()=>{document.getElementById('loading').textContent='地图文件读取失败，请重新解压完整文件夹。'};
 document.getElementById('map-host').appendChild(script);
})();
