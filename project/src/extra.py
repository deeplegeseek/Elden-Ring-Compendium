exec(open('extract.py',encoding='utf8').read().split('site=Path')[0].replace(' print(k,d.row_size,len(params[k].rows[0].data))',''))
for f in Path('cache').glob('*.xml'):
 k={'BulletParam':'Bullet','AtkParam':'AtkParam_Pc','BehaviorParam':'BehaviorParam_PC'}.get(f.stem,f.stem)
 if k not in params:print('missing',k);continue
 defs[k]=paramdef.load(f)
 rows[k]={r.id:r.data for r in params[k].rows}
 assert len(next(iter(rows[k].values())))==defs[k].row_size,k
db=json.load(open('site/data.json',encoding='utf8'))
items=db['items']

exec("def rates("+Path('extract.py').read_text('utf8').split('def rates(')[1].split('def txt')[0].replace("def rates(",""))
d=json.loads(Path('cache/local.json').read_text('utf8'))
exec("def vals("+Path('battle_data.py').read_text('utf8').split('def vals(')[1].split('def read')[0])
exec("attr="+Path('battle_data.py').read_text('utf8').split('\nattr=')[1].split('def spell')[0])
reg=db['reg']
count=0;new=0
for k,o in items.items():
 i=int(k[1:]);x=d['items'].setdefault(k,{})
 if o.get('w'):
  w=row('EquipParamWeapon',i);v=next(v for v in reg['weapons'] if v['key']==o['w'])
  step=len(reg['reinforceTypes'][str(v['reinforceTypeId'])])-1
  z=row('ReinforceParamWeapon',w['reinforceTypeId']+step)
  if z:
   x['localMax']=[int(round(z[f+'AtkRate'],5)*o['base'][j]+.0001) for j,f in enumerate(('physics','magic','fire','thunder','dark'))];count+=1
 if o['t']=='战灰':
  g=row('EquipParamGem',i)
  bits=g['reserved_canMountWep']|(g['reserved2_canMountWep'][0]<<4)
  x['types']=sorted(set([t for t in x['types'] if t<88]+[88+j for j in range(8) if bits&(1<<j)]))
 if o['t']=='防具':
  a=row('EquipParamProtector',i)
  for field in ['residentSpEffectId2','residentSpEffectId3']:
   sp=a[field]
   if sp<=0:continue
   e=rates(sp)
   if e:
    new+=1
    for name,v in e.items():o['effect'].setdefault(name,v)
  if i==330100:o['extra']={'红瓶恢复':'+10%'}
 if k.startswith('G') and not o.get('spell'):
  a=row('EquipParamGoods',i)
  if a['refCategory']==1:
   q=a['refId_default'];seen=set();arr=[]
   while q>0 and q not in seen:
    seen.add(q);b=row('Bullet',q);t=row('AtkParam_Pc',b.get('atkId_Bullet'))
    for j in range(5):
     for g in [b,t]:
      sp=g.get('spEffectId'+str(j),0)
      if sp>0:
       p=payload(sp)
       if any(p[5:]) and p not in arr:arr.append(p)
    q=b.get('HitBulletID',-1)
   if arr:x['procs']=arr
 if k.startswith('W') and not o.get('w'):
  w=row('EquipParamWeapon',i)
  if w:x['status']=[sum(payload(w['spEffectBehaviorId'+str(j)])[l] for j in range(3)) for l in range(5,12)]
for k,sp in [('A8160',20381601),('A8050',20380501),('A8060',20380601),('A8100',20381001)]:
 print(k,rates(sp).get('atk0'));items[k]['effect']=rates(sp)
for k,sp in [('G11006',3604),('G11013',3554)]:
 items[k]['effect']['effectEndurance']=eff(sp)['effectEndurance']
 d['items'][k]['raw']={'时长（秒）':180}
for k in ['G11016','G11017']:
 items[k]['effect']={'effectEndurance':3.2}
 d['items'][k]['raw']={'爆炸延迟（秒）':3.2}
print(count,new)
for i in [11006,11013,11018,2011010,2011020,2011030,2011060]:
 sp=row('EquipParamGoods',i)['refId_default']
 print(i,str(eff(sp))[:156])
print(d['items']['G2000740'])
Path('cache/local.json').write_text(json.dumps(d,ensure_ascii=False),'utf8')
Path('site/data.json').write_text(json.dumps(db,ensure_ascii=False,separators=(',',':')),'utf8')

