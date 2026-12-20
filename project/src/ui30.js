let status30=sessionStorage.getItem('state30')||'all'
const statuses30={all:['全部数值状态','All coverage'],values:['有数值','Values listed'],partial:['部分待核','Partial'],pending:['效果待核','Unverified'],utility:['功能或材料','Utility or material']}
function select30(){
 return sel(tx30('数值筛选','Effect coverage'),Object.entries(statuses30).map(([k,v])=>opt(k,tx30(...v)+' · '+(k==='all'?all.length:all.filter(o=>o.state30===k).length),status30)).join(''),'status30=this.value;sessionStorage.setItem("state30",status30);list()')
}
function numbers30(o){
 const pending=['partial','pending'].includes(o.state30)
 let s='<section class="facts30" data-native><div class="between"><b>'+tx30('效果与数值','Effect values')+'</b><strong class="'+(pending?'warn':'gold')+'">'+tx30(...statuses30[o.state30])+'</strong></div>'
 if(o.hint30)s+='<p>'+esc(tx30(...o.hint30))+'</p>'
 if(o.t==='大卢恩')s+='<small>'+tx30('装备后使用卢恩弯弧激活，死亡后失效。','Equip and use a Rune Arc. The blessing expires on death.')+'</small>'+btn(tx30('模拟已激活的恩惠','Simulate blessing'),'b.rune30=selected;go("build")')
 for(const [z,en,id,fields] of o.numbers30||[]){
  s+='<h4>'+esc(tx30(z,en))+' · '+id+'</h4><div class="metrics">'+fields.map(([a,b,v])=>metric(esc(tx30(a,b)),esc(v))).join('')+'</div>'
 }
 if(o.numbers30)s+='<small>'+tx30('本机规则 1.17.3。不同编号可能是替换或条件分支，请勿直接相加。弹道与内部效果时长不等于最终生效时长。','Local 1.17.3 parameters. Separate IDs can replace one another or require conditions. Do not sum them. Internal durations may differ from gameplay.')+'</small>'
 if(pending)s+='<p class="warn">'+tx30('效果、条件或实际结算尚未全部核实。未列出的数值不能按零处理。','Effect coverage is incomplete. Missing values do not mean zero.')+'</p>'
 else if(o.state30==='values')s+='<small>'+tx30('数值见本卡或下方面板，仅代表已列字段。','See this card and the panels below. Only listed fields are covered.')+'</small>'
 else s+='<small>'+tx30('功能或材料条目，按游戏说明使用。','Utility or material. See in-game description.')+'</small>'
 return s+'</section>'
}
function rune30(r){
 const id=b.rune30,o=book[id]
 let s=sel(tx30('大卢恩 · 假设已使用弯弧','Great Rune · active'),opt('',tx30('不启用','Disabled'),id||'')+opt('G190',tx30('仅卢恩弯弧（估计）','Rune Arc only (estimate)'),id)+all.filter(v=>v.t==='大卢恩').map(v=>opt(v.id,v.n,id)).join(''),'b.rune30=this.value;update()')
 if(o?.hint30){
  s+='<p data-native>'+esc(tx30(...o.hint30))+'</p>'
  if(id==='G194')s+='<p data-native>'+tx30('每次击杀预计恢复 ','Estimated HP per kill: ')+(80+Math.floor(r.hp*.07))+' HP</p>'
  if(id==='G196')s+='<p data-native>'+tx30('红瓶 +12 预计恢复 ','Crimson flask +12 estimate: ')+Math.floor(810*.85)+' HP</p>'
  if(['G194','G195','G196'].includes(id))s+='<small data-native>'+tx30('条件效果独立展示，不常驻叠加到攻击面板。','Conditional effects are shown separately from AR.')+'</small>'
 }
 return s
}
const classes30=Object.fromEntries("Axe|Backhand Blade|Ballista|Beast Claw|Bow|Claw|Colossal Sword|Colossal Weapon|Crossbow|Curved Greatsword|Curved Sword|Dagger|Fist|Flail|Glinstone Staff|Glintstone Staff|Great Hammer|Great Katana|Great Spear|Greataxe|Greatbow|Greatsword|Halberd|Hammer|Hand-to-Hand Art|Katana|Light Bow|Light Greatsword|Perfume Bottle|Reaper|Sacred Seal|Spear|Straight Sword|Throwing Blade|Thrusting Shield|Thrusting Sword|Torch|Twinblade|Whip".split('|').map((s,i)=>[s,"斧 反手剑 弩炮 兽爪 弓 爪 特大剑 特大武器 弩 大曲剑 曲剑 短剑 拳头 连枷 辉石杖 辉石杖 大槌 大刀 大矛 大斧 大弓 大剑 戟 槌 格斗术 刀 小弓 轻大剑 调香瓶 镰刀 圣印记 矛 直剑 投掷剑 突刺盾 刺剑 火把 双头剑 软鞭".split(" ")[i]]))
