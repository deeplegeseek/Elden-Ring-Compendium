exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
import hashlib,zipfile,csv
h=Path('history')
b=json.loads((h/'base31/site/battle.json').read_bytes())
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['localRules']['sha256']
tdef=paramdef.load(h/'smith31.xml')
T={r.id:tdef.as_dict(r.data) for r in params['ToughnessParam'].rows}
for r in params['ToughnessParam'].rows:
 v=T[r.id];assert struct.unpack_from('<fHBBifff',r.data)[:2]==(v['correctionRate'],v['minToughness'])
 assert struct.unpack_from('<fff',r.data,12)==tuple(v[k]for k in ['proCorrectionRate','pvpToughnessDamageRate','pvpHpDamageRate'])
sheet=list(csv.reader((h/'iwp31.csv').open(encoding='utf-8-sig')))
ref={r[0]:dict(zip(sheet[0][1:],r[1:])) for r in sheet[1:14]}
frames=json.loads((h/'frame.json').read_bytes());assert frames['game']['version']=='1.17.3'
names={c['id']:c['weapons'] for c in frames['classes']}
ext=collections.defaultdict(list)
for r in frames['moves']:ext[r['id']].append(r)
anims=set(b['dlcEvents'])
for m in b['moves']:
 for hand in ['1h','2h']:
  anims.update(r[6][0]for r in m[hand])
history={}
with zipfile.ZipFile(h/'tae114.zip') as src:
 for path in src.namelist():
  match=re.search(r'/a(\d+)\.json$',path)
  if not match:continue
  sec=int(match[1])
  if not any(a.startswith(f'a{sec:03d}_')for a in anims):continue
  for rec in json.loads(src.read(path)).values():
   key=f"a{sec:03d}_{rec['ID']:06d}"
   if key not in anims:continue
   history[key]=[(v['Parameters'].get('ToughnessParamID'),v['Parameters'].get('ToughnessType'),v['StartTime'],v['EndTime']) for v in rec['Events']if v['TypeName']=='InvokeDS3Poise']
info={}
for key in sorted(anims):
 sec,i=map(int,key[1:].split('_'))
 events=ev(sec,i)
 clock=frame_clock(events);data=[]
 for t,s,e,p in events:
  if t!=795:continue
  id,typ,source,_,ratio=struct.unpack_from('<BBBBf',p)
  match=any(a==id and u==typ and abs(start-s)<1e-5 and abs(end-e)<1e-5 for a,u,start,end in history.get(key,[]))
  data.append([clock(s)+1,clock(e),id,typ,source,round(ratio,5),T.get(id,{}).get('correctionRate'),match])
 if data:info[key]=data
b['poise31']=info
def reference(x,en,h,n):
 cls=x.get('class','')
 group=en if en in ['Mace','Giant-Crusher',"Ghiza's Wheel",'Longhaft Axe'] else ('Other 'if cls in ('Colossal Weapon','Greataxe','Hammer')else '')+cls+'s'
 field=re.sub(r'^(R1|R2|Charged R2) [0-9]+$',r'\1',n).replace('Rolling R1','Roll/Crouch R1').replace('Jumping','Jump')
 raw=ref.get(group,{}).get(h.upper()+' '+field,'')
 return float(raw)if raw and raw!='-'else raw
records=[];counts=collections.Counter()
for k,x in b['items'].items():
 if x.get('mv') is None:continue
 w=get('EquipParamWeapon',int(k[1:]));base=round(1000*w['toughnessCorrectRate'],4)
 o=items[k];x['innate31']=base
 for side in ['1h','2h']:
  for z in b['moves'][x['mv']][side]:
   key=z[6][0];aa=info.get(key,[]);n=z[0];v=reference(x,o['en'],side,n)
   if not aa and not isinstance(v,float):continue
   windows=sorted([r[:2]for r in aa])
   linked=any(r['armor']==windows and norm(o['en'])in {norm(names[r['class']][i])for i in r['weapons']}for r in ext[key] if r['class'] in names)
   y=None
   if len(aa)==1 and aa[0][3:6]==[1,0,1.0] and aa[0][6]!=None and w['isValidTough_ProtSADmg']==1:y=round(base*aa[0][6],3)
   older=bool(aa) and all(z[-1] for z in aa) and len(history.get(key,[]))==len(aa)
   code='noEvent' if not aa else 'branch' if y is None else 'noRef' if not isinstance(v,float) else 'conflict' if abs(v-y)>.0001 else 'frames' if not linked else 'legacy' if not older else 'match'
   counts[code]+=1
   x.setdefault('poise31',{})[side+' '+n]=[code,y,v,linked,older]
   records.append([k,o['n'],side,n,key,base,','.join(str(z[2])for z in aa),str(windows),y,v,linked,older,dict(match='多源参数一致',noEvent='未找到795',branch='分支待核',noRef='表格未覆盖或无数值',conflict='表值不同',frames='帧或武器映射待核',legacy='旧版事件未对齐')[code]])
print(len(history),len(info),len(records),counts)
for key in ('W3000000','W4000000','W9000000'):
 print(key,list(b['items'][key].get('poise31',{}).items())[:3])
assert counts['match']>0
with Path('../2.9_出手韧性.tsv').open('w',encoding='utf-8-sig',newline='')as f:
 csv.writer(f,delimiter='\t').writerows([['装备','名称','握持','动作','动画','武器系数×1000','795规则','窗口帧','本机候选增量','社区参考','帧表与武器匹配','1.14事件吻合','结论']]+records)
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')

