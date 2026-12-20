'use strict';
const $=s=>document.querySelector(s),app=$('#app'),dlg=$('dialog'),esc=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
let DB,all,book,page='book',b,plans,fav,selected='W9000000',cat='全部',term='',only=false
const fmt=x=>String(x).normalize('NFKC').toLowerCase().replace(/[\s，！、·,!'’]/g,'')
const types=['全部','收藏','武器','防具','护符','灵药','战灰','魔法','祷告','骨灰','弹药','强化材料','制作材料','追忆','大卢恩','道具']
const slotNames=['头部','身体','手部','腿部'],names={A:'地表',B:'地下',C:'灰城',D:'幽影之地'}
const load=(k,f)=>{try{return JSON.parse(localStorage.getItem('desk.'+k))??f}catch{return f}}
function store(){try{for(const [k,v] of Object.entries({b,plans,fav,selected,cat,term,only}))localStorage.setItem('desk.'+k,JSON.stringify(v))}catch{toast('浏览器存储不足，无法保存')}}
function toast(text){const o=$('output');o.textContent=text;o.hidden=false;clearTimeout(o.timer);o.timer=setTimeout(()=>o.hidden=true,3000)}
const btn=(title,code,cls='')=>'<button class="'+cls+'" onclick="'+esc(code)+'">'+title+'</button>'
const opt=(v,t,c)=>'<option value="'+esc(v)+'" '+(String(v)===String(c)?'selected':'')+'>'+esc(t)+'</option>'
const sel=(label,html,code)=>'<label>'+label+'<select onchange="'+esc(code)+'">'+html+'</select></label>'
const metric=(k,v)=>'<div><small>'+k+'</small><b>'+v+'</b></div>'
const table=(labels,rows)=>'<div class="scroll"><table><thead><tr>'+labels.map(k=>'<th>'+k+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'
function pop(html){dlg.innerHTML=btn('×','dlg.close()','x')+html;if(!dlg.open)dlg.showModal()}
function go(p){if(p==='fight'&&page==='build')F.move='';page=p;document.querySelectorAll('nav button').forEach(e=>e.classList.toggle('on',e.dataset.page===p));({book:library,build:build,plans:compare,map:maps,fight:fight,enemy:enemy})[p]();store();window.scrollTo(0,0)}
function library(){
 app.innerHTML='<div class="library"><section class="catalog"><div class="search"><input id="q" type="search" placeholder="中文、英文、效果或编号" value="'+esc(term)+'"><div class="chips">'+types.map(t=>btn(t,"cat='"+t+"';library()",t===cat?'on':'')).join('')+'</div><div class="between"><small id="count"></small><label><input type="checkbox" '+(only?'checked':'')+' onchange="only=this.checked;list()">仅看可定位</label></div></div><div id="results"></div></section><section id="detail"></section></div>'
 $('#q').oninput=e=>{term=e.target.value;list()};list()
}
function list(){
 const q=fmt(term),matches=all.filter(o=>(cat==='全部'||cat===o.t||cat==='收藏'&&fav.includes(o.id))&&(!only||o.loc||o.fixed)&&o.search.includes(q))
 if(q)matches.sort((a,b)=>Number(fmt(b.n)===q||fmt(b.en)===q)-Number(fmt(a.n)===q||fmt(a.en)===q))
 if(q&&matches.length&&(fmt(matches[0].n)===q||fmt(matches[0].en)===q)&&fmt(book[selected]?.n)!==q&&fmt(book[selected]?.en)!==q)selected=matches[0].id;else if(!matches.some(o=>o.id===selected))selected=matches[0]?.id||''
 $('#count').textContent=matches.length+' 条记录'
 $('#results').innerHTML=matches.map(o=>'<button id="r'+o.id+'" onclick="show(\''+o.id+'\')"><span>'+esc(o.n)+'<small>'+esc(o.en)+'</small></span><small>'+(o.loc||o.fixed?'⌖　':'')+o.t+'</small></button>').join('')||'<p>未找到物品，请清空搜索或切换分类。</p>'
 $('#results').scrollTop=0;show(selected);if(selected)$("#results").scrollTop=Math.max(0,$("#r"+selected).offsetTop-$("#results").offsetTop-96)
}
function effect(o){
 const labels={maxHpRate:'生命上限',maxMpRate:'专注上限',maxStaminaRate:'精力上限',equipWeightChangeRate:'负重上限',toughnessDamageCutRate:'受到的强韧伤害',saAttackPowerRate:'削韧'}
 return Object.entries(o.extra||{}).map(([k,v])=>metric(k,v)).join('')+Object.entries(o.effect||{}).map(([k,v])=>{
  if(k==='effectEndurance')return metric('持续时间',v+' 秒')
  if(k==='staminaRecoverChangeSpeed')return metric('精力恢复速度','+'+v)
  if(/^s\d$/.test(k))return metric(attributes[k[1]],(v>0?'+':'')+v)
  const t=labels[k]||elements[k[3]]+(k.startsWith('atk')?'伤害':'承伤')
  return metric(t,(v>1?'+':'')+round((v-1)*100)+'%')
 }).join('')
}
function show(id){
 selected=id;store();$('#results .on')?.classList.remove('on')
 const o=book[id],d=$('#detail');if(!o){d.innerHTML='<h2>暂无匹配条目</h2>';return}
 $('#r'+id)?.classList.add('on')
 let h='<div class="between"><small>'+o.t+'　/　'+id+(o.slot!=null?'　'+slotNames[o.slot]:'')+'</small>'+btn(fav.includes(id)?'★ 已收藏':'☆ 收藏','favorite()')+'</div><h1>'+esc(o.n)+'</h1><small>'+esc(o.en)+'</small><p class="lead">'+esc(o.info)+'</p>'
 if(B.items[id]?.grease||B.items[id]?.enchant)h+=btn('作为附魔加入配装','applyCoating()')
 if(o.w||o.slot!=null||['护符','灵药'].includes(o.t)||[...bodyIds,'G6600'].includes(id))h+=btn('加入配装　→','equip()','primary')
 h+=details(o)
 if(o.weight||effect(o))h+='<div class="metrics">'+(o.weight?metric('重量',o.weight):'')+effect(o)+'</div>'
 if(effect(o))h+='<small>参数按 PvE 列示，触发条件见物品说明。只展示已识别字段。</small>'
 if(o.spell)h+=table(['智力','信仰','感应','基础 FP','精力','记忆格'],[o.spell])
 if(o.art)h+='<p>原始战技　'+esc(o.art)+'</p>'
 if(o.w){
  const w=variants(o)[0],r=weaponStats(w,0,b.stats,false)
  h+='<h3>初始面板　·　+0</h3>'+table(['属性',...attributes.slice(3)],[['需求',...keys.map(k=>w.requirements[k]||'—')],['补正',...r.coeff.map(grade)]])+table(['类型',...elements.slice(0,5)], [['基础攻击',...o.base],['防御减伤 %',...o.guard.slice(0,5)]])
  h+='<p>防御强度 '+o.guard[5]+'　·　最高强化 +'+r.max+'　·　'+variants(o).map(v=>affinities[v.affinityId]||'固有').join(' / ')+'</p>'
  const status=r.data.slice(5).map((v,i)=>v?(i===4&&eternal(id)?'永眠':elements[i+5])+' '+Math.floor(v):'').filter(Boolean);if(status.length)h+='<p>初始异常累积（当前裸点）　'+status.join('　')+'</p>'
  if(o.pose?.some(Boolean))h+='<h3>动作削韧　·　PvE</h3>'+table(['握持',...moves],[['单手',...o.pose.slice(0,6)],['双手',...o.pose.slice(6)]])+'<small>按所列攻击段全命中合计。展开逐段表查看来源。标有候选的动作仍需核实，空白表示缺少记录。</small>'
 }
 if(o.cuts)h+='<h3>减伤率 %　·　强韧度 '+o.poise+'</h3>'+table([...elements.slice(0,5),'打击','斩击','突刺'],[o.cuts.map(x=>round(100-x*100))])+table(['毒','腐败','出血','冻伤','睡眠','发狂','咒死'],[o.res])
 h+='<h3>获取位置</h3>'+locations(o)+'<h3>游戏说明</h3><p class="desc">'+esc(o.desc||o.info||'暂无说明')+'</p>'
 d.innerHTML=h;d.scrollTop=0
}
function locations(o){
 const links=(o.loc||[]).map(([k,id,t])=>'<a href="/?layer='+k+'&target='+id+'">'+names[k]+' · 攻略标记　'+esc(t)+' ↗</a>')
 for(const [k,lot,m,h,x,y] of o.fixed||[])links.push('<div><a href="/?layer='+k+'&target=pin&x='+x+'&y='+y+'&name='+encodeURIComponent(o.n)+'">'+names[k]+' · '+m+'　高度 '+h+' m ↗</a>　<a href="/loot?layer='+k+'&target='+lot+'">查拾取状态 ↗</a></div>')
 if(!links.length)return '<p>暂未关联可靠坐标。商店、任务或随机掉落可能没有固定拾取点。</p>'
 return '<div class="loc">'+links.join('')+'</div><small>攻略标记与游戏固定点可能指向同一处。存档状态仅覆盖固定点。</small>'
}
function favorite(){fav=fav.includes(selected)?fav.filter(x=>x!==selected):[...fav,selected];list()}
function grade(v){return DB.reg.scalingTiers.find(([t])=>v>=t)?.[1]||'—'}
function equip(){
 const o=book[selected]
 if(o.w){setWeapon(o.id);F.move=''}
 else if(o.slot!=null)b.armor[o.slot]=o.id
 else if(['护符','灵药'].includes(o.t)){
  const a=o.t==='护符'?'tal':'mix',i=b[a].indexOf('')
  if(i<0){pop('<h2>选择替换位置</h2>'+b[a].map((id,j)=>btn(esc(book[id].n),"dlg.close();put('"+a+"',"+j+",selected);go('build')")).join(' '));return}
  if(!put(a,i,o.id))return
 }else if(o.id==='G6600')b.aura=o.id;else b.body=o.id
 go('build')
}
function put(a,i,id){
 if(id&&b[a].some((v,j)=>j!==i&&v&&(v===id||a==='tal'&&book[v].group===book[id].group))){toast('同组护符或相同物品不能重复装备');return false}
 b[a][i]=id;return true
}
function setWeapon(id){b.ash='';b.coat='';b.weapon=id;b.aff=variants(book[id])[0].affinityId;b.up=Math.min(b.up,compute(b).max)}
function choices(arr,val,empty=true){return (empty?opt('','未装备',val):'')+arr.map(o=>opt(o.id,o.n,val)).join('')}
function update(){const y=scrollY,opened=[...document.querySelectorAll('.build details')].map(d=>d.open);store();build();document.querySelectorAll('.build details').forEach((d,i)=>d.open=!!opened[i]);window.scrollTo(0,y)}
function build(){
 syncGear();
 const r=compute(b),o=book[b.weapon]
 const gear=(a,i,t,arr)=>sel(t,choices(arr,b[a][i]),"put('"+a+"',"+i+",this.value);update()")
 const by=t=>all.filter(o=>o.t===t)
 app.innerHTML='<div class="between title"><h2>配装模拟　<small>Lv. '+r.level+'</small></h2><div>'+btn('重置','if(confirm("重置当前配装？")){b=init();update()}')+' '+btn('保存方案','savePlan()','primary')+'</div></div><div class="build"><section><h3>出身与加点</h3>'+sel('出身',origins.map((x,i)=>opt(i,x,b.origin)).join(''),'b.origin=+this.value;b.stats=DB.stats[b.origin].slice();update()')+
 b.stats.map((v,i)=>'<label class="stat">'+attributes[i]+'<input type="number" min="'+DB.stats[b.origin][i]+'" max="99" value="'+v+'" onchange="b.stats['+i+']=Math.max(this.min,Math.min(99,Math.floor(+this.value)));update()"><b>→ '+r.stats[i]+'</b></label>').join('')+
 '<small>右列含装备和限时加成。切换出身会重置加点。</small><h3>防具</h3>'+slotNames.map((t,i)=>gear('armor',i,t,all.filter(o=>o.slot===i))).join('')+'</section>'+
 '<section><h3>主手与动作</h3>'+sel('武器',choices(all.filter(o=>o.w),b.weapon,false),'setWeapon(this.value);update()')+
 gearExtras(o)+sel('质变',affList(o).map(v=>opt(v.affinityId,affinities[v.affinityId]||'固有',b.aff)).join(''),'b.aff=+this.value;b.coat=null;update()')+
 sel('强化',Array.from({length:r.max+1},(_,i)=>opt(i,'+'+i,b.up)).join(''),'b.up=+this.value;update()')+
 sel('握持',opt(0,'单手',+b.two)+opt(1,'双手',+b.two),'b.two=!!+this.value;update()')+
 sel('动作',moves.map((v,i)=>opt(i,v,b.action)).join(''),'b.action=+this.value;update()')+
 '<h3>护符</h3>'+b.tal.map((v,i)=>gear('tal',i,'护符 '+(i+1),by('护符'))).join('')+
 '<h3>灵药与增益</h3>'+b.mix.map((v,i)=>gear('mix',i,'露滴 '+(i+1),by('灵药'))).join('')+
 sel('光环',choices([book.G6600],b.aura),'b.aura=this.value;update()')+sel('身体',choices(bodyIds.map(id=>book[id]),b.body),'b.body=this.value;update()')+
 '<label>经过秒数<input type="number" min="0" value="'+b.time+'" onchange="b.time=Math.max(0,+this.value);update()"></label><label>满血条件<input type="checkbox" '+(b.full?'checked':'')+' onchange="b.full=this.checked;if(b.full)b.low=false;update()"></label>'+buffExtra()+[['blood','附近出血'],['rot','附近中毒或腐败'],['bubble','泡状露滴首击']].map(([k,v])=>'<label>'+v+'<input type="checkbox" '+(b[k]?'checked':'')+' onchange="b.'+k+'=this.checked;update()"></label>').join('')+'</section><section id="output">'+report(r)+'</section></div>'
}
function report(r){
 const o=book[b.weapon]
 let h='<small>当前主手　/　PvE</small><h2>'+esc(o.n)+' +'+b.up+'</h2>'
 if(r.lack.length)h+='<p class="warn">需求不足　'+r.lack.map(k=>attributes[keys.indexOf(k)+3]+' '+r.w.requirements[k]).join('　')+'</p>'
 h+='<div class="metrics">'+metric('武器 AR',r.ar)+metric('增益折算',r.power)+metric('动作折算',r.actionPower)+metric('生命',r.hp)+metric('专注',r.fp)+metric('精力',r.sp)+metric('强韧度',r.poise)+metric('动作削韧',esc(r.stance))+metric('精力恢复加值','+'+r.regen)+'</div><small>折算值不含招式倍率或敌人防御，不等同实际伤害。</small>'
 h+='<h3>负重　'+r.weight+' / '+r.capacity+'　'+r.roll+' '+round(r.ratio*100)+'%</h3><progress max="1" value="'+r.ratio+'"></progress>'
 h+=table(['类型','武器','增益后','减伤 %'],elements.slice(0,5).map((name,i)=>[name,Math.floor(r.data[i]),Math.floor(r.dmg[i]),r.def[i]]))
 h+='<p>'+keys.map((k,i)=>attributes[i+3]+' '+grade(r.coeff[i])).join('　')+'</p>'
 if(r.spell.length)h+='<p>施法补正（最高通道） '+Math.max(...r.spell)+'</p>'
 h+='<p>'+r.data.slice(5).map((v,i)=>v?elements[5+i]+' '+Math.floor(v):'').join(' ')+'</p>'
 if(b.aura&&r.stats[6]<25||b.body&&r.stats[6]<(book[b.body].spell?.[1]||0))h+='<p class="warn">信仰不足，按已获得增益预览。</p>'
 h+=benefit29(r);h+=r.warnings.map(t=>'<p class="warn">'+esc(t)+'</p>').join('')
 if(variants(o).length>1)h+=btn('比较全部质变','rank()')
 h+='<small>计入左右手六槽、防具和护符重量。时限从同时生效起算，条件特效仅部分支持。条件恢复独立估算，未模拟持续伤害和部分露滴副作用。</small>'
 return h+'<p>'+btn('进入战斗模拟',"go('fight')",'primary')+'</p>'
}
function savePlan(){
 pop('<h2>保存到本机</h2><input id="pname" maxlength="48" value="'+esc(book[b.weapon].n+' +'+b.up+' · '+(plans.length+1))+'"> '+btn('保存','saveNow()','primary'))
 $('#pname').select()
}
function saveNow(){
 const name=$('#pname').value.trim();if(!name)return
 plans.push({name,b:structuredClone(b)});store();dlg.close();toast('已保存，可前往方案对比')
}
function compare(){
 const rows=plans.map(p=>compute(p.b))
 app.innerHTML='<div class="between title"><h2>方案对比</h2>'+btn('继续配装',"go('build')",'primary')+'</div><section><p>保存在当前浏览器与端口。点击载入后可调整并另存。</p>'+
 (plans.length?table(['名称','武器','等级','AR','增益后','动作','削韧','生命','强韧','负重','操作'],plans.map((p,i)=>{
 const r=rows[i];return [esc(p.name),esc(book[p.b.weapon].n)+' +'+p.b.up+' '+(affinities[p.b.aff]||'固有'),r.level,r.ar,r.power,moves[p.b.action],esc(r.stance),r.hp,r.poise,r.weight+' / '+r.capacity+' '+r.roll,btn('载入',"b=structuredClone(plans["+i+"].b);go('build')")+btn('删除','if(confirm("删除该方案？")){plans.splice('+i+',1);store();compare()}')]})):'<h3>在配装模拟中保存第一份方案</h3>')+'</section>'
}
function maps(){
 app.innerHTML='<h1>交界地拾遗</h1><p>共用本机高清地图，手动勾选和存档状态相互独立。</p><div class="pair">'+['全图攻略','存档查漏'].map((t,i)=>'<section><h2>'+t+'</h2><p>'+(i?'读取已选择的存档，按角色定位未拾取白点。':'搜索攻略标记，记录收集进度。')+'</p>'+Object.entries(names).map(([k,n])=>'<a class="tile" href="'+(i?'/loot':'/')+'?layer='+k+'">'+n+'　↗</a>').join('')+'</section>').join('')+'</div>'
}
$('#about').onclick=()=>pop('<h2>数据与边界</h2><p>本机游戏文本和 regulation.bin 提供物品说明、重量、装备参数和出身曲线。图鉴包括同名条目，编号区分不同记录。</p><p>本机规则 1.17.3 校核武器基础值与强化参数。曲线与异常数据参考 <a target="_blank" rel="noopener" href="https://github.com/ThomasJClark/elden-ring-weapon-calculator">Elden Ring Weapon Calculator</a> 的 1.17 数据。动画事件参考 <a href="https://github.com/AtomechLLC/game-animation-library" target="_blank" rel="noopener">Game Animation Library</a>，倍率与削韧优先使用本机攻击参数。未匹配动作参考 <a href="https://github.com/kideuler/Elden-Ring-Calculator" target="_blank" rel="noopener">社区 1.16 动作表</a>，一周目敌人数据及未匹配动作的削韧来自此前攻略交接包。AR 按未取整分量求和后截断。</p><p>限 PvE。攻击折算只处理已识别的增益，未覆盖所有装备联动、特殊招式、套装被动及 PvP 修正。战斗页按敌人逐段估算，未覆盖全部技能和条件。</p><p>地图沿用交界地拾遗志。存档只读，固定点不包含全部任务、商人或掉落。收藏与方案保存在当前浏览器，清理站点数据会丢失。</p>')
document.querySelectorAll('nav button').forEach(e=>e.onclick=()=>go(e.dataset.page))
Promise.all(['data','battle'].map(s=>fetch('/book/'+s+'.json').then(r=>r.json()))).then(([d,f])=>{B=f;
 DB=d;book=d.items;all=Object.values(book)
 for(const o of all)o.search=fmt([o.n,o.en,o.id,o.info,o.art,o.desc,B.items[o.id]?.class,B.items[o.id]?.special].join(' '))
 b=load('b',init());plans=load('plans',[]);fav=load('fav',[]);selected=load('selected',selected);cat=load('cat',cat);term=load('term','');only=load('only',false)
 prepare();go('book')
}).catch(e=>app.textContent='读取失败 '+e.message)


function rank(){
 const o=book[b.weapon],rs=affList(o).map(w=>compute({...b,aff:w.affinityId})).sort((a,b)=>b.power-a.power)
 pop('<h2>同条件质变对比</h2><p>按增益折算排序。分属性攻击会受到不同减伤。</p>'+table(['质变','AR','增益后','出血','冻伤',''],rs.map(r=>[affinities[r.w.affinityId],r.ar,r.power,Math.floor(r.data[7]),Math.floor(r.data[8]),btn('选用','b.aff='+r.w.affinityId+';b.coat=\'\';dlg.close();update()')])))
}

