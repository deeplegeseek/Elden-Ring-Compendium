from pathlib import Path
import json
def read(f):return (Path('history/base36')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
for f in ['site/data.json','site/battle.json']:
 d=json.loads(read(f));d['meta']['appVersion']='3.4.0'
 if 'enemies' in d:
  d['point36']=json.load(open('history/point36.json'))
  d['rules34']['bars']=[g for g in d['rules34']['bars'] if g[0] not in [20300124,21900078]]
  for j,e in enumerate(d['enemies']):e['key36']='er:'+str(e['id'])+':'+str(j)
 Path(f).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
for f in ['app.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/setup.iss','tests/installed.py','site/index.html','site/ui.js','site/link.js']:
 s=read(Path(f).name if f.startswith('安装') else f)
 if f.endswith('.js'):
  s=s.replace("+' 3.3'","+' 3.4'").replace('Poise-3.3','Poise-3.4').replace("doc.appVersion==='3.3.0'","['3.3.0','3.4.0'].includes(doc.appVersion)")
 else:s=s.replace('3.3','3.4')
 if f.endswith('.txt'):s=s.replace('第四档持续为零，不自动与低档相乘。','默认取最高档，可能低估。可选近战多档叠乘试算，第四档只作用于达到或维持 60 点的得分段。')+'\n蕾娜菈、拉达冈到艾尔登之兽均手动切换。Rennala and Radagon to Elden Beast require manual selection. Optional melee tier stacking is hypothetical.\n'
 write(f,s)
f='site/logic.js';s=read(f);a=s.index('{A2080:[3');series=s[a:s.index('}[id]',a)+1];write(f,'const series36='+series+'\n'+s.replace(series,'series36'))
f='site/battle.js';s=read(f)
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
rep('F.targetKey35=','F.targetKey36=targets[F.target].key36;F.targetKey35=')
rep(' if(f.targetKey35!=null)',' if(f.targetKey36!=null)f.target=targets.findIndex(t=>t.key36===f.targetKey36)\n else if(f.targetKey35!=null)')
rep(' f.targetKey35=targets',' f.targetKey36=targets[f.target].key36;f.targetKey35=targets')
rep("shared=label.includes('共享'),flower=label.includes('独立')","shared=!!shared32(e.id),flower=[52300096,52300196,52300296,52300396,52300496,52300596].includes(+e.id)")
rep("!e.phase29?.[0].includes('共享')","!shared32(e.id)")
a=s.index(' return {...e,part32:');s=s[:a]+""" const scale2=F.cycle>1&&t.ng?t.ng[0]*B.ng[F.cycle-2][0]:1
 return {...t,...stage29(t,scale2),hp:remaining,bless:e.bless,part32:part,record35:t.id,d:t.d.map(v=>Math.round(v*def))}"""+s[s.index('\n',a):]
rep('active:current,remaining','active:missing?current:{...current,hp:remaining},remaining')
rep("if(!move.ammo)details+=poise31","if(!move.ammo)details+='<small data-native>'+rates36(move)+'</small>'+poise31")
rep('const c={...b,stack:s.stack32','const c={...b,factors36:s.factors36,stack:s.stack32')
rep('*guard*bonus)','*guard*bonus*(c.factors36?.[j]??1))')
a=s.index('    const award=points35(m)');s=s[:a]+s[s.index('    const rates=m.at',a):]
rep('   const v=roll31({...s,stack32:tier}',"""   const compare=!!(m&&autoChain&&F.multi36&&!(s.stack32>=0))
   let factors36
   if(m&&autoChain){
    const time=(+b.time||0)+elapsed
    const result=segments36(m,before,until,elapsed,time,compare,prev==null?b.stack:0)
    if(result.award){
     points=result.points;prev=elapsed
     notes.push(t('连击点 ','Chain ')+points+' (+'+result.award+')')
     if(result.count)notes.push(t('第四档触发 ','Tier 4 events ')+result.count)
    }else notes.push(t('未匹配连击点','No point event'))
    if(compare){
     factors36=result.factors
     notes.push(t('分段试算（按动作列表顺序）','By listed segment')+' ×'+factors36.map(x=>+x.toFixed(5)).join(' / ×'))
    }
    if(m[6][1].some(z=>B.point36[z[0]]!==100))notes.push(rates36(m))
   }else if(m)prev=elapsed
   const v=roll31({...s,factors36,stack32:compare?0:tier}""")
s=s[:s.index('function points35(m)')]+"""function rates36(m){
 return tx30('异常补正 常规 / byPoint（仅计常规，另一列用途待核）','Buildup normal / byPoint (normal only, second field unverified)')+' '+m[6][1].map((z,j)=>z[0]+' '+m.at(-1)[j]+'% / '+(B.point36[z[0]]??'—')+'%').join(' · ')
}
function gains36(m){
 const grouped=new Map()
 m[6][1].forEach((z,i)=>{
  const key=[z[0],z[5],z[6]].join('/')
  const v=grouped.get(key)
  grouped.set(key,{i:v?.i??i,start:z[5],gain:Math.max(v?.gain||0,m.at(-2)[i]||0)})
 })
 return [...grouped.values()].sort((a,b)=>a.start-b.start)
}
function points35(m){return gains36(m).reduce((a,v)=>a+v.gain,0)}
function track35(until,prior,value,time){
 if(value===60)return true
 const tier=stackTier34(value)
 if(tier)until[tier-1]=round(time+1.5)
 return false
}
function segments36(m,points,until,elapsed,time,compare,initial){
 const factors=m[6][1].map(()=>1)
 let count=0,award=0
 for(const {i,gain} of gains36(m)){
  const tiers=until.map((end,j)=>elapsed<end?j+1:0).filter(Boolean)
  if(initial&&!tiers.length)tiers.push(initial)
  if(gain){
   const prior=points
   points=Math.min(60,points+gain);award+=gain
   if(track35(until,prior,points,elapsed)){count++;tiers.push(4)}
  }
  if(compare)for(const id of [...b.tal,...b.mix]){
   const row=series36[id]
   if(row&&(id!=='G11013'||time<180))for(const n of tiers)factors[i]*=1+row[Math.min(3,n)-1]/100
  }
 }
 return {points,count,award,factors}
}
function limits36(e){
 const t=tx30
 const reason=e.auto34?t('延迟后按 13 点/秒估算','Estimated 13/s after delay'):e.mechanics33[0]===0?t('速率字段为 0，自动恢复关闭','Rate 0, automatic recovery off'):e.mechanics33[0]===99?t('特殊值 99，自动恢复关闭','Special rate 99, automatic recovery off'):t('缺延迟或架势上限，自动恢复关闭','Missing delay or threshold, automatic recovery off')
 return '<p data-native>'+t('架势 · ','Stance · ')+reason+'<br>'+t('异常仅估算常规累积和匀速衰减，不含延迟、锁定、持续或触发伤害。','Normal buildup and uniform decay only. No delay, lockout, damage over time or proc damage.')+(e.chara?t('人物型只算首次阈值。',' Character model uses first threshold only.'):'')+'</p>'
}
"""

rep(" return '<details data-native '+(F.settings33?", """ const model=!(F.autoChain34??!F.hits33)?t('手动档位','Manual tiers'):F.multi36?t('近战叠乘试算，尚未实测。其他动作仍取最高档。','Experimental melee stacking. Other actions use highest tier.'):t('默认仅取最高档，不加第四档，可能低估。','Highest tier only, excludes tier 4 and may underestimate.')
 return limits36(e)+'<p class="gold" data-native>'+model+'</p><details data-native '+(F.settings33?""")
a=s.index(" '<small>'+t('连击门槛");s=s[:a]+""" choice('multi36','近战多档叠乘试算（需自动连击）','Experimental melee stacking (auto chains only)',false)+
 '<small>'+t('17 / 30 / 45 点各计时 1.5 秒，只刷新落入的档位。试算时已有档位相乘，达到或保持 60 点的得分段另乘第四档。各段按起始帧排序，同一动作共用时间。相同编号和帧窗只计一次，其他帧窗假定全中。手动档位优先。','17 / 30 / 45 points refresh only the reached tier for 1.5 s. Experiment multiplies active tiers and adds tier 4 on each scoring segment reaching or holding 60. Ordered by start frame at one action time. Identical ID and window counted once, all other windows assumed to hit. Manual tiers override.')+'</small>'+"""+s[s.index('\n',a):]
rep('异常自然恢复 · 5','异常自然恢复估算 · 5');rep('Status decay · 5','Estimated decay · 5')
rep("t('档位','Tier')","t('起手最高档','Starting tier')")
write(f,s)
f='tests/run.py';s=read(f)
rep("timers.join()==='1.5,1.5,1.9'","timers.join()==='0,1.5,1.9'")
rep("  check(points35", """  check(track35(timers,60,60,1)&&timers.join()==='0,1.5,1.9','retrigger')
  const skip=[0,0,0];track35(skip,10,30,.1);check(skip.join()==='0,1.6,0','skip')
  F.multi36=true
  const multi=calculate31([{...s,reps:6}],e)
  check(multi.log[4][8].includes('1.30862')&&multi.log[5][8].includes('1.30862')&&multi.hp>calculate31([{...s,reps:6,stack32:0}],e).hp,'stack '+multi.log[4][8])
  check(calculate31([{...s,reps:2},{...s,gap:1.5,reps:2}],e).log[3][3]===0,'expiry')
  F.multi36=false
  check(targets.filter(x=>x.auto34).length===2943&&Object.values(B.point36).filter(x=>x!==100).length===209,'coverage')
  check(!bars34(pick(20300124))&&!bars34(pick(21900078)),'manual bars')
  check(points35""")
rep('check(+r.active.record35===second','check(+r.active.id===second&&r.active.hp===r.remaining&&+r.active.record35===second')
rep('  return [a.log',"""  const legacy=structuredClone(backup),old={...F};delete old.targetKey35;delete old.targetKey36
  legacy.schemaVersion=32;legacy.appVersion='3.2.0';legacy.state['desk.combat2']=JSON.stringify(old);validate32(legacy)
  check(JSON.parse(legacy.state['desk.combat2']).targetKey36===targets[old.target].key36,'old index')
  return [a.log""")
rep(' assert not errors,errors',""" with p.expect_download(timeout=5000) as pending:ev('audit32();export32()')
 assert pending.value.suggested_filename=='Poise-3.4.csv' and pending.value.path().stat().st_size>100
 assert not errors,errors""")
write(f,s)

f='site/battle.js';s=Path(f).read_text('utf-8-sig')
rep(' if(+e.id===20300024)msg',""" if([20300124,20310024,21900078,22000078].includes(+e.id))msg=t('缺少事件触发阈值，请手动选择下一形态','No verified transition threshold. Select the next form manually.')
 if(+e.id===20300024)msg""")
rep(' return limits36(e)'," return limits36(e)")
rep('同耗精力计一次','战技精力仅 58/263 可估算，同耗按一次试算')
write(f,s)
f='tests/run.py';s=Path(f).read_text('utf-8-sig')
rep('  const backup=snapshot32()',"""  const row=targets[f.target],name=row.n;row.n='renamed';targets.reverse()
  try{check(resolve35(f)&&targets[f.target]===row,'stable key')}finally{targets.reverse();row.n=name}
  const backup=snapshot32()""")
write(f,s)
f='site/ui.js';s=Path(f).read_text('utf-8-sig')
rep(" for(const a of [...(data['desk.chains31']", " let steps36=0,reps36=0\n for(const a of [...(data['desk.chains31']")
rep('  for(const s of a.steps){',"""  if(!Array.isArray(a.steps)||(steps36+=a.steps.length)>10000)fail()
  for(const s of a.steps){
   if((reps36+=s.reps)>100000)fail()""")
write(f,s)
for f in ['安装包工程/make.py','安装包工程/windows.spec','安装包工程/setup.iss']:
 s=Path(f).read_text('utf-8-sig').replace('release26','release34')
 write(f,s)

