from pathlib import Path
import json,re,hashlib,collections
base=Path('history/base35')
def read(f):return Path(f).read_text('utf-8-sig')
def put(f,s):Path(f).write_text(s,'utf-8-sig')
for f in ['app.py','make.py','使用说明.txt','setup.iss','site/index.html','site/link.js','elden_loot.py']:
 s=read(base/f).replace('3.2','3.3')
 if f=='elden_loot.py':s=read(base/f).replace("obj.get('schemaVersion')!=32","obj.get('schemaVersion') not in (32,33)")
 if f=='使用说明.txt':s+='\n3.3 按独立攻击段试算连击。第四档持续为零，不自动与低档相乘。屏障阶段和幽影树化身需要手动选择阶段。\n'
 put(f if f.startswith(('app','site','elden')) else '安装包工程/'+f,s)
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def splice(a,b,new):
 global s
 i=s.index(a);s=s[:i]+new+s[s.index(b,i):]
for f in ['site/data.json','site/battle.json']:
 d=json.loads(read(base/f));d['meta'].update(schemaVersion=33,appVersion='3.3.0',generated='2026-12-15')
 if 'enemies' in d:
  for e in d['enemies']:
   e['key35']=e['id']+'-'+hashlib.sha256(json.dumps([e.get(k)for k in ['chara','place','n']]).encode()).hexdigest()[:16]
   e['auto34']=e['auto34'] and e['mechanics33'][0]==.29
  assert len({e['key35'] for e in d['enemies']})==3222
  d['rules34']['bars']=[g for g in d['rules34']['bars']if g[0]not in (52300096,52300196,20300024)]
 Path(f).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
s=read(base/'site/battle.js')
sub('function saveFight(){try{','function saveFight(){try{F.targetKey35=targets[F.target].key35;')
sub("F=load('combat2',{target:2179","const initial35={target:2179")
sub("gap:1,stat:10})","gap:1,stat:10};F=load('combat2',initial35)")
sub(" for(const o of all){\n  const x=B.items[o.id]||{}", """ if(!resolve35(F)){
  try{localStorage.setItem('desk.invalid35',JSON.stringify(F))}catch{}
  F=initial35;toast(tx30('旧目标或战斗设置无效，已恢复默认','Invalid combat state. Defaults restored.'))
 }
 for(const o of all){
  const x=B.items[o.id]||{}""")
sub("return ids.length===1?B.costs[ids[0]]??null:null","const costs=new Set(ids.map(id=>B.costs[id]));return costs.size===1?[...costs][0]??null:null")
sub("if(!count)return first","if(!count)return first\n if(e.chara)return null\n count=Math.min(5,count)")
sub('let active=e,remaining=e.hp,points=0,peak=0,previousPhase=0','let active=e,remaining=e.hp,points=0,previousPhase=0,current=e;const until=[0,0,0]')
sub("const phase=phase32(active,missing?null:remaining)","const phase=current=phase32(active,missing?null:remaining)")
sub("return {active,remaining,rows","return {active:current,remaining,rows")
sub("function timeline32(arr,e,a){","function timeline32(arr,e,a){\n e=a.active")
sub('const part=remaining<=boundary?2:1','const part=+e.id===j||remaining<=boundary?2:1')
sub('return {...e,part32:part,poise:t.poise','return {...e,part32:part,record35:t.id,chara:t.chara,poise:t.poise')
sub('if(!i){rest=Math.min(state.hp,boundary34','if(!i){rest=+e.id===group[1]?state.hp:Math.min(state.hp,boundary34')
sub("if(!group)return ''","if(!group)return ''")
sub("const rows=group.map((id,i)=>{","const rows=group.map((id,i)=>{")
sub("  return [i+1,hp,damage,hp===0?", "  if(!shared&&i<group.indexOf(+e.id))hp=0\n  return [i+1,hp,damage,hp===0?")
sub("const autoTier=prev==null?(b.stack||0):Math.max(stackTier34(drain34(points,elapsed-prev)),elapsed-prev<1.5?peak:0)", """const before=prev==null?0:drain34(points,elapsed-prev)
   const autoTier=prev==null?(b.stack||0):until.reduce((level,end,j)=>elapsed<end?j+1:level,0)""")
sub("const award=Math.max(0,...m.at(-2).filter(Number.isFinite))","const award=points35(m)")
sub("points=Math.min(60,drain34(points,prev==null?0:elapsed-prev)+award);peak=stackTier34(points);prev=elapsed","""points=Math.min(60,before+award);prev=elapsed
     const touched=track35(until,before,points,elapsed)
     if(touched)notes.push(t('第四档瞬时事件 · 未另加伤害','Tier 4 instant event · no extra damage assumed'))""")
sub("if(!limit)break","if(!limit){if(u.n)notes.push(t('后续抗性待核','Further thresholds unknown'));break}")
sub("普通近战每动作取一次最高点，点数衰减与 1.5 秒持续时间按参数估算。","不同攻击段按全中累计，重复判定去重。前三档独立计时 1.5 秒，取最高生效档。第四档 0 秒，仅标触发，额外叠乘未证实。")
sub("One peak point award per melee action. Point loss and 1.5 s duration are estimates.","Distinct melee segments add points. Tiers 1–3 have separate 1.5 s timers. Highest active bonus only. Tier 4 lasts 0 s, with no assumed extra multiplier.")
sub("多行为精力、未知分支显示","同耗精力计一次，异耗或未知分支显示")
sub("Multiple behaviors or unknown costs","Conflicting or unknown costs")
sub("首阈值用资料记录，后续试用首阈值加对应档加点","人物型只显示首阈值。普通实体后续按首值加对应档加点试算，超出五档暂沿用末档")
sub("Later thresholds use the recorded first threshold plus the corresponding flat adjustment.","Humanoid records stop after one threshold. Others use flat additions capped at tier five as an estimate.")
sub('Single record · no inferred transitions','No transition rule mapped')
sub('单一实体 · 不推断额外阶段','未映射自动转阶段规则')
sub("if(e.boundary34)msg+=", """if(+e.id===20300024)msg=t('屏障减伤 100%，请手动选择无屏障形态','100% barrier negation. Select the unshielded record manually.')
 if(/^52300[0-5]96$/.test(e.id))msg=t('幽影树化身 · 手动切换。仅处决条件满足时选择下一阶段 70% 试算','Avatar · manual phases. Use 70% next HP only when the critical condition applies.')
 if(+e.id===47100038)msg+=t(' · 事件 16002811 检查剩余 1%',' · Event 16002811 checks 1% remaining')
 if(+e.id===47200070)msg+=t(' · 事件 11052811 检查一阶段剩余 1 HP',' · Event 11052811 checks 1 HP on the first entity')
 if(e.chara)msg+=t(' · 人物型仅首阈值',' · Humanoid first threshold only')
 if(e.boundary34)msg+=""")
sub("13 点/秒来自外部资料，仅在延迟与常驻倍率检查通过后试算。","13 点/秒为外部估算，仅对 saRecoveryRate 为 0.29 且延迟与常驻倍率检查通过者启用。")
sub("for matching delays without special recovery multipliers","for matching delays with saRecoveryRate 0.29 and no special recovery multiplier")
sub("const data={weapon,up,aff", "const data={weapon,up,aff")
s+="""
function resolve35(f){
 if(!f||typeof f!=='object'||!Number.isInteger(f.cycle)||f.cycle<1||f.cycle>8||!book[f.spell]?.spell||!book[f.cast]?.w||!Number.isInteger(f.count)||f.count<1||f.count>99||!['weapon','spell','skill','events'].includes(f.mode))return false
 if(f.targetKey35!=null)f.target=targets.findIndex(t=>t.key35===f.targetKey35)
 if(!Number.isInteger(f.target)||!targets[f.target])return false
 f.targetKey35=targets[f.target].key35
 return true
}
function points35(m){
 const grouped=new Map()
 m[6][1].forEach((z,i)=>{
  const key=[z[0],z[5],z[6]].join('/')
  grouped.set(key,Math.max(grouped.get(key)||0,m.at(-2)[i]||0))
 })
 return [...grouped.values()].reduce((a,v)=>a+v,0)
}
function track35(until,prior,value,time){
 const thresholds=[17,30,45]
 thresholds.forEach((v,i)=>{
  if(value>=v&&(prior<v||value<(thresholds[i+1]??60)))until[i]=round(time+1.5)
 })
 return value===60&&prior<60
}
"""
put('site/battle.js',s)
s=read(base/'site/ui.js').replace("+' 3.2'","+' 3.3'")
sub("doc?.schemaVersion!==32||!['3.0.0','3.1.0','3.2.0'].includes(doc.appVersion)","!((doc?.schemaVersion===32&&['3.0.0','3.1.0','3.2.0'].includes(doc.appVersion))||(doc?.schemaVersion===33&&doc.appVersion==='3.3.0'))")
sub("if(f&&(!targets[f.target]", "if(f&&!resolve35(f))fail()\n if(f)doc.state['desk.combat2']=JSON.stringify(f)\n if(f&&(!targets[f.target]")
sub("Poise-3.0.csv","Poise-3.3.csv")
sub("String(v).replaceAll(","csv35(v).replaceAll(")
s+="""
function csv35(v){const x=String(v);return /^\\s*[=+@-]/.test(x)?"'"+x:x}
"""
put('site/ui.js',s)

