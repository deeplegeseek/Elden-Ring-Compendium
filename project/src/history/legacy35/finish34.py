from pathlib import Path
import csv,json
p=Path('site/battle.js');s=p.read_text('utf-8-sig')
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub("if(combo[id])h+='<p>连续攻击一至三档　+'+combo[id]+'，停止攻击约 1.5 秒后开始衰减。</p>'","""if(combo[id])h+='<p data-native>'+tx30('连击点 17 / 30 / 45 对应加成 +','Bonuses at 17 / 30 / 45 points +')+combo[id]+tx30('。60 点倍率与 45 点相同。',' · Same multiplier at 60 and 45 points.')+'</p>'""")
sub(" return '<h3>整场试算 · 同一攻击", """ if(EN30)return '<article data-native><h3>Encounter estimate · repeat one action</h3><small>Phase thresholds are estimates. No overflow between stages, cutscene timing, healing or location modifiers.</small>'+table(['Phase','HP budget','Hit damage','Actions'],rows.map(r=>r.map(v=>v??'—')))+'<p>Total '+rows.reduce((n,r)=>n+r[1],0)+' HP · '+(rows.every(r=>r[3]!=null)?rows.reduce((n,r)=>n+r[3],0):'—')+' actions</p></article>'
 return '<h3>整场试算 · 同一攻击""")
sub("const notes=[]\n   if(!missing&&remaining<=0", """const notes=[]
   if(!missing&&remaining<=threshold34(active)""")
sub("function next34(e){","""function threshold34(e){
 if(+e.id===21200056)return 1
 if(+e.id===47100038)return Math.floor(e.hp*.01)
 return 0
}
function next34(e){""")
sub("let hp=state.hp\n  if(shared)", "let hp=Math.max(0,state.hp-threshold34({...t,hp:state.hp}))\n  if(shared)")
sub("const phase=phase32(active,missing?null:remaining)","const phase=phase32(active,missing?null:remaining)")
sub("if(phase.part32)notes.push", "if(remaining===0)notes.push(t('血条已空，仅算理论输出','Empty HP bar, theoretical damage only'));if(phase.part32)notes.push")
sub("if(phase.part32!==previousPhase&&previousPhase){last=null;gauge=0}", "if(phase.part32!==previousPhase&&previousPhase){last=null;gauge=0;notes.push(t('切换时架势按重置估算','Stance reset assumed'))}")
sub("if(m){\n    chain+=", "if(!m)notes.push(t('本步不计连击点与异常','No point or status credit'));if(m){\n    chain+=")
sub("if(award>0&&autoChain){","if(award>0&&autoChain){")
sub("if(phase.part32)notes.push(t('阶段 '", "if(phase.part32)notes.push(t('阶段 '")
sub("t('组合时间轴 · 参数估算','Timeline · parameter estimate')+'</h3>'+options34(e)", """t('组合时间轴 · 参数估算','Timeline · parameter estimate')+'</h3><p class="gold">'+t('异常衰减 ','Decay ')+((F.autoDecay34??!F.decay33)?5:+F.decay33||0)+'/s · '+t('架势恢复 ','Stance regen ')+((F.autoStance34??!F.regen33)?e.auto34?'≈13':t('待核','pending'):+F.regen33||0)+'/s · '+t('连击 ','Chains ')+((F.autoChain34??!F.hits33)?t('按点数','points'):t('手动','manual'))+'</p>'+options34(e)""")
sub("return '<p data-native class=\"gold\">'+msg+'</p>'", """return '<p data-native class="gold">'+msg+'</p>'""")
sub("const [status,key,name,label,why,ext,local,proof]=r,i=B.review28.indexOf(r)", "const [status,key,name,label,why,ext,local,proof]=r,i=B.review28.indexOf(r)")
sub("t('一周目实体生命 · 本机复算'", "t('一周目实体生命 · 本机复算'")
sub("if(!e.gear28)return s","if(!e.gear28)return s")
sub("let s=e.chara?' · 配置 '", """if(EN30)return (e.chara?' · Character '+e.chara:'')+(e.phase29?' · Phase record':'')+(e.audit28&&e.audit28[0]!=='参数已核'?' · Pending':'')
 let s=e.chara?' · 配置 '""")
sub("t('组合时间轴 · 参数估算'", "t('组合时间轴 · 参数估算'")
sub("if(e.boundary34)msg+=", "if(e.boundary34)msg+=")
sub("t('命", "t('命") if False else None
sub("if(!e.phase29?.[0].includes('共享')||remaining==null)return e","if(!e.phase29?.[0].includes('共享')||remaining==null)return e")
p.write_text(s,'utf-8-sig')
b=json.loads(Path('site/battle.json').read_bytes())
d=json.loads(Path('site/data.json').read_bytes())
with open('../3.2_未确认项目.csv','w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerow(['类型','编号','名称','范围或原因'])
 for a in [('异常','衰减起点、持续锁定、触发伤害与高周目修正'),('连击','同动作多判定取最高一次、点数衰减与1.5秒覆盖顺序'),('架势','13点每秒为外部估算，失衡与转阶段重置待核'),('阶段','过场、阶段回复比例与锁血，蕾娜菈屏障和幽影树化身处决条件'),('英文','部分社区解释、资料原文、历史档案仍保留原语言')]:w.writerow([a[0],'','',a[1]])
 for e in b['enemies']:
  if not e['auto34']:w.writerow(['不自动恢复架势',e['id'],e['z'],'缺少匹配延迟、有效阈值或存在特殊修正'])
  if '[Boss]' in e['n'] and not any(int(e['id']) in g for g in b['rules34']['shared']+b['rules34']['bars']):w.writerow(['未映射额外阶段',e['id'],e['z'],'可能为单阶段，不推断存在下一阶段'])
 for k,x in b['items'].items():
  if x.get('mv')==None:continue
  for h in ['1h','2h']:
   for m in b['moves'][x['mv']][h]:
    if all(i==None for i in m[-2]):w.writerow(['未匹配连击事件',k,d['items'][k]['n'],h+' '+m[0]])

s=p.read_text('utf-8-sig')
s=s.replace("return '<p data-native class=\"gold\">'+msg+'</p>'", """return '<p data-native class="gold">'+msg+'</p><details data-native><summary>'+t('自动计算依据与待核项','Automatic rules and open questions')+'</summary><p>'+t('本机 PlayerCommonParam 的七种敌方恢复字段均为 5 点/秒。仅对一周目普通近战计算，首次命中后按时间连续扣减，起始延迟和异常锁定待核。','Local PlayerCommonParam specifies 5/s for all seven enemy status meters. NG melee only. Continuous decay is assumed. Onset delay and lockouts remain unknown.')+'</p><p>'+t('架势延迟核对本机 superArmorRecoverCorrection。13 点/秒来自外部资料，仅在延迟与常驻倍率检查通过后试算。非引擎实测。','Delay checked against local superArmorRecoverCorrection. Community rate of 13/s used only for matching delays without special recovery multipliers. Not playtested.')+'</p><p>'+t('连击读取攻击段效果的 accumuVal，未匹配的段不加点。战技、法术、投射物及多段实际接触顺序未核。转阶段在下次起手更新，不含过场、破盾或处决。','Chains use accumuVal on mapped melee attacks. Spells, projectiles, skill points and actual contact order remain unverified. Phases update next action, without cutscenes, barrier breaks or criticals.')+'</p><a target="_blank" rel="noopener" href="https://eldenring.wiki.gg/wiki/Stance">Stance ↗</a> · <a target="_blank" rel="noopener" href="https://eldenring.wiki.gg/wiki/Winged_Sword_Insignia">Winged Sword Insignia ↗</a></details>'""")
p.write_text(s,'utf-8-sig')
