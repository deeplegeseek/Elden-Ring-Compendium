exec(open('release31.py',encoding='utf-8-sig').read().split('tdef=')[0])
import csv,math,collections,struct,datetime
root=Path('history/base32/site')
b=json.loads((root/'battle.json').read_bytes())
d=json.loads((root/'data.json').read_bytes())
assert get('CharaInitParam',3009)['equip_Wep_Right']==11010000
po=b['poise31']
records=[]
for k,x in b['items'].items():
 if x.get('mv') is None:continue
 flag=x['flag32']=get('EquipParamWeapon',int(k[1:]))['isValidTough_ProtSADmg']
 for side in ['1h','2h']:
  for m in b['moves'][x['mv']][side]:
   key=side+' '+m[0];a=m[6][0];v=x.get('poise31',{}).get(key)
   if not v:continue
   code,y,ref,link,old=v;aa=po.get(a,[])
   if code=='branch':
    assert flag==0 and len(aa)==1 and aa[0][3:6]==[1,0,1] and aa[0][6]!=None
   p=round(x['innate31']*aa[0][6],3) if aa and aa[0][6]!=None else None
   records.append([k,d['items'][k]['n'],key,a,flag,p,ref,code,link,old])
assert len(records)==2883
def report(name,data):
 with Path('../3.0_'+name+'.csv').open('w',encoding='utf-8-sig',newline='')as f:csv.writer(f).writerows(data)
report('出手韧性',[['编号','名称','动作','动画','isValidTough_ProtSADmg','仅参数乘积','社区参考','核对状态','帧表匹配','旧版吻合']]+records)
def f32(n):return struct.unpack('f',struct.pack('f',n))[0]
def graph(i,v):
 g=list(get('CalcCorrectGraph',i).values())[:15]
 for j in range(4):
  if v<=g[j+1]:
   x=max(0,(v-g[j])/(g[j+1]-g[j]));p=g[10+j]
   return g[5+j]+(x**p if p>0 else 1-(1-x)**(-p))*(g[6+j]-g[5+j])
r=[]
for e in b['enemies']:
 i=int(e['id']);v=get('NpcParam',i)
 effects=[j for j in [v['spEffectID'+str(a)] for a in range(32)] if j in rows['SpEffectParam']]
 rates=[(j,get('SpEffectParam',j)['maxHpRate']) for j in effects if get('SpEffectParam',j)['maxHpRate']!=1]
 x=int(graph(100,get('CharaInitParam',e['chara'])['baseVit'])) if e.get('hp29') else v['hp']
 y=int(f32(x*math.prod(v for _,v in rates)))
 assert y==e['hp'],(i,y,e['hp'])
 status='chara' if e.get('hp29') else 'match' if y==e['hp'] and y>0 else 'pending'
 e['source32']=[status,x,rates,y]
 r.append([i,e['z'],e['hp'],status,x,rates,y,e.get('hp29','')])
 if status=='pending':print(r[-1])
print(collections.Counter(a[3]for a in r))
report('敌人生命',[['编号','名称','一周目记录','状态','实体基础或曲线100','效果与系数','单精度截断后','人物类依据']]+r)
for obj,name in [(b,'battle'),(d,'data')]:
 obj['meta']={'appVersion':'3.0.0','schemaVersion':32,'gameVersion':'1.17.3','sha256':b['localRules']['sha256'],'generated':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 Path('site/'+name+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
