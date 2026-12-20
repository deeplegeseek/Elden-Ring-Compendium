from pathlib import Path
base=Path('history/base34')
def read(p):return Path(p).read_text('utf-8-sig')
def put(p,s):Path(p).write_text(s,'utf-8-sig')
for f in ['app.py','make.py','使用说明.txt','setup.iss','site/index.html','site/link.js']:
 s=__import__('re').sub(r'3[.]1(?![0-9])','3.2',read(base/f))
 if f=='使用说明.txt':
  s=s.split('3.2 战斗模拟')[0]+'\n3.2 动作组合中展开自动计算与手动调整。异常衰减、连击点数、架势恢复和部分阶段已接入，均为参数试算。\n3.2 Open Automatic rules and overrides in Combat. These are estimates.\n'
 put(f if f.startswith(('app','site')) else '安装包工程/'+f,s)
s=read(base/'site/ui.js').replace("+' 3.1'","+' 3.2'").replace("'3.1.0'].includes(doc","'3.1.0','3.2.0'].includes(doc")
put('site/ui.js',s)
s=read(base/'site/battle.js')
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def splice(a,b,new):
 global s
 i=s.index(a);s=s[:i]+new+s[s.index(b,i):]
splice('function shared32(id)','function source32','function shared32(id){return B.rules34.shared.find(g=>g.includes(+id))}\n')
sub('const boundary=e.maximum-Math.floor(first.hp*scale)+(i===47200070?1:0)','const boundary=boundary34(e,first,scale)')
sub('part32:part,res:t.res','part32:part,poise:t.poise,delay:t.delay,auto34:t.auto34,res:t.res')
sub('return source32(e)+','return badge34(e)+source32(e)+')
sub("if(!e.phase29||!['weapon','spell'].includes(F.mode))","if((!e.phase29&&!bars34(e))||!['weapon','spell'].includes(F.mode))")
splice(' const group=[[47600050',' if(!group)return',""" const group=shared32(e.id)||bars34(e)
""")
sub("const shared=e.phase29[0].includes('共享')","const shared=!!shared32(e.id)")
sub('const state=stage29(t,scale)','const state=t.phase29?stage29(t,scale):{hp:Math.floor(t.hp*scale)}')
sub('state.maximum-Math.floor(t.hp*scale)+(id===47200070?1:0)','boundary34({...e,maximum:state.maximum},t,scale)')
sub("tx30('随配装','Build')","tx30('自动 / 配装','Auto / build')")
splice('function trial33(e){','const names33=',"")
sub('trial33(e)','options34(e)')
sub('const stat=names33.map',"""let active=e,remaining=e.hp,points=0,peak=0,previousPhase=0
 const autoChain=F.autoChain34??!F.hits33
 const stat=names33.map""")
splice('   const notes=[],phase=','   const v=roll31',"""   const notes=[]
   if(!missing&&remaining<=0&&F.autoBars34!==false){
    const after=next34(active)
    if(after){
     active=after;remaining=after.hp;last=null;gauge=0
     stat.forEach(u=>{u.n=0;u.v=0;delete u.at})
     notes.push(t('新血条 ','New bar ')+(EN30?after.n:after.z)+' '+remaining)
    }
   }
   const phase=phase32(active,missing?null:remaining)
   if(phase.part32)notes.push(t('阶段 ','Phase ')+phase.part32)
   if(phase.part32!==previousPhase&&previousPhase){last=null;gauge=0}
   previousPhase=phase.part32||0
   if(prev!=null&&F.reset33>0&&elapsed-prev>=F.reset33)chain=0
   const autoTier=prev==null?(b.stack||0):Math.max(stackTier34(drain34(points,elapsed-prev)),elapsed-prev<1.5?peak:0)
   const tier=s.stack32>=0?s.stack32:autoChain?autoTier:F.hits33>=1?Math.min(3,Math.floor(chain/Math.floor(F.hits33))):b.stack||0
""")
sub('else hit+=v[0]','else {hit+=v[0];remaining=Math.max(0,remaining-v[0])}')
sub('e.delay>0&&elapsed-last>=e.delay','phase.delay>0&&elapsed-last>=phase.delay')
sub('if(F.regen33>0)gauge=Math.max(0,gauge-F.regen33*(elapsed-last-e.delay))',"""const speed=(F.autoStance34??!F.regen33)?(phase.auto34?13:0):(+F.regen33||0)
      if(speed>0){const old=gauge;gauge=Math.max(0,gauge-speed*(elapsed-last-phase.delay));notes.push(t('架势恢复 ','Recovered ')+round(old-gauge))}""")
sub('if(e.poise>0&&gauge>=e.poise)','if(phase.poise>0&&gauge>=phase.poise)')
sub('chain+=m[1].length;prev=elapsed',"""chain+=m[1].length
    const award=Math.max(0,...m.at(-2).filter(Number.isFinite))
    if(award>0&&autoChain){
     points=Math.min(60,drain34(points,prev==null?0:elapsed-prev)+award);peak=stackTier34(points);prev=elapsed
     notes.push(t('连击点 ','Chain ')+points+' (+'+award+')')
    }else if(!autoChain)prev=elapsed
    else notes.push(t('未匹配连击点','No point event'))
""")
sub('if(m){\n    chain+=',"""for(const [k,u] of stat.entries()){
    const speed=(F.autoDecay34??!F.decay33)?B.rules34.decay[k]:(+F.decay33||0)
    u.v=Math.max(0,u.v-speed*(elapsed-(u.tick??elapsed)));u.tick=elapsed
   }
   if(m){
    chain+=""")
sub('u.v=Math.max(0,u.v-(+F.decay33||0)*(elapsed-(u.at??elapsed)));u.at=elapsed','u.at=elapsed')
sub('Math.max(0,e.hp-hp-hit)','remaining')
sub('return {rows,hp,st:round(st)','return {active,remaining,rows,hp,st:round(st)')
sub('Math.max(0,e.hp-a.hp)','a.remaining')
sub('limit33(e,k,u.n)','limit33(a.active,k,u.n)')
sub('火焰巨人、葛孚雷按共享血条在下次起手切换阶段防御，其余阶段单独计算。','已关联的阶段从下次起手切换，独立血条不继承溢出、架势或异常。直伤合计包含过量伤害，不模拟过场、锁血与复活时间。')
sub('Fire Giant and Godfrey switch defenses on the next action. Other phases are separate.','Mapped phases change on the next action. New bars reset stance and buildup. Damage includes overkill. No cutscene or revival timing.')
sub("function audit28(){","""function audit28(){
 if(EN30){pop('<article data-native><h2>Review · 36 cases</h2>'+sel('Status',['仅待核','机制待核','来源待核','参数已核','全部'].map((v,i)=>opt(v,['Pending','Mechanism pending','Source pending','Checked','All'][i],'仅待核')).join(''),'rows28(this.value)')+'<div id="reviewRows28"></div></article>');rows28('仅待核');return}""")
sub("document.getElementById('reviewRows28').innerHTML='<p>共 '","if(EN30){document.getElementById('reviewRows28').innerHTML=data.map(explanation34).join('');return}\n document.getElementById('reviewRows28').innerHTML='<p>共 '")
sub("flower?'Independent bars · manual phase':'Manual phase estimate'","flower?'Independent bars · sequential estimate':'Phase estimate'")
sub("const [label,reason,[base,ix]]=e.phase29","const [label,reason,[base,ix]]=e.phase29")
sub("esc(reason)+'</details></section>'","esc(reason)+'</details></section>'")
sub("if(!e.phase29?.[0].includes('共享')||remaining==null)return e","if(!e.phase29?.[0].includes('共享')||remaining==null)return e")
put('site/battle.js',s+'\n'+read('rules34.js'))
put('../../work/test_full32.py',read('../../work/test_full31.py').replace('3.1.0','3.2.0').replace("includes('3.1')","includes('3.2')"))



