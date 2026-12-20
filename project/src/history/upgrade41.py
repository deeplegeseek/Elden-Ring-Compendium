from pathlib import Path
base=Path('history/base41')
def read(f):return (base/f).read_text('utf-8-sig')
def save(f,s):Path(f).write_text(s,encoding='utf8')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','BUILD.md']:
 s=read(f).replace('3.8','3.9').replace('release38','release39')
 if f=='site/ui.js':
  s=s.replace("'3.7.0','3.9.0'","'3.7.0','3.8.0','3.9.0'").replace("s.move?.includes('L1')&&(!s.left39||!motion33(s)?.hands39)","!s.ammo&&!motion33(s)").replace("   stepTitle31(s);","   if(s.buff41&&(s.kind!=='skill'||!B.buffs41[s.art33]||art41(s)!==s.art33||s.low33))fail()\n   stepTitle31(s);")
 save(f,s)
f='site/logic.js'
s=read(f).replace('const c=coatValues','const c=b.over41?null:coatValues').replace('  if(!Object.keys(e).length)','  if(b.segment41&&B.fx41[id])continue\n  if(!Object.keys(e).length)').replace('if([3,4].includes(b.action)','if(!b.segment41&&[3,4].includes(b.action)').replace('const dmg=result.data','if(b.buffData41)result.data=apply41(result.data,b.buffData41,mul)\n const dmg=result.data').replace('b.crit&&b.time<20','(b.mercy41||b.crit&&b.time<20)').replace("id==='A8230'||id==='P680000'","id==='A8230'&&!b.mercy41||id==='P680000'")
s=s.replace('return {...result,atk,extra','return {...result,coating41:b.buffData41,atk,extra').replace("if(b.rune30==='G191')","if(b.oath41)stats=stats.map(v=>v+b.oath41)\n if(b.rune30==='G191')").replace('if(b.buffData41)result.data=',"if(b.holy41)result.data[4]+=b.holy41\n if(b.buffData41)result.data=")
save(f,s)
f='site/battle.js';s=read(f)
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def cut(a,b,v):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+v+s[j:]
rep('*(1-e.cut[k]/100)','*(1-e.cut[k]/100)*(e.factor41||1)')
rep('function friendly(n){',"function friendly(n){if(/Left|Right|Crouch|Mounted|Shieldpoke|Riposte|Backstab|Feint/.test(n))return label41(n);")
rep('...pairMoves39(c)]','...pairMoves39(c),...extras41(c)]')
cut(' const a=actionIndex(move[0]),r=compute',' const st=segments?',""" if(move.left41)c=leftBuild39(c)
 if(move.special41)c={...c,two:move.two41}
 const r=compute({...c,action:actionIndex(move[0]),segment41:true})
 if(move.parry41)return {hits:[[0,0,0,0,0]],st:0,r,parry41:true}
 const segments=move[6]?.[1]
 const hits=move[1].map((_,j)=>strike41(c,e,move,r,j,move.ammo))
""")
rep("const e=target(),magic=F.mode","const e=target41(target(),F),magic=F.mode")
rep("if(skills){details=skillView(e)}", """if(skills){
  input=fightHands39()+sel(tx30('出手战技','Skill hand'),skillOptions41().replace('value="@'+(leftSkill41()?1:0)+'"','selected value="@'+(leftSkill41()?1:0)+'"'),'pick41(this.value)')
  details=withSkill41(()=>skillView(e))
  input+=ashUI41()+withSkill41(buffUI41)
 }""")
rep("list.map(m=>opt(m[0],friendly(m[0]),F.move)).join(''),'F.move=this.value;fight()'","skillOptions41()+list.map(m=>opt(m[0],friendly(m[0]),F.move)).join(''),'F.move=this.value;pick41(this.value)'")
rep('if(move.hands39)details','if(move.parry41)details=""\n   else if(move.hands39)details')
rep("  }else details='<p>当前装备","   details+=info41(move,e)\n  }else details='<p>当前装备")
rep('+input+setup31(calc)','+input+stateUI41()+withSkill41(()=>setup31(calc))')
rep("(skills?'':'<h3>","(skills||calc?.parry41||F.move?.startsWith('Left')?'':'<h3>")
rep('calc?.hits?.length?hitReport','!calc?.parry41&&calc?.hits?.length?hitReport')
rep("F.mode=this.value;fight()","F.mode=this.value;F.buff41=false;fight()")
rep("if(s.kind==='weapon'&&s.move.includes('L1'))","if(s.kind==='weapon'&&motion33(s)?.hands39)")
rep("return hand+' · '+(s.ammo","return (/Left|Right|Riposte|Backstab|Mounted/.test(s.move)?'':hand+' · ')+(s.ammo")
rep("return (EN30?(Object.keys(DB.dict30)","return (s.side41==='L'?tr31('左手 · ','Left · '):'')+(s.buff41?tr31('附魔 · ','Coat · '):'')+(EN30?(Object.keys(DB.dict30)")
rep('const data={weapon,up,aff,two,ash,coat,correction,left39:',"const data={side41:leftSkill41()?'L':'R',state41:F.state41||'normal',factor41:target41({},F).factor41,weapon,up,aff,two,ash,coat,correction,left39:")
rep(' const ready=!!draft31',""" if(F.mode==='skill'&&F.buff41&&B.buffs41[art41(b)]&&!skill31?.low){
  draft31??={...data,parts:[],art33:art41(b),title:B.skills[art41(b)][0]}
  draft31.buff41=true
 }
 const ready=!!draft31""")
rep(' const c={...b,left39:s.left39',""" e=target41(e,s)
 const c={...b,...s.effects41,left39:s.left39""")
rep("if(s.kind==='weapon')return 0","if(s.kind==='weapon'){const id=motion33(s)?.parry41;return id?(id===305?0:B.skills[id][1][0]):0}")
cut(" if(s.move.includes('L1'))return pairMoves39","}\nfunction sp33"," return available(s).find(m=>m[0]===s.move)\n")
rep("if(m?.hands39)return true","if(m?.hands39||m?.special41)return true")
rep("let elapsed=0,hp=0","const coats41={},groups41={};let mercyEnd41=-1\n let elapsed=0,hp=0")
rep("start=elapsed,m=motion33(s),","start=elapsed,raw41=motion33(s),m=raw41?.parry41?null:raw41,")
rep("   const v=roll31({...s,factors36,", """   const side=s.side41==='L'?'L':'R'
   function active41(h,g){
    const rec=coats41[h]
    if(!rec)return {}
    if(!g||rec.key!==[g.weapon,g.aff,g.ash,g.up].join('/')){delete coats41[h];return {}}
    const u=B.buffs41[rec.id],live=elapsed<rec.end
    if(live)notes.push(h+' '+artName41(g)+' '+round(rec.end-elapsed)+'s')
    else if(!rec.reported){notes.push(h+t(' 附魔到期',' coating expired'));rec.reported=true}
    return {over41:true,buffData41:live&&(!u.once||m)?u:null}
   }
   const effects41={...active41(side,s),other41:active41(side==='R'?'L':'R',s.left39),mercy41:elapsed<mercyEnd41}
   for(const [key,rec]of Object.entries(groups41)){
    if(rec.end<=elapsed){delete groups41[key];continue}
    const u=B.buffs41[rec.id]
    if(key==='oath')effects41.oath41=u.stats
    else{effects41.aura='';effects41.holy41=u.holy}
    notes.push(B.skills[rec.id][0]+' '+round(rec.end-elapsed)+'s')
   }
   const v=roll31({...s,effects41,factors36,""")
rep("   if(v?.[0]==null)", """   if(s.buff41&&s.kind==='skill'&&art41(s)===s.art33&&B.buffs41[s.art33]&&!s.low33){
    const u=B.buffs41[s.art33]
    if(u.group)groups41[u.group]={id:s.art33,end:elapsed+u.duration}
    else coats41[side]={id:s.art33,key:[s.weapon,s.aff,s.ash,s.up].join('/'),end:elapsed+u.duration}
    notes.push(side+t(' 附魔生效 ',' coated ')+u.duration+'s')
   }
   if(m)for(const h of m.hands39?['L','R']:[m.left41?'L':'R']){
    const rec=coats41[h]
    if(rec&&elapsed<rec.end&&B.buffs41[rec.id].once){rec.end=elapsed;rec.reported=true;notes.push(h+t(' 下一击强化已消耗',' next-hit buff consumed'))}
   }
   if(m?.crit41&&b.tal.includes('A8230')){mercyEnd41=elapsed+20;notes.push(t('介错刀 20 秒','Blade of Mercy 20s'))}
   if(s.state41==='stagger'&&!m?.crit41)notes.push(t('硬直假设 ×','Stagger assumption ×')+target41({},s).factor41)
   if(raw41?.parry41)notes.push(t('弹反成功条件待核','Parry eligibility unknown'))
   if(v?.[0]==null)""")
rep('if(v[1]>0){',"if(v[1]>0&&s.state41!=='stagger'){")
rep('return {...c,...l,two:false,spares}','return {...c,...l,over41:false,buffData41:null,...c.other41,two:false,spares}')
rep('for(const raw of B.moves[B.items[c.weapon].mv].paired)',"for(const raw of [...B.moves[B.items[c.weapon].mv].paired,['Crouching L1']])")
rep("const action=actionIndex(m[0]),r=compute({...c,action}),l=compute({...leftBuild39(c),action})","const action=actionIndex(m[0]),r=compute({...c,action,segment41:true}),l=compute({...leftBuild39(c),action,segment41:true})")
cut("  const bonus=m[0].startsWith('Running')"," })\n const st=round(m[6]",'  return strike41(c,e,m,a,j)\n')
rep(' const vec=mv.map((m,i)=>',' if(!B.tags41[aid]?.includes(112))boost=1\n const vec=mv.map((m,i)=>')
rep(' const c={...b,...s.effects41',""" e.auraPost41=s.effects41?.auraPost41||1;e.factor41*=e.auraPost41
 const c={...b,...s.effects41""")
rep("effects41.aura='';","effects41.aura='';effects41.auraPost41=u.post;")
rep("selectScenario([F.mode,b.weapon","selectScenario([F.mode,F.leftSkill41,b.weapon")
rep(" if(p.atk!==1||p.cut!==1)html"," if(!B.buffs41[id]&&(p.atk!==1||p.cut!==1))html")
rep(" if(s.kind==='weapon'){const id=motion33", " if(s.buff41&&s.art33===214&&s.branch33==null)return null\n if(s.kind==='weapon'){const id=motion33")
rep(" if(F.mode==='skill'&&F.buff41", """ if(F.mode==='skill'&&!draft31&&[302,303,306,307,800,801,802,701].includes(art41(b)))draft31={...data,parts:[],art33:art41(b),title:B.skills[art41(b)][0]}
 if(F.mode==='skill'&&F.buff41""")
rep(" const ready=!!draft31"," if(draft31?.buff41&&!draft31.parts.length)draft31.coatOnly41=true\n const ready=!!draft31")
rep('[50,51,53].includes','[50,51,53,89].includes')
rep('const filter=([h])=>[0,v,Math.floor(v/100)*100].includes(Math.floor(h/1000)%10000)',"""const filter=([h])=>id===305?h===2140||h===2141:weapon.typ===89?Math.floor(h/1000)%10000===v:[0,v,Math.floor(v/100)*100].includes(Math.floor(h/1000)%10000)""")
rep(' if(!raw&&B.profiles[id])',""" if(!raw&&B.arrows41[id])return html+profileUI(id,e,true)
 if(!raw&&id===1182)return html+'<p data-native>'+tx30('仅模拟目标魔力、圣属性承伤增加，需确认命中。自身减防未计。','Assumes target hit. Magic and holy vulnerability only. Self vulnerability excluded.')+'</p>'
 if(!raw&&B.profiles[id])""")
rep(" const p=B.profiles[id]\n let html=", """ const p=B.profiles[id]||{kind:'弹药射击',ref:'BehaviorParam_PC',frames:[],desc:'按对应箭种筛选攻击段。',atk:1,cut:1,ammo:B.arrows41[id]}
 let html=""")
rep("const ids=Object.keys(p.ammo)","const ids=Object.keys(p.ammo).filter(k=>!active||B.ammo29[k]?.[0]===B.items[b.weapon].ammo29);if(!ids.length)return html")
rep("[886,895,505,885,901]", "[886,895,505,885,901,875,825,815,816,835,845,855,856]")
rep("if(key==='oath')effects41.oath41=u.stats","if(key==='debuff')effects41.magic41=u.magic\n    else if(key==='oath')effects41.oath41=u.stats")
rep('e.auraPost41=s.effects41','e.magic41=s.effects41?.magic41;e.auraPost41=s.effects41')
rep('*(e.factor41||1)','*(e.factor41||1)*([1,4].includes(i)?e.magic41||1:1)')
rep("input+=ashUI41()+withSkill41(buffUI41)", """input+=ashUI41()+withSkill41(buffUI41)+btn(tx30('返回武器动作','Weapon moves'),"F.mode='weapon';F.buff41=false;fight()")""")
rep("if(s.buff41&&s.art33===214&&s.branch33==null)return null","if(s.buff41&&s.art33===214&&s.branch33!==2)return null")
rep("const k=c.filter(x=>x>=0).length===1?", "const k=s.buff41&&s.art33===214?2:c.filter(x=>x>=0).length===1?")
rep("else{effects41.aura='';effects41.auraPost41=u.post;effects41.holy41=u.holy}", """else{
     if(key==='shield'&&((rec.side===side?s.weapon:s.left39?.weapon)!==rec.weapon||s.two||m?.two41)){delete groups41[key];continue}
     effects41.auraPost41=(effects41.auraPost41||1)*u.post
     if(key==='aura'){effects41.aura='';effects41.holy41=u.holy}
    }""")
rep('groups41[u.group]={id:', 'groups41[u.group]={weapon:s.weapon,side,id:')
rep('stat.forEach(u=>{u.n=0;', 'delete groups41.mist;delete groups41.debuff;stat.forEach(u=>{u.n=0;')
rep("if(F.mode==='skill'&&!draft31&&[302,303,306,307,800,801,802,701].includes(art41(b)))draft31=", "if(F.mode==='skill'&&!draft31&&[301,302,303,306,307,309,602,700,701,702,800,801,802,850,1010,5460].includes(art41(b)))draft31=")
rep(' const ready=!!draft31',""" if(draft31?.parts&&!draft31.parts.length&&!draft31.buff41)draft31.utility41=true
 const ready=!!draft31""")
rep("if(raw41?.parry41)notes.push","if(s.utility41)notes.push(t('仅记录动作与消耗，防御和位移效果未计','Action and cost only. Defense and movement excluded'))\n   if(raw41?.parry41)notes.push")
rep("if(s.state41==='stagger'&&!m?.crit41)","if(m?.fallback41)notes.push(t('蹲击按翻滚攻击试算','Crouch proxy'))\n   if(s.state41==='stagger'&&!m?.crit41)")
rep("esc(item31(s.kind==='spell'?s.cast:s.weapon))+' +'+(s.kind==='spell'?s.level:s.up)", "esc(item31(s.kind==='spell'?s.cast:s.move?.startsWith('Left')?s.left39.weapon:s.weapon))+' +'+(s.kind==='spell'?s.level:s.move?.startsWith('Left')?s.left39.up:s.up)")
rep("const r=compute({...c,action:actionIndex(move[0]),","const r=compute({...c,action:actionIndex(move[0].replace('Left 2H · ','')),")
rep("selectScenario([F.mode,F.leftSkill41","selectScenario([F.mode,!!F.leftSkill41")
save(f,s+Path('history/combat41.js').read_text('utf8'))

p=Path('tests/run.py');save(p,p.read_text('utf8').replace(' assert not errors,errors',Path('history/check41.txt').read_text('utf8')+'\n assert not errors,errors'))
