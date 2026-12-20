exec(open('release24.py',encoding='utf-8-sig').read())
old={}
for filename in sorted(d.glob('old*.bin')):
 version=regulation.load(str(filename))[24:32].decode()
 if version in old:continue
 ps=param.load_params(str(filename))
 old[version]={k:{r.id:r.data for r in ps[k].rows} for k in ['EquipParamWeapon','ReinforceParamWeapon','AtkParam_Pc','BehaviorParam_PC','Magic','EquipParamAccessory','AttackElementCorrectParam']}
def val(store,table,id,key):
 r=store[table].get(int(id))
 return round(defs[table].get(r,key),5) if r and len(r)==defs[table].row_size else None
def eq(x,y):return x!=None and abs(float(x)-float(y))<=.00051
def save(n,header,t):
 report(n,header.split(),t)
 print(n,len(t),collections.Counter(x[-1] for x in t))
vers=sorted(old)
print(vers)
t=[]
for v,k,i,f,x,y in tab('旧规则文件与本机差异'):
 a0=val(old[v],k,i,f);a1=val(rows,k,i,f)
 assert eq(a0,x) and eq(a1,y),(v,k,i,f,x,y,a0,a1)
 t.append([v,k,i,f,a0,a1,'规则文件数值变化'])
save('24旧规则原值复验','版本 表 行 字段 旧文件 本机 结论',t)
t=[]
for v,c,i,en,f,x,y,_ in tab('历版参数与本机差异'):
 a1=val(rows,'AtkParam_Pc',i,f)
 assert eq(a1,y),(i,f,a1,y)
 prior=[val(old[h],'AtkParam_Pc',i,f) for h in vers]
 ref={'1.08.1':'10811000','1.09.1':'10911000','1.10':'11001000'}.get(v)
 a0=prior[vers.index(ref)] if ref else None
 verdict='显示精度' if eq(x,a1) else '对应旧版支持版本变化' if eq(a0,x) else '同版来源冲突' if a0!=None else '其他旧文件有相同值' if any(eq(r,x) for r in prior) else '仅社区记录，原因待证'
 t.append([v,c,i,en,f,x,a1,*prior,verdict])
save('24历版差异归因','版本 分类 攻击ID 名称 字段 社区 本机 '+' '.join(vers)+' 结论',t)
t=[]
for lv,rate in enumerate(b['baseRates']['8600']):
 prior=[val(old[h],'ReinforceParamWeapon',8600+lv,'baseAtkRate') for h in vers]
 t.append([lv,b['baseRates']['0'][lv],rate,*prior,'旧文件已存在' if any(eq(a,rate) for a in prior) else '未证实'])
save('24强化曲线8600','等级 普通对照 本机8600 '+' '.join(vers)+' 结论',t)
t=[]
for r in tab('全动作同版差异'):
 ids=ast.literal_eval(r[11]);w=next(int(k[1:]) for k,o in items.items() if k.startswith('W') and o['n']==r[0])
 def calc(store):
  sa=val(store,'EquipParamWeapon',w,'saWeaponDamage')
  if sa==None or any(val(store,'AtkParam_Pc',i,'atkPhysCorrection')==None for i in ids):return ''
  return [[val(store,'AtkParam_Pc',i,'atkPhysCorrection'),round(sa*val(store,'AtkParam_Pc',i,'atkSuperArmorCorrection')*.01+val(store,'AtkParam_Pc',i,'atkSuperArmor'),5)] for i in ids]
 prior=[calc(old[h]) for h in vers];curr=calc(rows)
 ext=list(zip(splitnums(r[4]),splitnums(r[6])))
 def matches(a):return len(a)==len(ext) and all(eq(m,x) and eq(s,y) for (m,s),(x,y) in zip(a,ext))
 reason='分段顺序不同，属性按段对照' if '顺序' in r[3] else '属性标注冲突' if r[3]=='属性' else '显示精度或属性差' if matches(curr) else '旧参数可重现数值' if any(matches(a) for a in prior) else '同动作数值冲突，旧样本未复现'
 evidence=''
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
 t.append([*r,w,curr,*prior,evidence,reason])
save('24动作差异归因','中文 英文 动作 差异 外表倍率 本机倍率 外表削韧 本机削韧 外表属性 本机属性 动画 攻击ID 备注 武器ID 本机原始倍率与削韧 '+' '.join(vers)+' 补充证据 结论',t)
t=[]
for r in tab('Fextralife单页复核'):
 verdict={'单页与本机一致':'总表与单页不同，单页支持本机','无常规时长':'无常规时长','共享单页，未分等级':'单页未区分等级'}.get(r[4],'历史样本支持旧值' if r[6]=='旧值吻合' else '计时口径待核' if r[0]=='G11017' else '仍有字段冲突，版本未证实')
 t.append([*r,verdict])
save('24网站差异归因','编号 名称 英文 总表到本机 单页核对 单页字段 历史结论 历史依据 链接 结论',t)
report('24动画映射','动画 战技ID 名称 依据'.split(),[[k,*v] for k,v in sorted(b['eventNames'].items())])
notes={}
for i,(ov,add,one,src) in b['attackRules'].items():
 if src!=1 and ov!=1005:continue
 notes[i]='固定基础魔力 270，不随强化或智力变化' if i in ('300000682','300000683') else '火焰唾球仅计强化，1005 无对应补正行' if ov==1005 else '按盾强化与信仰补正' if i in ('303208905','303208906') else '踢击基础部分按强化计算' if i=='301100800' else '特殊来源，按参数估算，实际命中待核'
for i in notes:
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
print('8600',len(impact),sum(bool(x[-1]) for x in impact))
report('24特殊补正','攻击ID 覆盖表 加基础 禁双持 来源 处理'.split(),[[i,*b['attackRules'][i],s] for i,s in notes.items()])
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')

