from pathlib import Path
f=Path('site/battle.js');snap=Path('history/ui23.js')
if not snap.exists():snap.write_bytes(f.read_bytes())
s=snap.read_text('utf-8-sig')
s=s.replace(" if(raw&&B.eventNames", """ if(!raw)html+=btn('查看 35 项战技机制','profileBook('+(B.profiles[id]?id:301)+')')
 if(['W32050000','W32090000','W32170000','W32290000','W32300000'].includes(b.weapon))html+='<p>8600 强化表的独立攻击倍率异常，当前已核对的大盾战技无适用独立段，普通面板另算。</p>'
 if(raw&&/^a913_04008[0-8]$/.test(F.anim)&&B.dlcEvents[F.anim].every(z=>z[1]===304))return html+'<p>王朝镰技的位移事件引用通用翻滚判定 304，不计作镰刀命中。</p>'
 if(!raw&&B.profiles[id])return html+profileUI(id,e,true)
 if(raw&&B.eventNames""")
s=s.replace("const stage=DB.reg.reinforceTypes[w.reinforceTypeId][lv],rate0=", "const fixed=aid===300000682||aid===300000683\n const stage=DB.reg.reinforceTypes[w.reinforceTypeId][lv],rate0=fixed?1:").replace('if(!direct||!n)return 0','if(!direct||!n)return 0\n  if(fixed)return n\n  if(override===1005)return n*rate0')
s=s.replace("const note=!direct?", "const note=B.specialNotes[aid]||(!direct?").replace("?'本机强化曲线异常':''","?'本机强化曲线异常':'')")
s=s.replace('hit:valid?', 'hit:!mv.some(Boolean)&&!base.some(Boolean)?0:valid?')
s=s.replace("+' · 补正 '+correction", "+(fixedLabel24(aid,correction))")
s=s.replace('.affs.includes(w.affinityId)', '.affs.includes(w.affinityId===-1&&[50,51,53].includes(B.items[o.id].typ)?0:w.affinityId)')
f.write_text(s+"\nfunction fixedLabel24(a,c){return a===300000682||a===300000683?' · 固定值':' · 补正 '+c}\n"+Path('profile24.js').read_text('utf-8-sig'),'utf8')
p=Path('app.py');p.write_text(p.read_text('utf-8-sig').replace('图鉴与配装 · 2.3','图鉴与配装 · 2.4'),'utf8')
p=Path('../../work/verify23.py')
s=p.read_text('utf-8-sig').replace('2.3 PASS','2.4 PASS').replace(' return {named,raw',""" let combos=0
 for(const id in B.profiles){
  if(!profileUI(id,null,false).includes(B.skills[id][0]))throw Error(id)
  if(!B.profiles[id].ammo)continue
  b=init();b.stats=Array(8).fill(50);b.weapon=({1169:'W42000000',4210:'W42000000',5340:'W43500000',5360:'W41510000',5600:'W40500000'})[id]
  b.aff=variants(book[b.weapon])[0].affinityId
  for(const key in B.profiles[id].ammo){
   F.ammo=key;profileUI(id,target(),true);scenario[0]=1
   let html=profileUI(id,target(),true)
   if(/NaN|undefined|Infinity/.test(html)||!html.includes('选中段直伤'))throw Error(html)
   combos++
  }
 }
 if(combos!==105)throw Error(combos)
 for(const [id,w,idx,expected] of [[305,'W32050000',1,270],[1001,'W32150000',2,385]]){
  b=init();b.weapon=w;b.stats=Array(8).fill(50);b.aff=variants(book[w])[0].affinityId
  for(const up of [0,2,10]){
   b.up=up;const a=skillAttack(b,compute(b),B.skills[id][2][0],target())
   if(a.power[idx]!==expected*(id===1001?a.rate0:1)||!a.hit)throw Error(JSON.stringify(a))
  }
 }
 b=previous;fight()
 return {combos,named,raw""")
p.with_name('verify24.py').write_text(s,'utf8')

