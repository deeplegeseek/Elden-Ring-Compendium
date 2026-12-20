exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
k='AttackElementCorrectParam';defs[k]=paramdef.load(Path('history/'+k+'.xml'));rows[k]={r.id:r.data for r in params[k].rows}

from datetime import date
base=Path('history/base44/site')
b,db=[json.loads((base/f'{x}.json').read_bytes())for x in ['battle','data']]
assert hashlib.sha256(p.read_bytes()).hexdigest()==b['meta']['sha256']
graph=get('CalcCorrectGraph',3)
db['reg']['calcCorrectGraphs']['3']=[dict(maxVal=graph['stageMaxVal'+n],maxGrowVal=graph['stageMaxGrowVal'+n]/100,adjPt=graph['adjPt_maxGrowVal'+n])for n in '01234']
out=b['goods44']={}
def effect(i):return get('SpEffectParam',i) if i>0 else {}
for i in [1691,1701]:
 x=effect(i);print(i,x['staminaAttackRate'],x['saAttackPowerRate'])
for i in [3200000,3200010,6300140,6300150,6300160]:
 assert not any(effect(get('AtkParam_Pc',i)['spEffectId'+str(j)]).get(k+'AttackPower') for j in range(5) for k in ['poizon','madness'])
for i in [300,301,302,320,321,330,340,350,351,360,370,400,420,430,440,460,470,490,510,600,640,650,660,661,670,1700,1710,1720,1730,1740,1750,1830,1831,1840,1841,2000300,2000310,2000320,2000330,2000340,2000360,2000370,2000600,2000620,2000650]:
 key='G'+str(i)
 g=get('EquipParamGoods',i);j=g['refId_default'];wid=g['refVirtualWepId']
 w=get('EquipParamWeapon',wid)if wid>0 else {}
 corr=get('AttackElementCorrectParam',w['attackElementCorrectId']) if w else {}
 seen=set();hits=[]
 while j>0 and j not in seen:
  seen.add(j);q=get('Bullet',j)
  if not q:break
  aid=q['atkId_Bullet'];a=get('AtkParam_Pc',aid) if aid>0 else get("AtkParam_Pc",0)
  bid=j;j=q['HitBulletID']
  if not a:continue
  vec=[a['atk'+v] for v in ['Phys','Mag','Fire','Thun','Dark']]
  powers=[0]*7;ids=[0]*7
  for r in [a,q]:
   for n in range(5):
    sid=r['spEffectId'+str(n)];s=effect(sid)
    for h,v in enumerate(['poizon','disease','blood','freeze','sleep','madness','curse']):
     value=s.get(v+'AttackPower',0)
     if 0<value<9999:
      powers[h]=value;ids[h]=sid
      if s['stateInfo'] in (2,5,6,260) and (s['changeHpRate']>0 or s['changeHpPoint']>0):
       b['proc43'][str(sid)]=[s[l] for l in 'stateInfo changeHpRate changeHpPoint effectEndurance motionInterval'.split()]
  if not any(vec+powers):continue
  scales=[]
  for v in ['Physics','Magic','Fire','Thunder','Dark']:
   scale=[]
   for h,l in enumerate(['Strength','Dexterity','Magic','Faith','Luck']):
    if not corr.get('is'+l+'Correct_by'+v):continue
    raw=corr['overwrite'+l+'CorrectRate_by'+v]
    coef=w['correct'+('Agility' if h==1 else l)] if raw==-1 else raw
    if coef:scale.append([h+3,coef/100,w['correctType_'+v]])
   scales.append(scale)
  cats=[a['subCategory1'],a['subCategory2']]
  hits.append(dict(id=aid,bullet=bid,vec=vec,sa=round(a['atkSuperArmor'],3),type=[2,1,3,0][min(3,a['atkAttribute'])],cats=cats,scales=scales,source=[powers,ids],fp=max(0,g['consumeMP']),virtual=wid))
 if hits:
  hit=max(hits,key=lambda h:(any(h['source'][0]),sum(h['vec'])+sum(h['source'][0]),h['sa']))
  out[key]=hit
  print(i,db['items'][key]['n'],hit['vec'],hit['source'][0],hit['cats'],hit['sa'])
for k,main,extra,zh,en in [('A2190',321900,321901,'咆哮类 106 / 116','Roars 106 / 116'),('A2210',322100,20383000,'普通投壶 108','Regular pots 108')]:
 o=db['items'][k];a=o['numbers30'][0];assert a[2]==main
 a[:2]=[zh,en]
 o['numbers30'].append(['龙息类 107' if k=='A2190' else '大壶 131','Dragon breaths 107' if k=='A2190' else 'Hefty pots 131',extra,[[x,y,'+10%']for x,y,_ in a[3]]])
 b.setdefault('main44',{})[k]=[effect(main)['magicSubCategoryChange1'],round(effect(main)['physicsAttackRate'],3)]
b['frost44']=[round(effect(880)['fireDamageCutRate'],3),effect(880)['effectEndurance']]
for name,d in [('data',db),('battle',b)]:
 d['meta'].update(appVersion='3.12.0',generated=date.today().isoformat())
 Path('site/'+name+'.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),encoding='utf8')



