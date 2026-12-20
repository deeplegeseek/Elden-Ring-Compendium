exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
import hashlib,copy,functools,shutil
from erlib import regulation
p=game/'regulation.bin'
assert regulation.load(str(p))[24:32]==b'11730034'
d=Path('history')
if not (d/'baseline.json').exists():shutil.copy('site/battle.json',d/'baseline.json')
if not (d/'origdata.json').exists():shutil.copy('site/data.json',d/'origdata.json')
db=json.loads((d/'origdata.json').read_bytes());items=db['items']
b=json.loads((d/'baseline.json').read_bytes())
f=json.loads((d/'frame.json').read_bytes())
classes={x['id']:x['weapons'] for x in f['classes']}
events={x['class']:x['moves'] for x in (json.loads(t.read_bytes()) for t in (d/'moves').glob('*.json'))}
by={}
for m in f['moves']:
 for i in m.get('weapons',[]):
  n=norm(classes[m['class']][i])
  by.setdefault((n,m['name'].removesuffix(' Release')),[]).append(m)
get=functools.lru_cache(None)(row)
labels=['R1 1','R2 1','Charged R2 1','Jumping R1','Jumping R2','Guard Counter']
def resolve(w,h):
 j=h['judge'];v=w['behaviorVariationId']
 bh=get('BehaviorParam_PC',100000000+v*1000+j) or get('BehaviorParam_PC',100000000+v//100*100000+j)
 if j>=1000:bh=get('BehaviorParam_PC',300405000+j-3000) if radahn and 3925<=j<4000 else {}
 if not bh or bh['refType'] not in (0,1):return
 aid=bh['refId'] if bh['refType']==0 else get('Bullet',bh['refId']).get('atkId_Bullet')
 a=get('AtkParam_Pc',aid)
 if not a:return
 t=a['atkAttribute'];t={253:w['atkAttribute'],252:w['atkAttribute2']}.get(t,t)
 mv=vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection')
 sa=round(w['saWeaponDamage']*a['atkSuperArmorCorrection']/100+a['atkSuperArmor'],4)
 return [aid,mv,sa,{0:'slash',1:'strike',2:'pierce',3:'standard'}.get(t),j,h['start'],h['end'],a['atkSuperArmor'],vals(a,'atkPhys atkMag atkFire atkThun atkDark')]
cnt=collections.Counter();out=[];new=[];miss=collections.defaultdict(set)
for k,x in b['items'].items():
 if x.get('mv') is None:continue
 o=items[k];w=row('EquipParamWeapon',int(k[1:]));n=norm(o['en'])
 moves=copy.deepcopy(b['moves'][x['mv']]);x['mv']=len(new);new.append(moves)
 for g in ['1h','2h']:
  for u in moves.get(g,[]):
   name=g+' '+u[0];ms=by.get((n,name),[])
   def skip(r):
    cnt[r]+=1;miss[r].add((o['en'],name));out.append([o['n'],o['en'],name,r])
   radahn=o['en'] in ['Starscourge Greatsword','Greatsword of Radahn (Lord)','Greatsword of Radahn (Light)']
   def fallback():
    import itertools
    start={'R2 1':100,'Charged R2 1':105,'R2 2':110,'Charged R2 2':115,'Running R1':120,'Running R2':125,'Rolling R1':130,'Backstep R1':140,'Jumping R1':150,'Jumping R2':160,'Guard Counter':180}.get(u[0])
    if u[0].startswith('R1 '):start=(int(u[0][-1])-1)*10
    if start is None:return []
    start+=200 if g=='2h' else 0
    judges=range(start,start+(5 if 100<=start%200<130 else 10))
    if 'Perfume Bottle' in o['en']:judges={305:[920,930],315:[940,950],325:[960,965,961,966]}.get(start,judges)
    if o['en']=='Smithscript Dagger' and start==360:judges=[363,360]
    if o['en']=='Smithscript Cirque':judges={180:[180],315:[315,318]}.get(start,judges)
    pool=[resolve(w,dict(judge=j,start=None,end=None)) for j in judges]
    fits=[z for z in itertools.combinations([s for s in pool if s and s[3] and not any(s[-1])],len(u[1])) if [s[1][0] for s in z]==u[1]]
    if len({str([s[1:4] for s in z]) for z in fits})==1:return list(fits[0])
    return []
   if not ms:ms=[{'id':'','class':''}]
   m=ms[0];hs=events[m['class']][m['id']]['hits'] if m['id'] else []
   ss=[resolve(w,h) for h in sorted(hs,key=lambda h:h['start']) if h['judge']<1000 or radahn]
   ss=[s for s in ss if not s or any(s[1]) or any(s[-1])]
   inferred=not ss or not all(ss)
   if inferred:ss=fallback()
   if not ss:skip('行为未对应');continue
   if any(not s[3] for s in ss):skip('属性未知');continue
   note='本机参数'
   if len(ss)>len(u[1]) and o['en'] in ['Dryleaf Arts',"Dane's Footwork"] and name in ('2h R1 3','2h R1 5'):
    ss=list({s[5]:s for s in ss}.values());note='同帧等值判定合并'
   if len(ss)>len(u[1]) and o['en']=="Rellana's Twin Blades" and u[0]=='Running R2':
    ss=[s for s in ss if s[4] in [125,126]];note='候选 · 按两段主判定，次段另有普通属性判定';cnt['分支']+=1
   if len(ss)>len(u[1]):
    if any(s[0] in (6700998,6700999) for s in ss):ss=[s for s in ss if s[0] not in (6700998,6700999)];note='排除默认判定'
    import itertools
    fits=[z for z in itertools.combinations(ss,len(u[1])) if [s[1][0] for s in z]==u[1]]
    if len({str([s[1:4] for s in z]) for z in fits})==1:
     ss=list(fits[0]);note='多判定按原段数匹配'
   if len(ss)!=len(u[1]):
    if len(u[1])==1 and len(set(str(s[1:4]) for s in ss))==1:ss=ss[:1];note='重复判定取一次'
    else:
     ss=fallback();inferred=True
     if not ss:skip('段数');continue
   if any(any(s[-1]) for s in ss):skip('固定');continue
   if any(s[-2] for s in ss):cnt['add']+=1
   if [s[1][0] for s in ss]!=u[1]:cnt['diff']+=1;miss['diff'].add((o['en'],name,str(u[1]),str([s[1][0] for s in ss])))
   if ss[0][3]!=u[2]:cnt['type']+=1
   cnt['OK']+=1
   if u[0] in labels:
    if not o.get('pose'):o['pose']=['']*12
    i=labels.index(u[0])+(6 if g=='2h' else 0);old=o['pose'][i];val=round(sum(s[2] for s in ss),4)
    if str(old)!=f'{val:g}':cnt['stance']+=1;miss['stance'].add((o['en'],name,str(old),val))

    o['pose'][i]=f'{val:g}'
   if not inferred and not radahn and '候选' not in note and any((s[4]<200)!=(g=='1h') and s[4]<400 for s in ss):
    note='候选 · 动画复用另一握持的判定，实际分支待核';cnt['分支']+=1
   if inferred:
    note='本机候选 · 按动作编号与旧倍率推定，未核实动画';cnt['推定']+=1
   elif radahn and any(h['judge']>=3925 for h in hs):note+=' · 双剑专用行为'
   elif any(h['judge']>=1000 for h in hs):note+='，仅计近战'
   if any((get('BehaviorParam_PC',100000000+w['behaviorVariationId']*1000+s[4]) or {}).get('refType')==1 for s in ss):note+=' · 仅计所列投射物初击'
   u[1]=[s[1][0] for s in ss];u[2]=ss[0][3]
   u.append(['' if inferred else m['id'],[s[:7] for s in ss],note])
   if u[0]=='Jumping R2' and m['id']=='a058_031230':
    landing=by[(n,name+' Landing')][0]
    land=[resolve(w,h) for h in events[landing['class']][landing['id']]['hits'] if h['judge']<1000]
    assert len(land)==1 and land[0]
    z=land[0];moves[g].append(['Jumping R2 Landing',[z[1][0]],z[3],None,None,None])
   for s in ss:out.append([o['n'],o['en'],name,note,'' if inferred else m['id'],s[0],*s[1],s[2],s[3],*s[4:7]])
print(cnt)
b['moves']=new
b['localRules']={'version':'1.17.3','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'count':cnt['OK']-cnt['推定']-cnt['分支'],'inferred':cnt['推定']+cnt['分支']}
with open('../特殊动作逐段核验.tsv','w',encoding='utf-8-sig',newline='') as file:
 t=csv.writer(file,delimiter='\t');t.writerow('名称 英文 动作 核验 动画 攻击ID 物理% 魔力% 火% 雷% 圣% 削韧 物理类型 判定 起帧 末帧'.split());t.writerows(out)
lookup={o['w']:int(k[1:]) for k,o in items.items() if o.get('w')}
attrs=dict(zip('str dex int fai arc'.split(),'Strength Agility Magic Faith Luck'.split()))
chs='Physics Magic Fire Thunder Dark'.split()
changes=collections.Counter()
for v in db['reg']['weapons']:
 i=lookup[v['key']]+max(v['affinityId'],0)*100
 w=row('EquipParamWeapon',i)
 assert w['reinforceTypeId']==v['reinforceTypeId']
 for key,values in [('attack',{j:w['attackBase'+a] for j,a in enumerate(chs)}),('attributeScaling',{k:round(w['correct'+a]/100,6) for k,a in attrs.items()}),('requirements',{k:w['proper'+a] for k,a in attrs.items()})]:
  old=dict(v[key])
  if any(abs(old.get(k,0)-z)>1e-5 for k,z in values.items()):changes[key]+=1
  old.update({k:z for k,z in values.items() if z or k in old})
  v[key]=old if key=='requirements' else list(old.items())
for typ,levels in db['reg']['reinforceTypes'].items():
 for step,level in enumerate(levels):
  w=row('ReinforceParamWeapon',int(typ)+step)
  if not w:continue
  for key,values in [('attack',{str(j):round(w[a.lower()+'AtkRate'],5) for j,a in enumerate(chs)}),('attributeScaling',{k:round(w['correct'+a+'Rate'],5) for k,a in attrs.items()})]:
   if any(abs(level[key].get(k,1)-z)>1e-5 for k,z in values.items()):changes['lv'+key]+=1
   level[key].update(values)
print(changes)
def save(name,obj):Path(name).write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
save('history/resolved.json',b);save('site/data.json',db)

