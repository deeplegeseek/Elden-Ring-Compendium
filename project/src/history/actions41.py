exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
import csv,xml.etree.ElementTree as ET
base=Path('history/base41/site')
b=json.loads((base/'battle.json').read_bytes());db=json.loads((base/'data.json').read_bytes());items=db['items']
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
xml=ET.parse('history/defs27/AtkParam.xml')
fields=xml.find('Fields')
for r in list(fields):
 if 'RemovedVersion' in r.attrib:fields.remove(r)
xml.write('history/atk41.xml',encoding='utf-8')
ad=paramdef.load(Path('history/atk41.xml'));assert ad.row_size==456
tags=b['tags41']={};fx=b['fx41']={};radahn=False
cnt=collections.Counter();miss=[];diff=[];counts=[];check=[]
for k in ['A2130','A2180','A2200','A2120','A8040','A8130','A8140','A2090','A2060','A2140','P930100','P5230100','G11014','A1230','A1231','A8230']:
 o=items[k];i=o['numbers30'][0][2];v=get('SpEffectParam',i)
 typ='atkEnemyDmgCorrectRate_Physics' if v['atkEnemyDmgCorrectRate_Physics']!=1 else 'physicsAttackRate'
 rate=round(v[typ],5);assert rate==o.get('effect',{}).get('atk0',1.2 if k=='A8230' else -1),(k,rate)
 cat=v['magicSubCategoryChange1'];fx[k]=[cat,rate,typ.startswith('atkEnemy'),i]
 check.append([k,o['n'],i,cat,typ,rate])
def tag(i):
 if i in tags:return tags[i]
 r=ad.as_dict(rows['AtkParam_Pc'][i])
 assert r['atkPhysCorrection']==get('AtkParam_Pc',i)['atkPhysCorrection']
 tags[i]=[r['subCategory'+str(j)]for j in range(1,11)if r['subCategory'+str(j)]>0]
 return tags[i]
def make(label,m,w):
 hs=sorted(events.get(m['class'],{}).get(m['id'],{}).get('hits',[]),key=lambda x:x['start'])
 if not hs:return
 seg=[];rates=[];pts=[];costs=set();hands=''
 for h in hs:
  j=h['judge']
  if len(hs)>1 and (j<10 or j==592 or 5000<=j<5010):continue
  if j>=1000:return
  z=resolve(w,h)
  if not z or not z[3] or any(z[-1]):return
  v=w['behaviorVariationId'];bh=get('BehaviorParam_PC',100000000+v*1000+j)or get('BehaviorParam_PC',100000000+v//100*100000+j)
  if bh['refType']!=0:return
  costs.add(bh['stamina'])
  x=get('AtkParam_Pc',z[0])
  if label in crit and x['throwFlag']!=2:return
  tag(z[0]);seg.append(z[:7]);hands+=h.get('hand','?')
  rates.append(x['statusAilmentAtkPowerCorrectRate']);b['point39'][z[0]]=x['statusAilmentAtkPowerCorrectRate_byPoint']
  eff=[get('SpEffectParam',x['spEffectId'+str(j)])for j in range(5)]
  p=[a['accumuVal']for a in eff if a and a['stateInfo']==314]
  pts.append(p[0]if len(p)==1 else None)
 if not seg:return
 return [label,[s[1][0]for s in seg],seg[0][3],None,None,next(iter(costs))if len(costs)==1 and label not in crit else None,[m['id'],seg,'本机参数 · 动画关联试算'],pts,rates,hands]
crit=['Riposte','Backstab','1h Weak-Point Riposte','Backstab (Ground Stab, PvE)']
for k,o in items.items():
 if not o.get('w'):continue
 x=b['items'][k];w=get('EquipParamWeapon',int(k[1:]));n=norm(o['en'])
 x['critical41']=100+w['throwAtkRate']
 if x.get('mv') is None:continue
 g=b['moves'][x['mv']]
 for h in ['1h','2h']:
  for m in g[h]:
   for z in m[6][1]:
    i=z[0];cat=tag(i);a=get('AtkParam_Pc',i)
    cnt['base']+=1
    expected=round(w['saWeaponDamage']*a['atkSuperArmorCorrection']/100+a['atkSuperArmor'],4)
    mv=vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection')
    if mv!=z[1] or abs(expected-z[2])>.001:diff.append([k,o['n'],h,m[0],i,z[1],mv,z[2],expected])
 for label,v in x.get('dual39',{}).items():
  for z in v[1]:tag(z[0])
 new=x['extra41']={}
 for (a,label),ms in by.items():
  if a!=n:continue
  if not (label in crit or label.startswith(('Offhand L1','Mounted ')) or label in ['1h Crouch R1','2h Crouch R1','Paired Crouch L1','Shieldpoke']or label.endswith(' Feint')):continue
  if label in crit and not w['enableThrow']:continue
  if label.startswith('Offhand')and x['typ'] in [65,67,69,90,57,61,87]:continue
  if label.startswith('Mounted L2 Charging'):continue
  choices=[r for m in ms if (r:=make(label,m,w))]
  if not choices or len(set(str((r[1],r[6][1]))for r in choices))>1:
   miss.append([k,o['n'],label,'动画或参数分支不唯一，或含独立投射物']);continue
  v=choices[0]
  if label=='Paired Crouch L1':
   if set(v[9])=={'R','L'}:x.setdefault('dual39',{})['Crouching L1']=[v[6][0],v[6][1],v[9],v[7],v[8]]
   else:continue
  else:new[label]=v[:9]
  cnt[label]+=1
 counts.append([k,o['n'],x['critical41'],len(g['1h']),len(g['2h']),len(x.get('dual39',{})),*['有'if z in new else '—'for z in ['Offhand L1 1','1h Crouch R1','2h Crouch R1','Shieldpoke',*crit]]])
def write(name,header,rows):
 with open('../3.9_'+name+'.csv','w',encoding='utf-8-sig',newline='')as f:
  wr=csv.writer(f);wr.writerow(header);wr.writerows(rows)
write('动作覆盖',['ID','武器','致命','单手原动作','双手原动作','双持','副手轻击','单手独立蹲击','双手独立蹲击','盾戳','正面处决','背刺','弱点处决','倒地刺击'],counts)
write('动作未匹配',['ID','武器','动作','原因'],miss)
write('增伤参数',['ID','名称','效果ID','触发类别','字段','倍率'],check)
write('基础段差异',['ID','武器','握持','动作','攻击ID','旧倍率','参数倍率','旧削韧','参数削韧'],diff)
print('diff',len(diff),diff[:2]);print('miss',len(miss),collections.Counter(x[2] for x in miss).most_common(6));print(cnt);print(fx)
exec(open('history/buffs41.py',encoding='utf8').read())
for key,obj in [('battle',b),('data',db)]:
 obj['meta']['appVersion']='3.9.0'
 Path('site/'+key+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')



