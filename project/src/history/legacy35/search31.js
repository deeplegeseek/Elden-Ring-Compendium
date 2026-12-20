
// Search over the original options so native values and onchange handlers remain authoritative.
const tr31=tx30
let open31=null
function close31(){
 if(!open31)return
 const {box,menu,select}=open31
 box.value=select.selectedOptions[0]?.textContent||''
 box.setAttribute('aria-expanded','false')
 box.removeAttribute('aria-activedescendant')
 menu.remove();open31=null
}
function picker31(s){
 if(s.dataset.search31||s.multiple||s.disabled||!s.options.length)return
 s.dataset.search31='1'
 const el=document.createElement('span'),box=document.createElement('input')
 el.className='picker31'
 const title=s.closest('label')?.firstChild?.textContent.trim()||tr31('选择','Select')
 box.placeholder=tr31('输入名称或编号','Name or ID')
 box.setAttribute('role','combobox');box.setAttribute('aria-expanded','false')
 box.setAttribute('aria-autocomplete','list');box.setAttribute('aria-label',title)
 box.autocomplete='off';box.spellcheck=false
 el.append(box);s.after(el)
 box.value=s.selectedOptions[0]?.textContent||''
 box.title=tr31('点开后直接输入中文、英文或编号','Type a Chinese or English name or ID')
 s.hidden=true
 function show(){
  if(open31?.box===box)return
  close31()
  const menu=document.createElement('div')
  menu.id='list31';menu.className='list31';menu.setAttribute('role','listbox');menu.dataset.native=''
  ;(s.closest('dialog')||document.body).append(menu)
  open31={box,menu,select:s}
  box.setAttribute('aria-expanded','true');box.setAttribute('aria-controls',menu.id)
  const r=box.getBoundingClientRect(),width=Math.min(innerWidth-16,Math.max(315,r.width)),above=innerHeight-r.bottom<225&&r.top>innerHeight-r.bottom
  Object.assign(menu.style,{width:width+'px',left:Math.max(8,Math.min(innerWidth-width-8,r.left))+'px',maxHeight:Math.max(100,Math.min(360,above?r.top-12:innerHeight-r.bottom-12))+'px',[above?'bottom':'top']:(above?innerHeight-r.top+4:r.bottom+4)+'px'})
  const opts=Array.from(s.options,(o,i)=>{
   const item=book[o.value],label=o.textContent,alias=item?(EN30?item.n:item.en):''
   return {i,label,alias,id:o.value,disabled:o.disabled,key:fmt([label,alias,o.value,item?.art,item?.alias29,item&&classes30[B.items[o.value]?.class],item&&B.items[o.value]?.class].join(' '))}
  }).filter(o=>!o.disabled)
  let rows=opts,pos=0
  function choose(j){
   if(!rows[j])return
   const old=s.selectedIndex
   s.selectedIndex=rows[j].i;close31();box.blur()
   if(old!==s.selectedIndex)s.dispatchEvent(new Event('change',{bubbles:true}))
  }
  function mark(j){
   if(!rows.length)return
   menu.querySelector('.active')?.classList.remove('active')
   pos=Math.max(0,Math.min(rows.length-1,j))
   const a=menu.children[pos];a.classList.add('active');box.setAttribute('aria-activedescendant',a.id)
   if(a.offsetTop<menu.scrollTop)menu.scrollTop=a.offsetTop
   if(a.offsetTop+a.offsetHeight>menu.scrollTop+menu.clientHeight)menu.scrollTop=a.offsetTop+a.offsetHeight-menu.clientHeight
  }
  function draw(q){
   const words=q.toLowerCase().split(/\s+/).map(fmt).filter(Boolean)
   rows=words.length?opts.filter(o=>words.every(w=>o.key.includes(w))):opts
   if(q)rows.sort((a,b)=>Number([b.label,b.alias,b.id].map(fmt).includes(fmt(q)))-Number([a.label,a.alias,a.id].map(fmt).includes(fmt(q))))
   menu.innerHTML=rows.map((o,j)=>'<div id="pick31-'+j+'" data-i="'+j+'" role="option" aria-selected="'+(s.selectedIndex===o.i)+'">'+esc(o.label)+(o.alias?'<small>'+esc(o.alias+' · '+o.id)+'</small>':'')+'</div>').join('')||'<small>'+tr31('无匹配项，按 Esc 取消','No matches · Esc to cancel')+'</small>'
   menu.scrollTop=0;mark(q?0:rows.findIndex(o=>o.i===s.selectedIndex))
  }
  menu.onmousedown=e=>e.preventDefault()
  menu.onclick=e=>{const hit=e.target.closest('[data-i]');if(hit)choose(+hit.dataset.i)}
  box.oninput=()=>draw(box.value)
  box.onkeydown=e=>{
   if(e.isComposing||e.keyCode===229)return
   if(e.key==='Escape'){e.stopPropagation();e.preventDefault();close31();box.blur()}
   if(e.key==='Enter'){e.preventDefault();choose(pos)}
   if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();mark(pos+(e.key==='ArrowUp'?-1:1))}
   if(e.key==='Tab')close31()
  }
  box.value='';draw('')
 }
 box.onfocus=show;box.onclick=show
 box.onblur=()=>{if(open31?.box===box)close31()}
}
function refresh31(){
 if(open31&&!open31.box.isConnected)close31()
 for(const s of document.querySelectorAll('main select, dialog select')){
  if(!s.dataset.search31)picker31(s)
  else if(open31?.select!==s&&s.nextElementSibling?.classList.contains('picker31'))s.nextElementSibling.firstChild.value=s.selectedOptions[0]?.textContent||''
 }
}
function init31(){
 let queued=false
 const schedule=()=>{if(!queued){queued=true;queueMicrotask(()=>{queued=false;refresh31()})}}
 new MutationObserver(schedule).observe(document.body,{childList:true,subtree:true,characterData:true})
 window.addEventListener('resize',()=>open31?.box.blur())
 document.addEventListener('scroll',e=>{if(open31&&e.target!==open31.menu)open31.box.blur()},true)
 document.addEventListener('pointerdown',e=>{if(open31&&!open31.menu.contains(e.target)&&e.target!==open31.box)open31.box.blur()},true)
 schedule()
}
const terms31={
 '武器 AR':['武器面板攻击','Weapon AR','当前强化、质变和属性补正后的物理、魔力、火、雷、圣之和。尚未计入附魔、伤害增益、招式倍率和敌方防御。AR 是 Attack Rating 的缩写。','Sum of five damage types after upgrade, affinity and scaling. Excludes coating, attack buffs, motion values and target defense. AR means Attack Rating.'],
 '增益折算':['附魔与增益后攻击','Buffed attack','把可计入的附魔和通用增益分别应用到各属性，再相加取整。各属性仍会分别经过敌方防御。','Adds modeled coatings and general buffs by damage type, then sums and rounds down. Each damage type still faces defense.'],
 '动作折算':['含动作加成的攻击','Attack with move bonuses','在增益后攻击的基础上，计入仅限所选动作的加成，例如跳跃攻击护符。这里没有乘招式本身的倍率。想看敌人掉多少血，请到战斗模拟查看预计直伤。','Includes modeled bonuses specific to the selected move, such as jump attacks. Does not multiply by the motion value. See Combat for damage after defense.'],
 '强韧度':['装备强韧度','Equipment poise','影响自己被击中时能否继续动作。这里显示防具与已计入的护符折算值，不含攻击时的临时强韧。','Your resistance to being interrupted, from armor and modeled talismans. Excludes temporary attack poise.'],
 '动作削韧':['对敌削韧','Stance damage','命中会消耗敌人的架势。累计到阈值可能使其失衡。这里是配装页的参考值，逐段数值看战斗模拟。','Depletes the enemy stance meter. This is a build preview. See Combat for hit details.'],
 '削韧':['对敌削韧','Stance damage','消耗目标架势的数值，不是生命伤害，也不是自身的抗打断能力。','Damage to enemy stance, separate from HP damage and your own poise.'],
 '预计直伤':['预计扣血','Estimated HP damage','各命中段分别计算防御和减伤后，再把每段的整数伤害相加。未计入异常爆发、持续掉血或特殊部位。','Sums damage rounded down per hit after defense and negation. Excludes status bursts, damage over time and weak points.'],
 '失衡阈值':['敌人失衡阈值','Stance threshold','目标在没有恢复的情况下，通常需要累计这么多削韧才会失衡。特殊机制可能例外。','Stance damage required before recovery. Special enemies may have different mechanics.'],
 '恢复延迟（秒）':['架势恢复延迟（秒）','Stance recovery delay (s)','敌人停止受到削韧后，开始恢复架势前的等待时间。','Time before stance starts recovering after stance damage stops.'],
 '精力恢复加值':['每秒额外回复精力','Extra stamina per second','已计入的装备和增益额外提供的恢复速度，不含基础恢复。','Extra regeneration from modeled equipment and buffs, excluding base recovery.'],
 '预计击杀次数':['预计击杀动作数','Moves to defeat','按相同动作重复全中估算。一次动作可能打中多段。','Assumes the same action connects fully each time. A move can contain several hits.'],
 '每次失衡所需动作':['预计失衡动作数','Moves to stagger','失衡阈值除以本次削韧，向上取整。间隔太长可能触发架势恢复。','Stance threshold divided by stance damage, rounded up. Long gaps may allow recovery.'],
 '生命':['最大生命','Max HP','能承受的生命损失上限。','Maximum health.'],
 '专注':['最大专注','Max FP','施法和战技消耗的资源。','Resource spent on spells and skills.'],
 '精力':['最大精力','Max stamina','攻击、翻滚和格挡所用的资源。','Resource used by attacks, rolls and blocks.']
}
function metric31(k,v){
 const t=terms31[k]
 if(!t)return '<div><small>'+k+'</small><b>'+v+'</b></div>'
 const msg=tr31(t[2],t[3])
 return '<div data-native><button type="button" class="why31" title="'+esc(msg)+'" onclick="explain31(\''+k+'\')">'+esc(tr31(t[0],t[1]))+' ⓘ</button><b>'+v+'</b></div>'
}
function explain31(k){
 const t=terms31[k]
 pop('<article data-native><h2>'+esc(tr31(t[0],t[1]))+'</h2><p>'+esc(tr31(t[2],t[3]))+'</p>'+gloss31()+'</article>')
}
function gloss31(){
 return '<details data-native class="guide31"><summary>'+tr31('怎么看这些数字？','How to read these stats')+'</summary><p>'+tr31('先看自己的面板攻击，再看动作加成。战斗模拟会继续计算招式倍率和目标防御，得到预计扣血。','Start with attack rating, then apply move bonuses. Combat applies motion values and target defenses to estimate HP loss.')+'</p>'+Object.values(terms31).map(t=>'<p><strong>'+esc(tr31(t[0],t[1]))+'</strong><br>'+esc(tr31(t[2],t[3]))+'</p>').join('')+'</details>'
}

