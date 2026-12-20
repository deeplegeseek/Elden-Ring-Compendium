function badge28(x){
 if(!x)return ''
 return '<strong class="'+(x[0]==='参数已核'?'gold':'warn')+'">'+esc(x[0])+'</strong>'
}
function note28(x){
 if(!x)return ''
 const label=/^[12]h /.test(x[1])?friendly(x[1]):x[1]
 return '<p>'+badge28(x)+'　'+esc(label)+'</p><small>'+esc(x[2])+'</small>'
}
function enemy28(e){
 let s=e.chara?' · 配置 '+e.chara:''
 if(e.audit28&&e.audit28[0]!=='参数已核')s+=' · 待核'
 return s
}
function gear28(e){
 let s=note28(e.audit28)
 if(!e.gear28)return s
 const [map,actor,gear]=e.gear28
 return s+'<details><summary>本机地图与防具配置</summary><small>'+esc(map)+' / '+esc(actor)+' · '+e.chara+'</small>'+table(['部位','装备','编号'],gear.map((k,j)=>[['头','身','手','腿'][j],k<0?'空':esc(book['P'+k]?.n||'参见编号'),k<0?'—':k]))+'</details>'
}
function audit28(){
 pop('<h2>争议复核 · 36 项</h2><small>参数已核表示可按本机字段复算。机制待核涉及实际接触、分支或装备处理。来源待核表示采用本机参数，外部差异原因尚不明确。</small>'+sel('核验状态',['仅待核','机制待核','来源待核','参数已核','全部'].map(v=>opt(v,v,'仅待核')).join(''),'rows28(this.value)')+'<div id="reviewRows28"></div>')
 rows28('仅待核')
}
function rows28(scope){
 const data=B.review28.filter(r=>scope==='全部'||(scope==='仅待核'?r[0]!=='参数已核':r[0]===scope))
 document.getElementById('reviewRows28').innerHTML='<p>共 '+data.length+' 项</p>'+data.map(r=>{
  const [status,key,name,label,why,ext,local,proof]=r
  const title=key.startsWith('W')?friendly(label):label
  return '<details style="padding:9px 0;border-top:1px solid #89744655"><summary>'+badge28(r)+'　'+esc(name)+' · '+esc(title)+'</summary><p>'+esc(why)+'</p><small style="overflow-wrap:anywhere">编号 '+esc(String(key))+'<br>资料记录　'+esc(ext)+'<br>本机核对　'+esc(local)+'<br>'+esc(proof)+'</small></details>'
 }).join('')
}
