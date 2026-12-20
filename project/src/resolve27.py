exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
found,errors=loadjson('maps27');assert not errors
out=[]
for c,n,zh,en,place,ys,xs,_,count in tt:
 i=int(n);y=ast.literal_eval(ys);x=ast.literal_eval(xs)
 paths=[(m,init) for m,name,id,init in found if id==i];exact=[];maybe=[]
 a=get('NpcParam',i)
 for j in range(32):
  sp=a['spEffectID'+str(j)]
  if sp<1 or sp not in rows['SpEffectParam']:continue
  v=calc([rates('NpcParam',i),rates('SpEffectParam',sp)])
  if matches(v,y):exact.append(('特殊效果',sp,v))
 for init in sorted(set(k for _,k in paths)):
  if init not in rows['CharaInitParam']:continue
  v=ar(init) or [0]*8
  (exact if matches(v,y) else maybe).append(('防具',str(init)+' '+str(armor(init)),v))
 result='已复现' if exact else '待核'
 out.append([result,n,zh,en,place,ys,xs,paths,exact,maybe])
print(collections.Counter(r[0] for r in out))
for r in [r for r in out if r[0]=='待核'][:14]:print(r[1],r[2],r[5][:16],str(r[-1])[:85])
report('复核27敌人','状态 NPC 中文 名称 地区 社区 本机基础 地图与初始配置 命中证据 其他配置'.split(),out)
