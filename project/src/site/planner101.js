
// Only the build crosses this boundary. Character names, save paths, inventory,
// bookmarks, combat history and private plans never belong in a share code.
const flags101='two leftTwo42 full low blood rot madness sleep kill spirit crit oil bubble perfume101 stance101 zone'.split(' ')
const fields101=['origin','stats','armor','tal','mix','aura','body','time','rune30','spares',...flags101]
const className101=i=>tx30(origins[i],['Vagabond','Warrior','Hero','Bandit','Astrologer','Prophet','Confessor','Samurai','Prisoner','Wretch'][i])
const affinityName101=i=>tx30(affinities[i],['Standard','Heavy','Keen','Quality','Fire','Flame Art','Lightning','Sacred','Magic','Cold','Poison','Blood','Occult'][i])
function cleanBuild101(c){
 const x={...init(),...copy39(c)}
 for(const k of fields101)if(c[k]!==undefined)x[k]=c[k]
 x.left39=copy39(left39(c));x.reserve39={}
 for(const i of [0,1,3,4])if(c.reserve39?.[i])x.reserve39[i]=copy39(c.reserve39[i])
 return x
}
function checkBuild101(x){
 const fail=()=>{throw Error('Invalid build')}
 const obj=a=>a&&a.constructor===Object,ids=a=>a.every(v=>typeof v==='string'&&(!v||/^[A-Z]\d+$/.test(v)&&book[v]))
 const hand=g=>{
  if(!obj(g)||!ids([g.weapon,g.coat,g.ash,g.coatCast101])||!Number.isInteger(g.aff)||!Number.isInteger(g.up)||!Number.isInteger(g.coatLevel101)||g.coatLevel101<0||!Number.isFinite(g.correction)||!valid39(g))fail()
  if(!validCoatTool102(g))fail()
 }
 if(!obj(x)||!Array.isArray(x.spares)||x.spares.length!==5||!obj(x.reserve39)||![x.stats,x.armor,x.tal,x.mix,x.spares].every(Array.isArray)||!obj(x.left39))fail()
 if(JSON.stringify(x)!==JSON.stringify(cleanBuild101(x))||x.leftTwo42&&(x.two||!x.left39.weapon))fail()
 if(!Number.isInteger(x.origin)||!DB.stats[x.origin]||x.stats.some((v,i)=>v<DB.stats[x.origin][i])||!Number.isFinite(x.time)||x.time<0||x.full&&x.low||flags101.some(k=>k in x&&typeof x[k]!=='boolean'))fail()
 if(!ids([...x.tal,...x.armor,...x.mix,...x.spares,x.aura,x.body,x.rune30??''])||x.armor.some((v,i)=>v&&book[v].slot!==i)||x.tal.some(v=>v&&book[v].t!=='护符')||x.mix.some(v=>v&&book[v].t!=='灵药'))fail()
 if(x.rune30&&x.rune30!=='G190'&&book[x.rune30].t!=='大卢恩'||['aura','body'].some(k=>x[k]&&B.buffCatalog[x[k]]?.group!==k))fail()
 hand(x);hand(x.left39);Object.values(x.reserve39).forEach(hand)
 validate32({schemaVersion:34,appVersion:'1.01',sha256:B.meta.sha256,state:{'desk.b':JSON.stringify(x)}})
 return x
}
async function pack101(c){
 const json=JSON.stringify([B.meta.sha256,checkBuild101(cleanBuild101(panel40(c)))])
 const compress='CompressionStream' in window&&'DecompressionStream' in window
 let bytes=new TextEncoder().encode(json)
 if(compress)bytes=new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer())
 return 'ER1.'+(compress?'D':'J')+'.'+btoa(String.fromCharCode(...bytes)).replaceAll('+','-').replaceAll('/','_').replace(/=+$/,'')
}
async function unpack101(code){
 if(code.length>12000||!/^ER1\.[DJ]\.[a-zA-Z0-9_-]+$/.test(code))throw Error('Format')
 const bytes=Uint8Array.from(atob(code.slice(6).replaceAll('-','+').replaceAll('_','/')),s=>s.charCodeAt(0))
 let stream=new Blob([bytes]).stream()
 if(code[4]==='D')stream=stream.pipeThrough(new DecompressionStream('deflate'))
 const reader=stream.getReader(),out=new Uint8Array(32768)
 let n=0
 for(;;){
  const {done,value}=await reader.read();if(done)break
  if(n+value.length>out.length){await reader.cancel();throw Error('Size')}
  out.set(value,n);n+=value.length
 }
 const doc=JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(out.subarray(0,n)))
 if(!Array.isArray(doc)||doc.length!==2||doc[0]!==B.meta.sha256)throw Error('Version')
 return checkBuild101(doc[1])
}
async function share101(){
 const t=tx30
 pop('<div data-native class="share101"><h2>'+t('分享与导入配装','Share or import a build')+'</h2><small>'+t('只含当前配装和战场条件。粘贴其他分享码可先预览。','Only gear, stats and conditions. Paste another code to preview.')+'</small><textarea spellcheck="false" aria-label="'+t('配装分享码','Build code')+'" id="code101" maxlength="12000"></textarea>'+btn(t('复制分享码','Copy code'),'copyCode101()')+btn(t('导出图片','Export PNG'),'card101()')+btn(t('预览导入','Preview import'),'preview101()','primary')+'<p id="preview101" role="status"></p></div>')
 const area=$('#code101'),preview=$('#preview101')
 area.oninput=()=>preview.replaceChildren()
 try{const code=await pack101(b);if(!area.value)area.value=code}
 catch{preview.textContent=t('此配装无法分享，请检查加点、武器与增益。','Check stats, gear and buffs before sharing.')}
}
async function copyCode101(){
 const area=$('#code101');area.select()
 try{await navigator.clipboard.writeText(area.value);toast(tx30('已复制','Copied'))}
 catch{toast(tx30('按 Ctrl+C 复制','Press Ctrl+C to copy'))}
}
async function preview101(){
 const area=$('#code101'),code=area.value.trim(),preview=$('#preview101'),t=tx30
 preview.replaceChildren()
 try{
  const x=await unpack101(code),r=compute(x)
  if(area.value.trim()!==code)return
  preview.textContent='Lv. '+r.level+' · '+[className101(x.origin),name39(x.weapon)+' +'+x.up,name39(x.left39.weapon),x.stats.join(' / ')].join(' · ')+' '
  const apply=document.createElement('button');apply.className='primary';apply.textContent=t('替换当前配装','Replace current build')
  apply.onclick=()=>{if(area.value.trim()!==code)return;b=x;syncGear();F.leftSkill41=leftGrip42(b);F.buff41=false;simulationKey='';dlg.close();update()}
  preview.append(apply)
 }catch{preview.textContent=t('分享码无效或游戏规则版本不符，当前配装未改动。','Invalid code or different regulation. Nothing changed.')}
}
function card101(){
 const c=document.createElement('canvas'),ctx=c.getContext('2d'),t=tx30,r=compute(panel40(b))
 c.width=1440;c.height=1120;ctx.scale(2,2);ctx.fillStyle='#101715';ctx.fillRect(0,0,720,560)
 function line(s,x,y,size=16,color='#e9e9dd',limit=630){
  ctx.fillStyle=color;ctx.font=size+'px "Microsoft YaHei", sans-serif';ctx.fillText(s,x,y,limit)
 }
 const gold='#e5c787',muted='#afc3b8'
 line(t('法环研习录','Elden Ring Compendium')+'   /   '+className101(b.origin)+'    Lv. '+r.level,36,54,26,gold)
 line('HP '+r.hp+'      FP '+r.fp+'      '+t('精力 ','Stamina ')+r.sp+'      '+t('强韧度 ','Poise ')+r.poise+'      '+t('负重 ','Load ')+r.weight+' / '+r.capacity,36,97)
 b.stats.forEach((v,i)=>{const x=36+82*i;line(EN30?['VIG','MND','END','STR','DEX','INT','FAI','ARC'][i]:attributes[i],x,146,14,muted);line(v,x,178,23,gold)})
 const hand=g=>name39(g.weapon)+(g.weapon?' +'+g.up+'   '+[affinityName101(g.aff),g.ash&&name39(g.ash),g.coat&&name39(g.coat)].filter(Boolean).join(' · '):'')
 const names=ids=>ids.filter(Boolean).map(name39).join('  /  ')||'—'
 ;[[t('右手','Right'),hand(b)],[t('左手','Left'),hand(left39(b))],[t('防具','Armor'),names(b.armor)],[t('护符','Talismans'),names(b.tal)],[t('灵药','Physick'),names(b.mix)],[t('增益','Buffs'),names([b.rune30,b.aura,b.body])]].forEach(([k,v],i)=>{const y=225+i*48;ctx.fillStyle='#26342e';ctx.fillRect(36,y-26,648,1);line(k,36,y,15,muted,90);line(v,135,y,16,'#edeada',548)})
 line(t('配装预览   /   基础加点   ·   详细条件见分享码','Build preview   /   base stats   ·   use the code for all conditions'),36,523,14,gold)
 const a=document.createElement('a');a.href=c.toDataURL('image/png');a.download='EldenRing-Build-Lv'+r.level+'.png';a.click()
}
function locate101(el){
 const list=$('#results');if(!list||!el)return
 list.scrollTop+=el.getBoundingClientRect().top-list.getBoundingClientRect().top-12
}
function origins101(){
 return DB.stats.map((row,i)=>{
  const stats=row.map((n,j)=>Math.max(n,b.stats[j]))
  return {i,stats,level:stats.reduce((s,v)=>s+v,0)-79}
 }).sort((a,b)=>a.level-b.level||a.i-b.i)
}
function chooseOrigin101(){
 const rows=origins101()
 pop('<h2>'+tx30('满足当前加点的最低等级','Lowest level for this build')+'</h2>'+table(['出身','等级',...attributes,''],rows.map(o=>[origins[o.i],(o.level===rows[0].level?'★ ':'')+o.level,...o.stats,btn(tx30('采用','Apply'),'b.origin='+o.i+';b.stats=['+o.stats+'];dlg.close();update()')]))+'<small>'+tx30('按裸点计算。低于新出身初值的属性会升至该初值。','Base stats only. Stats below the new class minimum increase to that minimum.')+'</small>')
}
// Scaling breakpoints are read per active attack channel, not a universal cap.
function curveMarkers101(i,r){
 const w=r.w,marks=new Set(),key=keys[i-3]
 const add=values=>values.filter(v=>Number.isFinite(v)&&v>1&&v<99).forEach(v=>marks.add(v))
 if(i<3){
  add(DB.curves[i].slice(1,4))
  if(i===2)add(DB.curves[3].slice(1,4))
 }else{
  for(const [channel,value] of w.attack){
   if(+channel>=5||!value)continue
   const correction=DB.reg.attackElementCorrects[w.attackElementCorrectId][channel]?.[key]
   if(!correction||correction===true&&!r.coeff[i-3])continue
   const graph=DB.reg.calcCorrectGraphs[w.calcCorrectGraphIds?.[channel]??0]
   if(graph)add(graph.slice(1,-1).map(p=>p.maxVal))
  }
 }
 if(!marks.size)return ''
 const points=[...marks].sort((a,b)=>a-b),strength=i===3&&((b.two&&!w.paired)||[50,51,53,56].includes(w.weaponType)),now=strength?Math.floor(r.stats[i]*1.5):r.stats[i]
 return '<div class="curve101"><progress value="'+Math.min(now,99)+'" max="99"></progress>'+points.map(n=>'<i style="left:'+n/99*100+'%"></i>').join('')+'</div><small>'+tx30('有效值 ','Effective ')+now+tx30(' · 曲线节点 ',' · Breaks ')+points.join(' / ')+'</small>'
}
function statsPanel101(r){
 const t=tx30
 return '<div class="micro101">'+btn(t('比较最低等级出身','Compare starting classes'),'chooseOrigin101()')+'<details><summary>'+t('再加 1 点的收益','Next point gains')+'</summary>'+
 b.stats.map((n,i)=>{
  const next=compute({...panel40(b),stats:b.stats.map((x,j)=>j===i?Math.min(n+1,99):x)})
  const gains=['hp','fp','sp','capacity','ar'].map((k,z)=>[t(['生命','专注','精力','负重上限','攻击力'][z],['HP','FP','Stamina','Load','Attack'][z]),round(next[k]-r[k])]).filter(x=>x[1]).map(([k,v])=>k+' '+(v>0?'+':'')+v)

  return '<div class="gain101"><span>'+attributes[i]+' '+n+'</span><b>'+(n>=99?t('已满','Max'):gains.join(' · ')||t('面板无变化','Unchanged'))+'</b></div>'
    +curveMarkers101(i,r)
 }).join('')+'<small>'+t('按当前右手武器面板计算，攻击成长节点随武器和质变变化。','Uses right-hand rating. Scaling varies with weapon and affinity.')+'</small></details></div>'
}
let armorPref101={bag:false,lock:[false,false,false,false],goal:51,limit:.7,kind:0}
function armourControls101(){
 const t=tx30,p=armorPref101
 return '<details class="solver101"><summary>'+t('按强韧度搭配防具','Optimize armor')+'</summary><small>'+t('勾选锁定部位。默认从全图鉴中搭配。','Select slots to lock. Uses the full catalog by default.')+'</small>'+
 (owned101.size?'<label class="bag102" data-native><input type="checkbox" '+(p.bag?'checked':'')+' onchange="armorPref101.bag=this.checked">'+t('只用随身及当前装备的防具','Use only imported and equipped armor')+'</label>':'')+
 '<div class="locks101">'+slotNames.map((s,i)=>'<label><input type="checkbox" '+(p.lock[i]?'checked':'')+' onchange="armorPref101.lock['+i+']=this.checked">'+s+'</label>').join('')+'</div>'+
 '<label>'+t('最低强韧度','Min poise')+'<input id="goal101" type="number" min="0" max="999" value="'+p.goal+'" onchange="armorPref101.goal=Math.min(999,Math.max(0,Math.floor(+this.value)));this.value=armorPref101.goal"></label>'+
 [51,101].map(n=>btn(n+' '+t('强韧','poise'),'armorPref101.goal=document.getElementById("goal101").value='+n)).join(' ')+
 sel(t('负重限制','Load limit'),opt(.3,t('轻负重 <30%','Light <30%'),p.limit)+opt(.7,t('中或轻 <70%','Medium or light <70%'),p.limit),'armorPref101.limit=+this.value')+
 sel(t('优先提高减伤','Maximize negation'),[...elements.slice(0,5),'打击','斩击','突刺'].map((k,i)=>opt(i,k,p.kind)).join(''),'armorPref101.kind=+this.value')+btn(t('计算搭配','Find set'),'suggestArmor101()','primary')+'</details>'
}
// Keep only non-dominated partial sets at each slot. Head effects may change
// endurance or capacity, so test each head against the frontier separately.
function solveArmor101(c,p,items=all){
 const options=i=>p.lock[i]?[book[c.armor[i]]||null]:[null,...items.filter(o=>o.slot===i)]
 const factor=o=>(o?.cuts[p.kind]??1)*(o?.effect?.['def'+(p.kind<5?p.kind:0)]??1)
 let frontier=[{ids:[],weight:0,poise:0,d:1}]
 for(const slot of [2,3,1]){
  const next=new Map()
  for(const o of options(slot))for(const a of frontier){
   const weight=round(a.weight+(o?.weight||0)),poise=round(a.poise+(o?.poise||0)),key=weight+'|'+poise,d=a.d*factor(o)
   if(!next.has(key)||next.get(key).d>d)next.set(key,{ids:a.ids.concat(o?.id||''),weight,poise,d})
  }
  const best=new Map()
  frontier=[]
  for(const a of [...next.values()].sort((a,b)=>a.weight-b.weight||b.poise-a.poise||a.d-b.d)){
   let omit=false
   for(const [poise,d] of best)if(poise>=a.poise&&d<=a.d){omit=true;break}
   if(!omit){best.set(a.poise,a.d);frontier.push(a)}
  }
 }
 let result=null
 for(const head of options(0)){
  const base=compute({...c,armor:[head?.id||'','','','']})
  const mult=base.mul.toughnessDamageCutRate||1
  for(const set of frontier){
   const weight=round(base.weight+set.weight)
   if(weight/base.capacityRaw101>=p.limit)break
   if(Math.floor((set.poise+(head?.poise||0))/mult+.00001)<p.goal)continue
   const d=set.d*factor(head)
   if(result&&(d>result.d||d===result.d&&weight>=result.weight))continue
   const armor=[head?.id||'',set.ids[2],set.ids[0],set.ids[1]],r=compute({...c,armor})
   if(r.ratio<p.limit&&r.poise>=p.goal)result={armor,r,d,weight}
  }
 }
 return result
}
function armorPool102(c,p){
 if(!p.bag||!owned101.size)return all
 return all.filter(o=>o.slot!=null&&(owned101.has(o.id)||c.armor.includes(o.id)))
}
function suggestArmor101(){
 const t=tx30,x=solveArmor101(panel40(b),armorPref101,armorPool102(b,armorPref101))
 if(!x){toast(armorPref101.goal>100&&!b.tal.includes('A1210')?t('仅防具最高 100 强韧，可尝试装备大山羊护符后重算。','Armor alone caps at 100 poise. Try the Bull-Goat’s Talisman.'):t('当前锁定和负重限制下没有符合条件的防具','No set fits the locked slots and load limit'));return}
 const {armor,r}=x
 pop('<h2>'+t('防具搭配预览','Armor preview')+'</h2>'+table([t('部位','Slot'),t('当前','Current'),t('建议','Suggested')],armor.map((v,i)=>[slotNames[i],esc(name39(b.armor[i])),esc(name39(v))]))+'<p>'+t('强韧度 ','Poise ')+r.poise+' · '+t('负重 ','Load ')+round(r.ratio*100)+'% · '+t('所选减伤 ','Negation ')+r.def[armorPref101.kind]+'%</p>'+btn(t('采用这套防具','Apply set'),'b.armor='+JSON.stringify(armor)+';dlg.close();update()','primary'))
}

// Catalog, sources and planner utilities for 1.01.
let research101=localStorage.getItem('desk.research101')==='1',sub101='',sort101='',lastCat101=''
function researchButton101(){
 return '<span data-native>'+btn(tx30('考据模式','Evidence')+' · '+(research101?tx30('开','On'):tx30('关','Off')),"research101=!research101;localStorage.setItem('desk.research101',+research101);this.parentElement.outerHTML=researchButton101();go(page)",research101?'on':'')+'</span>'
}
const shape101={
 sword:'M3 21l5-5m-4-4 8 8M7 14 17 3l4-1-1 5-10 10',
 axe:'M5 22 18 2M9 5q3 5 12 6L17 19Q10 14 5 12Z',
 hammer:'M7 22 15 9M7 8l5-6 10 7-4 6z',
 spear:'M3 21 15 9m-2 2 3-7 6-2-2 6-7 3z',
 bow:'M3 4q13-2 17 17L3 4Zm1 16L20 4m-5 0h5v5',
 staff:'M6 22 14 8m0 0-1-5 5-2 3 5-4 4Z',
 seal:'M12 3a9 9 0 1 0 .1 0M9 18l3-12 3 12M7 14h10',
 shield:'M3 5 12 2l9 3q0 13-9 17Q3 18 3 5ZM12 2v20',
 head:'M4 18V9a8 7 0 0 1 16 0v9l-6 3v-8h4v-3H6v3h4v8Z',
 body:'M8 3 2 7l2 6 3-2v10h10V11l3 2 2-6-6-4q-4 6-8 0Z',
 arm:'M6 20 4 8q0-3 3 0l1 4V4q1-3 3 0v6-7q2-3 3 1v6-5q2-2 3 1v7l2-3q3-1 2 2l-5 9Z',
 leg:'M5 3h14v18h-5l-2-10-2 10H5ZM5 7h14',
 magic:'M12 2l7 10-7 10-7-10ZM12 2v20M5 12h14',
 fire:'M12 2q0 6-6 10-5 9 6 10 9 0 7-10l-3 3q2-8-4-13Z',
 bolt:'M14 2 4 14h7l-1 8 10-13h-7Z',
 holy:'M12 1v22M1 12h22M8 8l8 8m0-8-8 8M12 5a7 7 0 1 0 .1 0',
 poison:'M12 21V8m0 7Q1 17 3 6q9 0 9 9Zm0-3Q11 2 21 3q0 10-9 9Z',
 rot:'M12 10C3-9-1 17 10 12c-17 9 8 14 2 1 8 18 17-6 2-1 17-4 0-17-2-2Z',
 blood:'M12 2C8 9 4 12 5 16a7 7 0 0 0 14-1q0-4-7-13ZM8 15l2 3',
 frost:'M12 2v20M3 7l18 10M3 17 21 7M9 3l3 3 3-3M9 21l3-3 3 3',
 sleep:'M16 2C-1 2-1 23 15 21l6-4C9 20 7 6 16 2Z',
 madness:'M2 12Q12-2 22 12 12 26 2 12ZM12 8a4 4 0 1 0 .1 0',
 death:'M5 20 19 4M5 4l14 16M12 3v18M4 12h16',
 flask:'M9 3h6m-5 0v6L4 18q-1 3 3 3h10q4 0 3-3l-6-9V3M7 14h10'
}
function icon101(k){
 return '<svg class="icon101 '+k+'" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="'+shape101[k]+'"/></svg>'
}
const types101={5:['大剑','Greatsword'],11:['大曲剑','Curved Greatsword'],13:['刀','Katana'],16:['重刺剑','Heavy Thrusting Sword'],24:['连枷','Flail'],33:['徒手','Unarmed'],57:['辉石杖','Glintstone Staff'],65:['小盾','Small Shield'],67:['中盾','Medium Shield'],69:['大盾','Greatshield'],90:['突刺盾','Thrusting Shield'],92:['反手剑','Backhand Blade'],93:['轻大剑','Light Greatsword'],94:['大刀','Great Katana']}
function type101(o){
 if(o.slot!=null)return tx30(slotNames[o.slot],['Head','Chest','Hands','Legs'][o.slot])
 const z=B.items[o.id],cls=z?.class
 return types101[z?.typ]?tx30(...types101[z.typ]):tx30(classes30[cls]||cls||o.t,cls||'Weapon')
}
function itemIcon101(o){
 const k=B.items[o.id]?.typ
 return icon101(o.slot!=null?['head','body','arm','leg'][o.slot]:o.w?([65,67,69,90].includes(k)?'shield':k===57?'staff':k===61?'seal':[17,19].includes(k)?'axe':[21,23,24,41].includes(k)?'hammer':[25,28,29].includes(k)?'spear':k>=50&&k<=56?'bow':'sword'):({'祷告':'holy','魔法':'magic','护符':'seal','灵药':'flask','战灰':'fire','大卢恩':'holy','弹药':'bow'})[o.t]||'flask')
}
function filters101(){
 const t=tx30
 if(lastCat101!==cat){sub101=sort101='';lastCat101=cat}
 const options=[['',t('默认排序','Default')],['weight',t('重量从轻到重','Lightest first')]]
 let extra=''
 if(cat==='武器'||cat==='防具'){
  const a=new Map()
  for(const o of all)if(o.t===cat)a.set(String(o.slot??B.items[o.id]?.typ),type101(o))
  extra=sel(t('细分','Type'),opt('',t('全部','All'),sub101)+[...a].sort((a,b)=>+a[0]-b[0]).map(([k,v])=>opt(k,v,sub101)).join(''),'sub101=this.value;list()')
  if(cat==='武器')options.push(['ar',t('满强化 · 最佳质变 ↓','Max attack · best affinity ↓')],['baseAR',t('满强化 · 原始质变 ↓','Max attack · default affinity ↓')],['guard',t('基础防御强度 ↓','Guard boost ↓')],['critical',t('致命一击 ↓','Critical ↓')])
  else options.push(['poise',t('强韧度 ↓','Poise ↓')],['ratio',t('强韧度 / 重量 ↓','Poise / weight ↓')])
 }
 if(['魔法','祷告'].includes(cat))options.push(['fp',t('基础 FP ↑','Base FP ↑')])
 return '<div class="filter101" data-native>'+extra+sel(t('排序','Sort'),options.map(([k,v])=>opt(k,v,sort101)).join(''),"sort101=this.value;selected='';list();document.getElementById('sortHint102').hidden=!['ar','baseAR'].includes(sort101)",true)+'<small id="sortHint102" '+(['ar','baseAR'].includes(sort101)?'':'hidden')+'>'+t('按当前属性单手试算，未计附魔。','Single hand, current stats, no coating.')+'</small></div>'
}
let rankCache102={key:'',scores:new Map()}
function rankList101(matches,best=new Map()){
 const scores=new Map()
 if(!sort101)return scores
 const stats=['ar','baseAR'].includes(sort101)?compute(panel40(b)).stats:null
 const key=stats?sort101+'|'+stats.join():null
 if(stats&&key!==rankCache102.key)rankCache102={key,scores:new Map()}
 for(const o of matches){
  if(stats){
   let entry=rankCache102.scores.get(o.id)
   if(!entry){
    const ws=variants(o)
    for(const w of (sort101==='ar'?ws:ws.slice(0,1))){
     const {ar}=weaponStats(w,99,stats,false)
     if(!entry||entry.ar<ar)entry={ar,aff:w.affinityId}
    }
    if(entry)rankCache102.scores.set(o.id,entry)
   }
   if(entry){
    scores.set(o.id,entry.ar)
    if(sort101==='ar')best.set(o.id,affinityName101(entry.aff)||tx30('固有','Unique'))
   }
   continue
  }
  const value=sort101==='ratio'?round(o.poise/o.weight):sort101==='guard'?o.guard[5]:sort101==='critical'?o.critical101:sort101==='fp'?o.spell?.[3]:o[sort101]
  if(Number.isFinite(value))scores.set(o.id,value)
 }
 const dir=['weight','fp'].includes(sort101)?1:-1
 matches.sort((a,b)=>dir*((scores.get(a.id)??dir*Infinity)-(scores.get(b.id)??dir*Infinity)))
 return scores
}
function summary101(o){
 if(!o.w&&o.slot==null&&!o.weight)return ''
 const v=o.w?variants(o)[0]:null
 const vals=[v||o.slot!=null?type101(o):'',tx30('重量 ','Weight ')+o.weight,v?tx30('最高 +','Max +')+(DB.reg.reinforceTypes[v.reinforceTypeId].length-1):'',o.art?tx30(o.art,Object.keys(DB.dict30).find(k=>DB.dict30[k]===o.art)||o.art):'',v?tx30('致命一击 ','Critical ')+o.critical101:'']
 return '<div class="summary101" data-native>'+vals.filter(Boolean).map(x=>'<span>'+esc(x)+'</span>').join('')+'</div>'
}
function attribute101(i,label){
 return icon101(['sword','magic','fire','bolt','holy','poison','rot','blood','frost','sleep','madness','death'][i])+label
}
function enemyTables101(e){
 const t=tx30
 return table(['属性',...channels.map((c,i)=>attribute101(i<4?0:i-3,c))],[['防御',...e.d],['减伤 %',...e.cut.map(v=>'<b class="'+(v<0?'low101':v>=40?'high101':'')+'">'+esc(v)+'</b>')]])+
 table(['毒','腐败','出血','冻伤','睡眠','发狂','咒死'].map((s,j)=>attribute101(j+5,s)),[e.res.map((v,i)=>v==='Immune'?'<span data-native class="immune101" title="'+(research101?'SpEffect '+(e.immune101?.[i]||''):t('该异常无效','No buildup'))+'">'+t('免疫','Immune')+'</span>':v==null||v===''?'<span data-native title="'+t('缺少可靠阈值','No verified threshold')+'">'+t('待核','Unknown')+'</span>':esc(v))])+
 '<small data-native>'+t('异常为一周目首轮阈值。负减伤代表额外伤害。','First buildup threshold in NG. Negative negation increases damage.')+'</small>'+
 '<details '+(research101?'open':'')+'><summary>'+t('参数来源与核验依据','Sources and checks')+'</summary>'+badge34(e)+source32(e)+evidence29(e)+gear28(e)+'</details>'
}
