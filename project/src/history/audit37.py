"""From the source root, use local game parser environment."""
exec(open('data32.py',encoding='utf-8-sig').read().split('po=b')[0])
b=json.loads(Path('site/battle.json').read_bytes())
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
assert all(get('BehaviorParam_PC',int(i))['stamina']==v for i,v in b['costs'].items())
assert all(get('AtkParam_Pc',int(i))['statusAilmentAtkPowerCorrectRate_byPoint']==v for i,v in b['point36'].items())
with open('../3.5_异常补正动作明细.csv','w',encoding='utf-8-sig',newline='') as f,open('../3.5_同编号异帧窗.csv','w',encoding='utf-8-sig',newline='') as g:
 a=csv.writer(f);c=csv.writer(g)
 a.writerow(['动作组','持握','动作','动画','段','攻击ID','常规','byPoint','byPoint非100'])
 c.writerow(['动作组','持握','动作','动画','同编号及起止帧','试算点数'])
 for i,group in enumerate(b['moves']):
  for h in ('1h','2h'):
   for m in group[h]:
    anim,rows=m[6][:2];ids=collections.Counter(z[0] for z in rows)
    if len(ids)<len(rows):c.writerow([i,h,m[0],anim,' / '.join(f'{z[0]} [{z[5]}-{z[6]}]' for z in rows if ids[z[0]]>1),sum(v or 0 for v in m[-2])])
    if not any(b['point36'][str(z[0])]!=100 for z in rows):continue
    for j,z in enumerate(rows):
     x=b['point36'][str(z[0])]
     assert get('AtkParam_Pc',z[0])['statusAilmentAtkPowerCorrectRate']==m[-1][j]
     a.writerow([i,h,m[0],anim,j+1,z[0],m[-1][j],x,'是' if x!=100 else '否'])
with open('../3.5_架势未自动恢复.csv','w',encoding='utf-8-sig',newline='') as f:
 a=csv.writer(f);a.writerow(['编号','名称','地区','架势','延迟','速率字段','排除原因'])
 for e in b['enemies']:
  if not e['auto34']:
   rate=e['mechanics33'][0]
   a.writerow([e['id'],e['z'],e['place30'],e['poise'],e['delay'],rate,{0:'零速率',99:'特殊值'}.get(rate,'延迟或阈值不足')])
print('Local data verified')
