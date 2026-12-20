exec(open('data32.py',encoding='utf-8-sig').read().split('po=b')[0])
src=Path('history/base34/site')
b=json.loads((src/'battle.json').read_bytes())
p=params['PlayerCommonParam'].raw
start=struct.unpack_from('<Q',p,72)[0];end=struct.unpack_from('<I',p)[0]
assert start==88 and end-start==264
raw=p[start:end]
d=paramdef.load(Path('history/PlayerCommonParam.xml'))
rates=[d.get(raw,'resistRecoverPoint_'+k+'_Enemy') for k in ['Poision','Desease','Blood','Freeze','Sleep','Madness','Curse']]
assert rates==[struct.unpack_from('<f',raw,i)[0] for i in [132,136,140,148,180,184,144]]
print(rates)
def sp(i):return get('SpEffectParam',i)
for first in (320800,320810,312501,3554):
 for j in range(4):
  v=sp(first+j);w=sp(v['accumuOverFireId'])
  assert v['accumuOverVal']==[17,30,45,60][j]
  print(first,j,round(w['atkEnemyDmgCorrectRate_Physics'],2),round(w['motionInterval'],2),w['effectEndurance'])
pt={i:sp(i)['accumuVal'] for i in rows['SpEffectParam'] if sp(i)['stateInfo']==314}
def gain(a):
 x=get('AtkParam_Pc',a)
 z=[pt[x['spEffectId'+str(j)]]for j in range(5)if x['spEffectId'+str(j)]in pt]
 return z[0]if len(z)==1 else None
c=collections.Counter()
for g in b['moves']:
 for h in ['1h','2h']:
  for m in g[h]:
   gains=[gain(x[0])for x in m[6][1]]
   m.insert(-1,gains);c.update(gains)
print(c)
s=open("release29.py",encoding="utf-8-sig").read();exec(s[s.index("em=json.loads(Path('history/er29"):s.index("events=[u for m")])
links=[]
for name,event,ids in [('m13_00_00_00',13002811,[21100072,21101072]),('m20_01_00_00',20012811,[52200089,52201089]),('m21_01_00_00',21012811,[51300099,51301099])]:
 ev=list(script(name))
 a=next(a for i,k,a in ev if i==event and k=='IF Character HP Ratio' and a[2]==5)
 assert any(k=='Create Referred Damage Pair' and u[0]==a[1] for i,k,u in ev)
 ratio=round(struct.unpack('<f',struct.pack('<i',a[3]))[0],5)
 print(event,ratio)
 for j,key in enumerate(ids):
  e=next(e for e in b['enemies']if int(e['id'])==key)
  e['phase29']=[f'第{j+1}阶段 · 共享血条',f'本机事件 {event}，剩余生命 ≤{ratio*100:g}% 时进入切换条件，过场延迟待核。',[e['hp'],j]]
  e['boundary34']=ratio
 links.append(ids)
sa=collections.Counter()
for e in b['enemies']:
 v=get('NpcParam',int(e['id']))
 mods=[sp(n)['changeSaRecoveryVelocity']for j in range(32) if (n:=v['spEffectID'+str(j)]) in rows['SpEffectParam']]
 delay=round(5*(1+v['superArmorRecoverCorrection']),2)
 ok=delay>0 and abs(delay-e['delay'])<=.011 and all(i==1 for i in mods) and (e['poise']or 0)>0
 e['auto34']=ok;sa[ok]+=1
print(sa)
b['rules34']={'decay':rates,'shared':links+[[47600050,47601050],[47200070,47210070]],'bars':[[21200056,21202056],[52300096,52300296,52300396],[52300196,52300496,52300596],[21900078,22000078],[47100038,47101038],[20300124,20310024],[20300024,20310024]]}
for obj,name in [(b,'battle'),(json.loads((src/'data.json').read_bytes()),'data')]:
 obj['meta'].update(appVersion='3.2.0',generated=datetime.datetime.now(datetime.timezone.utc).isoformat())
 Path('site/'+name+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
