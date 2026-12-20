exec(open('build24.py',encoding='utf-8-sig').read().split('vers=sorted')[0].replace("exec(open('release24.py',encoding='utf-8-sig').read())","exec(open('release24.py',encoding='utf-8-sig').read().split('aliases=')[0])"))
import hashlib
diffs=sorted((d/'diffs25').glob('*.json'),reverse=True)
refs={Path(o['path']).name:o['sha'] for o in loadjson('smith')['tree'] if 'ER/Upgrader Diffs/' in o['path']}
vers=dict(zip(loadjson('vlist'),'10320064 10410090 10501000 10601000 10701000 10811000 10911000 11001000 11201000 11240023 11310027 11410033 11611000 11711000'.split()))
raw=tab('24历版差异归因')
A='AtkParam_Pc';M='Magic';S='SpEffectParam'
keys={(A,int(r[2]),r[4]) for r in raw}
spells=[r for r in tab('24网站差异归因') if '字段冲突' in r[-1]]
keys.update((M,int(r[0][1:]),f) for r in spells for f in ['mp','stamina','stamina_charge'])
keys.update((A,i,k) for i in [6400382,6402382,300000885,300200826,30300864,30300871,600000201,600000203,600000753] for k in ['atkPhysCorrection','atkSuperArmorCorrection','atkPhys','overwriteAttackElementCorrectId','isAddBaseAtk','hitSourceType'])
keys.update((S,i,'effectEndurance') for i in range(511060,511100) if i in rows[S])
W='EquipParamWeapon';H='BehaviorParam_PC';R='ReinforceParamWeapon'
keys.update((W,i,k) for i in [64500000,64520000,64530000,22000000,12520000] for k in ['behaviorVariationId','saWeaponDamage'])
keys.update((H,i,'refId') for i in [106400382,106402382,300000885])
keys.update((R,i,'baseAtkRate') for i in range(8600,8626))
keys.update((S,i,k) for i in range(511070,511082) for k in ['behaviorId','replaceSpEffectId','cycleOccurrenceSpEffectId'])
state={k:val(rows,*k) for k in keys if k[2] in get(*k[:2])}
assert keys==set(state),keys-set(state)
history={'11730034':state};traces=[];verify=[]
idx=collections.defaultdict(set)
for k in state:idx[k[:2]].add(k[2])
for file in diffs:
 data=file.read_bytes()
 assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==refs[file.name]
 t=json.loads(data);x,y=str(t['FromVersion']),str(t['ToVersion']);assert y==next(reversed(history))
 state=state.copy()
 for p in t['Params']:
  k=p['Name']
  if k not in [A,M,S,W,H,R]:continue
  for group in ['AddedRows','RemovedRows','ChangedRows']:
   for row0 in p.get(group,[]):
    i=row0.get('ID',0)
    if (k,i) not in idx or row0.get('Index',0):continue
    for f in idx[k,i]:
     q=k,i,f
     if group=='AddedRows':state[q]=None
     elif f in row0.get('Fields',{}):state[q]=round(float(row0['Fields'][f]),5)
     elif group=='RemovedRows':state[q]=None
 history[x]=state
 if x in old:
  mismatches=[];checks=0
  for key,n in state.items():
   if key[0] not in old[x]:continue
   orig=val(old[x],*key)
   if orig==None:continue
   checks+=1
   if n==None or abs(n-orig)>.00051:mismatches.append((key,n,orig))
  print(x,checks,len(mismatches),mismatches[:2])
  verify.append([x,checks,len(mismatches)])
report('25逆推交叉核验','内部版本 可比字段 不符'.split(),verify)
def changes(q):
 path=[]
 for v in sorted(history):
  n=history[v][q]
  if not path or n!=path[-1][1]:path.append((v,n))
 return ' → '.join(v+'='+str(n) for v,n in path if n!=None)
out=[]
for row0 in raw:
 v,c,i,en,f,x,y=row0[:7];key=A,int(i),f
 z=vers[v];n=history[z][key]
 verdict='显示精度' if eq(float(x),float(y)) else '同版规则支持版本变化' if eq(n,x) else '其他版本吻合' if any(eq(h[key],x) for h in history.values()) else '同版不符且全链未见'
 if verdict=='其他版本吻合' and v=='1.12' and eq(history['11210015'][key],x):verdict='1.12系列后续规则吻合'
 if verdict=='同版规则支持版本变化' and float(n)!=float(x):verdict='旧值吻合含显示精度差'
 out.append([v,z,c,i,en,f,x,n,y,changes(key),row0[-1],verdict])
head='表版本 对照内部版 分类 攻击ID 名称 字段 表值 对照规则值 本机值 历次变化 上次结论 核验结果'
save('25全部历史核对',head,out)
save('25追查5592条',head,[r for r in out if '待证' in r[-2]])
print(collections.Counter((r[0],r[-1]) for r in out if '待证' in r[-2] and '同版规则' not in r[-1]))
for r in spells:
 i=int(r[0][1:]);print(r[1],changes((M,i,'stamina')),changes((M,i,'mp')))
for i in (6400382,6402382):print(i,changes((A,i,'atkPhysCorrection')),changes((A,i,'atkSuperArmorCorrection')))

