exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
from erlib import dcx,bnd4
import struct,ast,functools
d=Path('history')
src=(d/'er_files.py').read_text('utf8')
exec(src[src.index('def read_tae('):])
a=bnd4.BND4(dcx.decompress(modfiles.read(dvd,None,'/chr/c0000.anibnd.dcx'),oodle=helper))
taes=dict(read_tae(a.read(e)) for e in a.entries if e.name.endswith('.tae'))
def ev(sec,i,path=()):
 if (sec,i) in path or i not in taes.get(sec,{}):return []
 events,imp=taes[sec][i]
 return events+(ev(*divmod(imp,1000000),path+((sec,i),)) if imp else [])
snap=d/'release21.json'
if not snap.exists():snap.write_bytes(Path('site/battle.json').read_bytes())
b=json.loads(snap.read_bytes())
from erlib import regulation
assert regulation.load(str(game/'regulation.bin'))[24:32]==b'11730034'
get=functools.lru_cache(None)(row)
mapping=ast.literal_eval((d/'import.py').read_text('utf8').split('MOVE_NAMES = ')[1].split('\ndef fetch')[0].strip())
ids={v.removesuffix(' Release'):int(k) for k,v in mapping.items()}
def localhits(w,g,u):
 i=ids[g+' '+u[0]]
 sec=next((s for s in (w['spAtkcategory'],w['wepmotionCategory']) if i in taes.get(s,{})),None)
 events=ev(sec,i);clock=frame_clock(events)
 hits=sorted((clock(s)+1,max(clock(s)+1,clock(e)),struct.unpack_from('<i',p,8)[0],t) for t,s,e,p in events if t in (1,2,307) and e<1e6)
 return sec,i,hits
def actions():
 for k,x in b['items'].items():
  if x.get('mv') is None:continue
  w=get('EquipParamWeapon',int(k[1:]))
  for g in ('1h','2h'):
   for u in b['moves'][x['mv']][g]:yield k,x,w,g,u

def bulletchain(i,seen=()):
 if i in seen or not i or i<0:return
 q=get('Bullet',i)
 if not q:return
 yield i,q['atkId_Bullet'],q['numShoot']
 for key in ['HitBulletID','intervalCreateBulletId']:yield from bulletchain(q[key],seen+(i,))
def bh(w,j):
 v=w['behaviorVariationId']
 return get('BehaviorParam_PC',100000000+v*1000+j) or get('BehaviorParam_PC',100000000+v//100*100000+j)
def hitdata(aid,w):
 a=get('AtkParam_Pc',aid)
 if not a:return
 mv=vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection')
 base=vals(a,'atkPhys atkMag atkFire atkThun atkDark')
 t=a['atkAttribute'];t={253:w['atkAttribute'],252:w['atkAttribute2']}.get(t,t)
 typ={0:'slash',1:'strike',2:'pierce',3:'standard'}.get(t)
 return [aid,mv,round(w['saWeaponDamage']*a['atkSuperArmorCorrection']/100+a['atkSuperArmor'],4),typ,base]
result=[];count=collections.Counter()
for k,x,w,g,u in actions():
 anim,parts,note=u[6]
 if '候选' not in note and '投射物' not in note:continue
 sec,i,hits=localhits(w,g,u)
 if not anim:anim=f'a{sec:03d}_{i:06d}'
 trace=[];chain={};alts=[]
 for start,end,j,t in hits:
  h=bh(w,j)
  if not h or j>=1000 or (t==307 and j==550):continue
  bullets=list(bulletchain(h['refId'])) if h['refType']==1 else []
  aid=bullets[0][1] if bullets else h['refId'] if h['refType']==0 else None
  if not aid:continue
  trace.append([aid,j,start,end,t])
  for qid,other,n in bullets[1:]:
   z=hitdata(other,w)
   if z and (any(z[1]) or any(z[4])):chain.setdefault(other,z+[qid,n])
 for s in parts:
  a=next((z for z in trace if z[0]==s[0] and z[1]==s[4]),None) or next((z for z in trace if z[0]==s[0]),None)
  assert a,(k,g,u[0],s,trace)
  s[4:7]=a[1:4]
 parts.sort(key=lambda s:s[5])
 u[1]=[s[1][0] for s in parts];u[2]=parts[0][3]
 if '候选' in note:
  count['候选']+=1
  if not u[6][0]:note='本机动画与行为参数对应'
  else:note='本机动画判定 · 实际分支待核';count['分支']+=1
 if '分支待核' in note:
  for s in parts:
   j=s[4]
   other=bh(w,j+200) if g=='2h' and j<200 else {}
   if other and other['refType']==0:
    z=hitdata(other['refId'],w)
    if z and z[1]!=[0]*5:alts.append(z)
  if u[0]=='Running R2':alts=[hitdata(bh(w,j)['refId'],w) for j in [125,128]]
 if any(z[4]==2 for z in trace):note+=' · 按所列投射物初击'
 if len(trace)>len(parts):note+='，同类判定不重复叠加'
 if chain:count['后续']+=1
 u[6]=[anim,parts,note,list(chain.values()),alts,trace]
 result.append([items[k]['n'],g,u[0],anim,note,trace,parts,list(chain.values()),alts])
print(count)
with open('../本机动画与弹道复核.tsv','w',encoding='utf-8-sig',newline='') as f:
 t=csv.writer(f,delimiter='\t');t.writerow(['名称','握持','动作','动画','说明','事件 [攻击编号,判定,首帧,末帧,类型]','初击','后续候选','分支对照']);t.writerows(result)
b['localRules'].update(count=13004,inferred=17)
arts={i:names['en']['ArtsName'].get(i) for i in rows['SwordArtsParam'] if names['zh']['ArtsName'].get(i) and not re.search(r'dummy|ERROR|%null',names['zh']['ArtsName'][i],re.I)}
an={norm(en):i for i,en in arts.items() if en}
refs=json.loads((d/'BehaviorParam_PC.json').read_text('utf-8-sig'))['Entries']
matches=collections.defaultdict(list)
for rec in refs:
 s=rec['Entries'][0]
 if '[AOW]' not in s:continue
 art=an.get(norm(s.split('[AOW]')[1]))
 if art:matches[art].append(rec['ID'])

labels={a['ID']:a['Entries'][0] for a in refs}
def skillrows(i):
 h=get('BehaviorParam_PC',i)
 if not h:return
 seq=[(0,h['refId'],1)] if h['refType']==0 else bulletchain(h['refId']) if h['refType']==1 else []
 for bullet,aid,n in seq:
  a=get('AtkParam_Pc',aid)
  if not a:continue
  mv=vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection')
  base=vals(a,'atkPhys atkMag atkFire atkThun atkDark')
  if not (any(mv) or any(base) or a['atkSuperArmor']):continue
  yield [i,aid,mv,base,a['atkAttribute'],round(a['atkSuperArmorCorrection'],3),round(a['atkSuperArmor'],3),bullet,n]
artsbyname=collections.defaultdict(list)
for aid,en in arts.items():
 if en:artsbyname[norm(en)].append(aid)
for k,x in b['items'].items():
 if not (items[k].get('w') or k.startswith('J')):continue
 w=get('EquipParamWeapon' if k.startswith('W') else 'EquipParamGem',int(k[1:]))
 art=w.get('swordArtsParamId')
 if k.startswith('W'):x['weaponFields']=[w['behaviorVariationId'],w['saWeaponDamage'],w['atkAttribute'],w['atkAttribute2']]
 x['skillId']=art
b['skills']={}
for aid,en in arts.items():
 a=get('SwordArtsParam',aid)
 refs0=matches.get(an.get(norm(en or '')),[])
 segments=[z for i in refs0 for z in skillrows(i)]
 b['skills'][aid]=[names['zh']['ArtsName'][aid],vals(a,'useMagicPoint_L2 useMagicPoint_R1 useMagicPoint_R2 useMagicPoint_L1'),segments,len(artsbyname[norm(en or '')])>1]
b['dlcEvents']={}
for s in sorted(taes):
 if s<600:continue
 for i in sorted(taes[s]):
  if not 40000<=i<45000:continue
  events=ev(s,i);clock=frame_clock(events)
  for t,a,e,p in events:
   if t not in (1,2,307):continue
   j=struct.unpack_from('<i',p,8)[0]
   if not 6000<=j<8000:continue
   key=f'a{s:03d}_{i:06d}'
   candidates=[v for v in rows['BehaviorParam_PC'] if v//100000000==j//1000 and v%1000==j%1000]
   for v in candidates:
    for z in skillrows(v):
     rec=z+[clock(a)+1,j]
     arr=b['dlcEvents'].setdefault(key,[])
     if rec not in arr:arr.append(rec)
b['cycles']={}
for k,x in b['items'].items():
 if not items[k].get('spell'):continue
 ids0={int(i) for i in x.get('effects',{})}
 for i in list(ids0):
  a=get('SpEffectParam',i);ids0.add(a.get('atkOccurrenceSpEffectId',-1))
 for i in ids0:
  if i<=0:continue
  a=get('SpEffectParam',i)
  sec,interval,pt,rate=vals(a,'effectEndurance motionInterval changeHpPoint changeHpRate')
  if sec<=0 or interval<=0 or not (pt or rate):continue
  kind='恢复' if pt<0 and rate<=0 else '持续扣血' if i in [1621000,1623000,1625000,1624010,1626001,6850,1650000] else '腐败触发后' if a.get('diseaseAttackPower',0)>0 else '中毒触发后' if a.get('poizonAttackPower',0)>0 else ''
  if not kind or i==475:continue
  rec=[kind,sec,interval,abs(pt),abs(rate),i]
  if not any(z[:5]==rec[:5] for z in b['cycles'].get(k,[])):b['cycles'].setdefault(k,[]).append(rec)
print('skills',len(b['skills']),sum(bool(v[2]) for v in b['skills'].values()),'dlc',len(b['dlcEvents']),'cycles',[(items[k]['n'],v[0][0]) for k,v in b['cycles'].items()])
print('examples',[(k,b['items'][k]['skillId'],len(b['skills'].get(b['items'][k]['skillId'],[0,0,[]])[2])) for k in ['W3180000','J10000','W9060000']])
b['costs']={z[0]:get('BehaviorParam_PC',z[0])['stamina'] for v in b['skills'].values() for z in v[2]}
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')

