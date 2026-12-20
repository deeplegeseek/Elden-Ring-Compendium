from pathlib import Path
base=Path('history/base33')
def read(f):return Path(f).read_text('utf-8-sig')
def put(f,s):Path(f).write_text(s,'utf-8-sig')
for f in ['app.py','make.py','使用说明.txt','setup.iss','site/index.html','site/link.js']:
 s=read(base/f).replace('3.0','3.1')
 if f=='使用说明.txt':s+='\n3.1 战斗模拟 → 动作组合 → 试算条件。派生分步输入，连击和衰减假设默认关闭。未实机测量。\n3.1 Combat → Sequence → Optional assumptions. Enter follow-ups separately. No playtesting.\n'
 put(f if f.startswith(('app','site')) else '安装包工程/'+f,s)
s=read(base/'site/ui.js').replace("+' 3.0'","+' 3.1'").replace("doc.appVersion!=='3.0.0'","!['3.0.0','3.1.0'].includes(doc.appVersion)").replace("h+=early32(o)","if(EN30&&o.fallback33)h+='<small data-native>English summary only. Full English description unavailable.</small>';h+=early32(o)")
put('site/ui.js',s)
s=read(base/'site/battle.js')
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
s=s[:s.index('function calculate31(')]+s[s.index('function keep31('):]
s=s[:s.index('function timeline32(')]+s[s.index('function phase32('):]
sub("skill31={title,rows}","skill31={title,rows,id,low:!!lowRows&&F.lack25===id}")
sub("skill31={title:B.skills","skill31={id,title:B.skills")
sub("parts,title:skill31.title","parts,art33:skill31.id,low33:skill31.low,title:skill31.title")
sub("ready?gap32()","ready?choose33(draft31)+gap32()")
sub("return {...e,...(e.phase29?stage29", "const scaled={...e,...(e.phase29?stage29")
sub("B.bless[F.bless]:1}","B.bless[F.bless]:1};return phase32(scaled,scaled.hp)")
sub("const baseEnemy=target(),e=phase32(baseEnemy,baseEnemy.hp)","const e=target()")
sub("if(audit)details+='<p>'+esc(audit)+'</p>'","if(audit)details+=EN30?'<details data-native><summary>Move discrepancy · '+(/待核/.test(audit)?'pending':'see comparison')+'</summary>'+esc(audit)+'</details>':'<p>'+esc(audit)+'</p>'")
sub("return (e.stageHtml||'')+[e.hp29", """if(EN30)return (e.stageHtml||'')+[e.hp29,e.def29,e.ng29,e.sa29].map((v,i)=>v?'<details data-native><summary>'+['HP recalculated from Vigor curve 100 and active rates','Defense comparison','NG scaling','Stance comparison'][i]+(v.includes('待核')?' · pending':'')+' · original</summary>'+esc(v)+'</details>':'').join('')
 return (e.stageHtml||'')+[e.hp29""")
sub("return {hp,maximum,stageHtml:", """if(EN30)return {hp,maximum,stageHtml:'<section data-native><b>'+(shared?'Shared HP · automatic defense switch':flower?'Independent bars · manual phase':'Manual phase estimate')+'</b><p>Entity HP '+record+' · Max '+maximum+' · '+percent+'%</p>'+control.replace('本次模拟生命占比','Remaining HP')+'<details><summary>Original evidence</summary>'+esc(reason)+'</details></section>'}
 return {hp,maximum,stageHtml:""")
sub("不自动触发异常、连击层数、换装耗时、架势恢复或资源耗尽","不计异常伤害、换装耗时或资源耗尽")
sub("No automatic status procs, stack changes, swaps, stance recovery or resource limits.","No proc damage, swaps or resource limits.")
sub("if(!e.phase29?.[0].includes('共享')||remaining==null)return e","if(!e.phase29?.[0].includes('共享')||remaining==null)return e")
sub("return {...e,part32:part,cut:t.cut", "return {...e,part32:part,res:t.res,mechanics33:t.mechanics33,cut:t.cut")
sub("return '<details data-native><summary>'+t('一周目实体生命", """return '<details data-native><summary>'+t('异常抗性与架势参数','Resistance and stance parameters')+'</summary><p>saRecoveryRate '+e.mechanics33[0]+' · '+t('单位待核','units pending')+'</p>'+table([t('状态','Status'),t('一周目首阈值','NG first'), 'ID','addPoint 1–5','addRate 1–5'],e.mechanics33[1].map((id,i)=>[t(elements[i+5],names33[i]),esc(e.res[i]||'—'),id,...[0,5].map(j=>B.res33[id]?.slice(j,j+5).map(round).join(' / ')||'—')]))+'</details><details data-native><summary>'+t('一周目实体生命""")
put('site/battle.js',s+'\n'+read('mechanics33.js'))
put('../../work/test_full31.py',read('../../work/test_full30.py').replace('3.0.0','3.1.0').replace("includes('3.0')","includes('3.1')"))

