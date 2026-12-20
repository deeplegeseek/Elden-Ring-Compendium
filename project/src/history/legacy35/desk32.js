const T32=tx30
let field32='weight',lo32='',hi32='',simple32=load('simple32',false),safe32=load('safe32',false)
function filter32(){
 const t=T32
 return '<details data-native class="range32"><summary>'+t('范围筛选与显示','Ranges and display')+'</summary>'+sel(t('字段','Field'),[['weight','重量','Weight'],['poise','防具强韧','Armor poise'],['str','力气需求','STR required'],['dex','灵巧需求','DEX required'],['phys','基础物理','Base physical'],['fp','法术 FP','Spell FP']].map(([k,z,en])=>opt(k,t(z,en),field32)).join(''),'field32=this.value;list()')+
 '<div class="between">'+['lo','hi'].map((k,i)=>'<input type="number" step="any" placeholder="'+(i?t('最大','Max'):t('最小','Min'))+'" value="'+(i?hi32:lo32)+'" oninput="'+k+'32=this.value;list()">').join('')+'</div>'+
 [['simple32',t('简洁模式','Compact view'),simple32],['safe32',t('隐藏追忆、大卢恩和 Boss 列表（搜索可见）','Hide remembrances, Great Runes and boss lists until searched'),safe32]].map(([k,l,v])=>'<label>'+l+'<input type="checkbox" '+(v?'checked':'')+' onchange="'+k+'=this.checked;localStorage.setItem(&quot;desk.'+k+'&quot;,JSON.stringify(this.checked));list()"></label>').join('')+'</details>'
}
function matches32(o,q){
 if(!q&&safe32&&['追忆','大卢恩'].includes(o.t))return false
 if(lo32!==''||hi32!==''){
  const v=field32==='phys'?(o.w?o.base[0]:null):field32==='fp'?o.spell?.[3]:['str','dex'].includes(field32)?(o.w?variants(o)[0].requirements[field32]||0:null):o[field32]
  if(v==null||lo32!==''&&v<+lo32||hi32!==''&&v>+hi32)return false
 }
 return o.search.includes(q)||({'回血':['恢复hp','恢复血量','恢复生命','恢复血','restoreshp','恢复自身血量'],'回蓝':['恢复fp','恢复专注','restoresfp'],'法杖':['辉石杖','glintstonestaff'],'跳劈':['跳跃攻击','跳跃重击','jumpattack'],'削韧':['架势','失衡','stancedamage']}[q]||[]).some(x=>o.search.includes(x))
}
function early32(o){
 const t=T32,r=o.w?weaponStats(variants(o)[0],0,compute(b).stats,b.two):null
 return (r?'<p class="'+(r.lack.length?'warn':'gold')+'">'+(r.lack.length?t('当前缺少属性','Requirements unmet')+' · '+r.lack.map(k=>t(attributes[3+keys.indexOf(k)],k.toUpperCase())+' '+variants(o)[0].requirements[k]).join(' / '):t('当前属性满足需求','Requirements met'))+'</p>':'')+
 '<details '+(simple32?'':'open')+'><summary>'+t('获取位置','Locations')+' · '+((o.loc?.length||0)+(o.fixed?.length||0))+'</summary>'+locations(o)+'</details>'
}
function skillBonus32(){
 const v=b.tal.includes('A1231')?1.15:b.tal.includes('A1230')?1.1:1
 return v===1?'':'<p data-native>'+T32('战技专用倍率，不计入普通攻击','Skill multiplier only, excluded from normal attacks')+' × '+v+'</p>'
}
function start32(){
 const header=document.querySelector('header')
 header.insertAdjacentHTML('beforeend','<span data-native>'+btn(T32('我的数据','My data'),'vault32()')+'</span>')
 if(location.port&&location.port!=='18737'&&location.pathname.startsWith('/book'))header.insertAdjacentHTML('afterend','<div class="notice32" data-native>'+T32('当前端口','Current port')+' '+esc(location.port)+' · '+T32('收藏或方案不见了？从「我的数据」恢复原端口备份。','Missing plans? Restore your previous port under My data.')+'</div>')
 ready32=true
}
const status32={match:['参数交叉一致 · 未实测','Cross-checked, untested'],branch:['武器标记含义待核','Flag meaning pending'],noRef:['无外部数值','No reference'],frames:['帧或映射待核','Frame mapping pending'],legacy:['旧事件未匹配','Earlier event differs'],noEvent:['未找到事件','Event missing']}
function audit32(){
 const t=T32
 pop('<article data-native><h2>'+t('数据核验 · 出手韧性','Data audit · attack poise')+'</h2>'+btn(t('历史差异','Earlier differences'),'audit29()')+' '+btn(t('导出筛选结果','Export filtered CSV'),'export32()')+
 '<p>'+t('457 件武器共 13,223 个动作组合。159 件有记录，100 件至少一条参数一致。未收录不代表零。','457 weapons, 13,223 moves. 159 have records, 100 have at least one match. Missing is not zero.')+'</p><small>'+t('2,883 条记录中 1,663 条参数一致，1,220 条待核。乘积仅按武器系数 × 1000 × 动作系数计算。不能直接与装备强韧相加。','1,663 of 2,883 agree. 1,220 pending. The product is only the weapon factor × 1000 × move factor. Do not add armor poise.')+'</small><p><input id="auditQ32" placeholder="'+t('武器、动作、编号','Weapon, move, ID')+'" oninput="rows32()"> <select id="auditS32" onchange="rows32()">'+opt('',t('全部','All'),'')+opt('pending',t('全部待核','All pending'),'')+Object.entries(status32).map(([k,v])=>opt(k,t(...v),'')).join('')+'</select></p><div id="auditRows32"></div></article>')
 rows32()
}
let auditList32=[]
function rows32(offset=0){
 const q=fmt($('#auditQ32').value),status=$('#auditS32').value,t=T32
 const rows=[]
 for(const [id,x] of Object.entries(B.items))if(x.poise31){
  for(const [key,[code,add,ref,link,old]]of Object.entries(x.poise31)){
   if(status&&(status==='pending'?code==='match':status!==code))continue
   const m=B.moves[x.mv][key.slice(0,2)].find(z=>z[0]===key.slice(3)),anim=m[6][0],window=B.poise31[anim]?.[0]
   if(!fmt([id,book[id].n,book[id].en,key,friendly(key),anim].join(' ')).includes(q))continue
   rows.push([id,item31(id),EN30?key:friendly(key),anim,window?window[0]+'–'+window[1]:'—',x.flag32,window?.[6]!=null?Math.round(x.innate31*window[6]*1000)/1000:'—',typeof ref==='number'?ref:'—',t(...status32[code]),link?'✓':'—',old?'✓':'—'])
  }
 }
 const labels=['ID',t('武器','Weapon'),t('动作','Move'),t('动画','Animation'),t('帧','Frames'),'isValidTough_ProtSADmg',t('参数乘积','Product'),t('社区','Reference'),t('结论','Status'),t('帧表','Frames OK'),'1.14']
 auditList32=[labels,...rows]
 $('#auditRows32').innerHTML=(offset?btn('←','rows32('+(offset-50)+')'):'')+' '+Math.min(offset+1,rows.length)+'–'+Math.min(offset+50,rows.length)+' / '+rows.length+' '+(offset+50<rows.length?btn('→','rows32('+(offset+50)+')'):'')+table(labels,rows.slice(offset,offset+50).map(r=>r.map(esc)))
}
function download32(name,body,type){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([body],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)
}
function export32(){download32('Poise-3.0.csv','\uFEFF'+auditList32.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n'),'text/csv')}

