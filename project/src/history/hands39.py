exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
b=json.loads(Path('history/base39/site/battle.json').read_bytes())
db=json.loads(Path('history/base39/site/data.json').read_bytes())
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
radahn=False
b['point39']={}
c=collections.Counter();miss=[]
for k,o in db['items'].items():
 if not o.get('w'):continue
 x=b['items'][k];w=get('EquipParamWeapon',int(k[1:]))
 if x['typ'] in (65,67,69,90):
  vs=[v for v in db['reg']['weapons']if v['key']==o['w']]
  x['guards39']={}
  for v in vs:
   a=v['affinityId'];ww=get('EquipParamWeapon',int(k[1:])+max(0,a)*100)
   if not ww or ww['reinforceTypeId']!=v['reinforceTypeId']:continue
   arr=[]
   for lv in range(26):
    rr=get('ReinforceParamWeapon',v['reinforceTypeId']+lv)
    if not rr:break
    arr.append([round(ww[j+'GuardCutRate']*rr[l+'GuardCutRate'],2)for j,l in zip(['phys','mag','fire','thun','dark'],['physics','magic','fire','thunder','dark'])]+[int(ww['staminaGuardDef']*rr['staminaGuardDefRate']+1e-5)])
   x['guards39'][a]=arr
  c['shields']+=1
 if x.get('mv') is None:continue
 group=b['moves'][x['mv']]
 for m in group.get('paired',[]):
  name=m[0];c['all']+=1
  for anim in by.get((norm(o['en']),'Paired '+name),[]):
   events39=events[anim['class']][anim['id']]['hits']
   seg=[];hands=''
   for h in sorted(events39,key=lambda z:z['start']):
    if h['judge']<800 or h['judge']>=1000:continue
    z=resolve(w,h)
    if not z or not z[3] or any(z[-1]):continue
    if h.get('hand') not in ('L','R'):continue
    seg.append(z[:7]);hands+=h['hand']
   if sorted(z[1][0] for z in seg)!=sorted(m[1]):continue
   gains=[];rates=[]
   for z in seg:
    q=get('AtkParam_Pc',z[0]);rates.append(q['statusAilmentAtkPowerCorrectRate'])
    b['point39'][z[0]]=q['statusAilmentAtkPowerCorrectRate_byPoint']
    fx=[get('SpEffectParam',q['spEffectId'+str(i)])for i in range(5)]
    pts=[v['accumuVal']for v in fx if v and v['stateInfo']==314]
    gains.append(pts[0] if len(pts)==1 else None)
   x.setdefault('dual39',{})[name]=[anim['id'],seg,hands,gains,rates]
   c['ok']+=1
   if name=='Jumping L1':c['jump']+=1
   break
  else:
   if name=='Jumping L1':miss.append((k,o['n'],x['typ'],m[1]))
print(c,miss[:15])
for k in ['W4000000','W9000000','W32050000']:
 x=b['items'][k];print(k,x.get('dual39',{}).get('Jumping L1'),len(x.get('guards39',{})))
for obj in [b,db]:obj['meta']['appVersion']='3.7.0'
for key,obj in [('battle',b),('data',db)]:Path('site/'+key+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')

