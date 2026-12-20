from pathlib import Path
def edit(f,a,b):
 p=Path(f);s=p.read_text('utf-8-sig');assert a in s,a;p.write_text(s.replace(a,b),'utf8')
edit('profile24.js',"505,885","505,885,901")
edit('profile24.js',"j===880?'分散':'主箭'","j===880?'主箭':'分散'")
edit('build24.py',' t.append([*r,w,curr,*prior,reason])',""" evidence=''
 if r[0] in ('钩爪','黑铁大锤'):
  base=4 if r[0]=='钩爪' else 7
  def checkbase(i):
   a=get('AtkParam_Pc',i)
   return round(base*a['atkSuperArmorCorrection']/100+a['atkSuperArmor'],5)
  if len(ext)==len(ids) and all(eq(checkbase(i),q[1]) for i,q in zip(ids,ext)):
   reason='外表基础削韧取值与本机冲突'
   evidence=f"代入 {base} 可复现外表全部削韧段，本机 saWeaponDamage 为 {get('EquipParamWeapon',w)['saWeaponDamage']}"
 elif '旧样本未复现' in reason:
  def candidate(i):
   a=get('AtkParam_Pc',i)
   if not a:return None
   return [a['atkPhysCorrection'],round(get('EquipParamWeapon',w)['saWeaponDamage']*a['atkSuperArmorCorrection']/100+a['atkSuperArmor'],5)]
  for shift in (200,-1,1,-200):
   if all(candidate(i+shift) for i in ids) and matches([candidate(i+shift) for i in ids]):
    evidence='可复现外表的另一组攻击 ID '+str([i+shift for i in ids])+'，未证明由当前动画触发'
    reason='本机其他攻击行可复现外表'
    break
 t.append([*r,w,curr,*prior,evidence,reason])""")
edit('build24.py',"' '.join(vers)+' 结论',t)\nt=[]\nfor r in tab('Fextralife","' '.join(vers)+' 补充证据 结论',t)\nt=[]\nfor r in tab('Fextralife")
edit('build24.py',"b['specialNotes']=notes","""for i in notes:
 if i=='304':notes[i]='通用翻滚判定，排除武器直伤'
 elif i=='300000885':notes[i]='未启用追加基础攻击，仅计面板倍率，命中待核'
 elif i=='301100801':notes[i]='踢击派生，基础值按强化计算'
 elif i in ('300000882','300000883','300000884','300000120','300000125','300000130','303401101'):notes[i]='本段基础值和倍率均为零，仅列削韧或效果'
 elif notes[i].startswith('特殊来源'):notes[i]='身体来源，按覆盖表与强化预估，实际补正待核'
b['specialNotes']=notes
impact=[]
for key,o in items.items():
 if not o.get('w'):continue
 variants=[x for x in db['reg']['weapons'] if x['key']==o['w'] and x['reinforceTypeId']==8600]
 if not variants:continue
 w=b['items'][key]
 for j in [key]+[k for k,x in b['items'].items() if k.startswith('J') and w['typ'] in x.get('types',[])]:
  s=b['skills'].get(str(b['items'][j]['skillId']))
  if not s:continue
  hits=[z[1] for z in s[2] if any(z[3]) and (z[7] or b['attackRules'][str(z[1])][1])]
  impact.append([key,o['n'],j,s[0],hits])
report('24强化曲线影响范围','武器 名称 来源 战技 读取独立攻击倍率的攻击ID'.split(),impact)
print('8600',len(impact),sum(bool(x[-1]) for x in impact))""")
edit('patch24.py',"s=s.replace(\"+' · 补正", """s=s.replace('hit:valid?', 'hit:!mv.some(Boolean)&&!base.some(Boolean)?0:valid?')
s=s.replace("+' · 补正""")

