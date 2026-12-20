from contextlib import ExitStack
exec(open('data32.py',encoding='utf-8-sig').read().split('po=b')[0])
b=json.loads(Path('site/battle.json').read_bytes())
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
assert all(get('BehaviorParam_PC',int(i))['stamina']==v for i,v in b['costs'].items())
r={}
for key,v in b['point36'].items():
 i=int(key);x=get('AtkParam_Pc',i)
 assert x['statusAilmentAtkPowerCorrectRate_byPoint']==v
 r[i]=(x['statusAilmentAtkPowerCorrectRate'],v)
with ExitStack() as files:
 def table(name,header):
  w=csv.writer(files.enter_context(open('../3.6_'+name+'.csv','w',encoding='utf-8-sig',newline='')))
  w.writerow(header);return w
 header=['动作组','持握','动作','动画','段','攻击ID','常规%','byPoint%','byPoint非100','两列不同','替代增减百分点']
 a=table('byPoint非100动作明细',header)
 c=table('两列不同攻击段',header)
 t=table('补正差异编号',['攻击ID','常规%','byPoint%','byPoint非100','替代增减百分点','引用段数'])
 cnt=collections.Counter();moves=0;affected=0
 for i,g in enumerate(b['moves']):
  for h in ('1h','2h'):
   for m in g[h]:
    anim,rows=m[6][:2];abnormal=any(r[z[0]][1]!=100 for z in rows)
    moves+=abnormal;affected+=any(r[z[0]][0]!=r[z[0]][1]for z in rows)
    for j,z in enumerate(rows):
     k=z[0];x,y=r[k];assert m[-1][j]==x
     row=[i,h,m[0],anim,j+1,k,x,y,'是' if y!=100 else '否','是' if x!=y else '否',y-x]
     if abnormal:a.writerow(row)
     if x!=y:c.writerow(row);cnt[k]+=1
 for k in sorted(cnt):
  x,y=r[k];t.writerow([k,x,y,'是' if y!=100 else '否',y-x,cnt[k]])
 assert (moves,affected,len(cnt),sum(cnt.values()))==(439,639,520,1263)
 print('Matched',moves,affected,len(cnt),sum(cnt.values()))
 print('ID differences with byPoint !=100',[(k,r[k]) for k in cnt if r[k][1]!=100])
 print('Stamina',collections.Counter('无行为' if not g[2] else '同耗' if len({b['costs'][str(z[0])]for z in g[2]})==1 else '异耗' for g in b['skills'].values()))
