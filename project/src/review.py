exec(open('localmotion.py',encoding='utf-8-sig').read().split('f=json.loads')[0])
import ast
b=json.loads((d/'resolved.json').read_bytes())
arc={}
for fname in sorted(d.glob('old*.bin')):
 version=regulation.load(str(fname))[24:32].decode()
 if version in arc:continue
 ps=param.load_params(str(fname))
 arc[version]={k:{r.id:r.data for r in ps[k].rows} for k in ['AtkParam_Pc','Magic','EquipParamWeapon','ReinforceParamWeapon','EquipParamAccessory','SpEffectParam','EquipParamGoods']}
arc=dict(sorted(arc.items()))
versions=['1.08.1','1.09','1.09.1','1.10','1.12.1']
assert list(arc)==['10811000','10901000','10911000','11001000','11210015']
notes={}
for n in json.loads((d/'steam.json').read_bytes())['appnews']['newsitems']:
 t=re.search(r'Version (1[.0-9]+)$',n['title'])
 if t:notes[t[1]]=('https://store.steampowered.com/news/app/1245620/view/'+str(n['gid']),[s.strip() for s in re.sub(r'\[.*?\]',' ',n['contents']).splitlines() if s.strip()])
notes['1.07.1']=('https://en.bandainamcoent.eu/elden-ring/news/elden-ring-patch-notes-1071',[])
notes['1.17.1']=('https://www.eldenring.jp/newsdetail/news_detail_260908_1.html',[])
notes['1.17.2']=('https://en.bandainamcoent.eu/elden-ring/news/elden-ring-patch-notes-version-1172',[])
fp={}
for v in ['1.03','1.07']:
 ls=notes[v][1]
 for i,s in enumerate(ls):
  if v=='1.07' and i>=190:break
  if 'FP' not in s or not re.search('reduced|decreased',s,re.I):continue
  group=ls[i-1] if v=='1.07' else s.split(':')[-1]
  for a in group.split('/'):fp.setdefault(norm(a),[]).append(v)
fp['aspectofthecruciblehorns']=['1.07']
fp['inescapablefrenzy']=['1.07','1.07.1']
oldcalc=[json.loads((d/('regulation-vanilla-v'+v+'.js')).read_bytes()) for v in ['1.12.3','1.13','1.14']]
def readval(store,k):
 i=int(k[1:]);key=k[0]
 def get(t,i,a):
  r=store[t].get(i)
  if not r or len(r)!=defs[t].row_size:return None
  return defs[t].get(r,a)
 if key=='A':
  a=get('EquipParamAccessory',i,'weight')
  return None if a==None else [round(a,2)]
 if key=='G':
  if 11000<=i<12000:
   j=get('EquipParamGoods',i,'refId_default')
   if i in (11016,11017):
    total=0;seen=set()
    while j and j>0 and j not in seen:
     seen.add(j);seconds=get('SpEffectParam',j,'effectEndurance')
     if seconds is None:return
     total+=seconds;j=get('SpEffectParam',j,'replaceSpEffectId')
    return [round(total,3)]
   s=get('SpEffectParam',j,'effectEndurance')
   return [round(s,3)] if s!=None else None
  r=[get('Magic',i,a) for a in 'requirementIntellect requirementFaith requirementLuck mp stamina slotLength'.split()]
  return r if None not in r else None
 if key=='W':
  typ=get('EquipParamWeapon',i,'reinforceTypeId')
  if typ is None:return
  w=next(x for x in db['reg']['weapons'] if x['key']==items[k]['w'])
  j=typ+len(db['reg']['reinforceTypes'][str(w['reinforceTypeId'])])-1
  a=[]
  for z in 'Physics Magic Fire Thunder Dark'.split():
   rate=get('ReinforceParamWeapon',j,z.lower()+'AtkRate')
   if rate is None:return
   a.append(int(round(rate,5)*get('EquipParamWeapon',i,'attackBase'+z)+.0001))
  return a
def calc(j,en):
 for x in j['weapons']:
  if x['name']==en:
   lv=j['reinforceTypes'][str(x['reinforceTypeId'])][-1]
   return [int(dict(x['attack']).get(i,0)*lv['attack'].get(str(i),1)+.0001) for i in range(5)]
table=list(csv.reader(open('../Fextralife核对.tsv',encoding='utf-8-sig'),delimiter='\t'))
report=[];cnt=collections.Counter()
for src,en,status,lo,web in table[1:]:
 if status!='需复核':continue
 k=next(k for k,x in b['items'].items() if x.get('wiki',[0,0,0,0])[3]==status and items[k]['en']==en.replace('Aspect of','Aspects of'))
 x=b['items'][k];local=ast.literal_eval(lo);wiki=ast.literal_eval(web)
 hist=[readval(z,k) for z in arc.values()]+[calc(j,en) if k.startswith('W') else None for j in oldcalc]
 now=readval(rows,k)
 v=[];reason='未找到能对应此字段和幅度的公告，版本原因未证实'
 if src=='Spells':
  fields='智力 信仰 感应 FP 精力 记忆格'.split()
  if local[3]<wiki[3] and norm(en) in fp:
   v=fp[norm(en)];reason='公告下调 FP，方向相符，未证明网站数值属于该版前'
   if local[4]!=wiki[4]:reason+='。精力差单独待证'
 elif src=='Weapons_Comparison_Tables':
  fields='物理 魔力 火 雷 圣'.split()
  if 'Perfume Bottle' in en:v=['1.17'];reason='公告上调攻击力'
  if en=='Carian Sorcery Sword':v=['1.12.3','1.17'];reason='1.12.3 下调基础攻击，1.17 提及智力补正，后者不能单独解释物理基础值'
  if en=='Zamor Curved Sword':v=['1.12'];reason='公告提高伤害'
  if en=='Whip':reason='相差 1，未证实由版本或取整引起'
 elif src=='Talisman':fields=['重量']
 else:
  fields=['秒']
  if wiki==['N/A']:reason='双方均未提供常规时长，属于占位符差异'
  else:
   wiki=list(map(float,wiki))
   if 'Hidden' in en:v=['1.12'];reason='公告缩短时长，1.04.1 修复的早期异常另计'
   else:local=now;lo=str(now);reason='本机按效果链 511078 至 511081 合计 2.9 秒，网页为整数秒，未证实有版本变化'
 assert now==local or wiki==['N/A'],(k,en,now,local)
 diff='、'.join(f'{f} {a}→{z}' for f,a,z in zip(fields,wiki,local) if a!=z)
 match=[a for a,z in zip(versions+['1.12.3','1.13','1.14'],hist) if z==wiki]
 tag='口径相同' if wiki==['N/A'] else '旧值吻合' if match else '公告方向相符' if v else '版本未证实'
 cnt[tag]+=1
 if match:reason+='。网站值与 '+ '、'.join(match)+' 样本相同'
 if wiki==['N/A']:hist=[None]*8
 x['wiki'][3]=tag
 x['review']=[diff,reason,v]
 report.append([k,items[k]['n'],en,diff,tag,reason,','.join(v),lo,web,*[str(a) if a!=None else '' for a in hist]])
print(cnt)
for a in report:
 if a[0].startswith('W') or 'Hidden' in a[2]:print(a[2],a[4],a[9],a[13],a[16])
with open('../版本差异逐项核对.tsv','w',encoding='utf-8-sig',newline='') as file:
 t=csv.writer(file,delimiter='\t');t.writerow(['编号','名称','英文','网站→本机','结论','依据','相关公告','本机','网站',*versions,'1.12.3','1.13','1.14']);t.writerows(report)
b['patches']={v:t[0] for v,t in notes.items()}
db=json.loads(Path('site/data.json').read_bytes())
for key in ['G11016','G11017']:db['items'][key]['effect']={'effectEndurance':readval(rows,key)[0]}
Path('site/data.json').write_text(json.dumps(db,ensure_ascii=False,separators=(',',':')),'utf8')
jsonframes=[dict(id=t['id'],names=set(map(norm,t['weapons']))) for t in json.loads((d/'frame.json').read_bytes())['classes']]
groups=collections.defaultdict(list)
for k,x in b['items'].items():
 if x.get('mv')==None:continue
 x['diff']=[];x['animDiff']=[]
 for g in ('1h','2h'):
  for u in b['moves'][x['mv']][g]:
   anim,ss,note=u[6]
   family=next((a['id'] for a in jsonframes if norm(items[k]['en']) in a['names']),x.get('class') or x['typ'])
   groups[family,g,u[0]].append((k,tuple((tuple(s[1]),s[3]) for s in ss),anim))
for (family,g,name),seq in groups.items():
 for index,field in [(1,'diff'),(2,'animDiff')]:
  c=collections.Counter(t[index] for t in seq if t[index])
  if len(c)<2:continue
  common,n=c.most_common(1)[0]
  if n*2<=sum(c.values()):continue
  for t in seq:
   if t[index] and t[index]!=common:b['items'][t[0]][field].append(g+' '+name)
print('diff',sum(bool(x.get('diff')) for x in b['items'].values()),'anim',sum(bool(x.get('animDiff')) for x in b['items'].values()))
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')

orig=json.loads((d/'baseline.json').read_bytes())
od=json.loads((d/'origdata.json').read_bytes())['items']
with open('../动作差异与版本.tsv','w',encoding='utf-8-sig',newline='') as ff:
 t=csv.writer(ff,delimiter='\t')
 t.writerow(['名称','握持','动作','原倍率','本机倍率','原物理','当前物理','原削韧','当前削韧','判定说明','结论']+versions)
 for k,x in b['items'].items():
  if x.get('mv') is None:continue
  for g in ('1h','2h'):
   for prev,u in zip(orig['moves'][orig['items'][k]['mv']][g],b['moves'][x['mv']][g]):
    ss=u[6][1];sa=round(sum(s[2] for s in ss),4)
    labels=['R1 1','R2 1','Charged R2 1','Jumping R1','Jumping R2','Guard Counter']
    old=od[k]['pose'][labels.index(u[0])+(6 if g=='2h' else 0)] if u[0] in labels and od[k].get('pose') else ''
    if u[1]==prev[1] and all(s[3]==prev[2] for s in ss) and (not old or old==f'{sa:g}'):continue
    prior=[]
    for past in arc.values():
     w=past['EquipParamWeapon'].get(int(k[1:]));at=[past['AtkParam_Pc'].get(s[0]) for s in ss]
     if not w or len(w)!=defs['EquipParamWeapon'].row_size or any(not r or len(r)!=defs['AtkParam_Pc'].row_size for r in at):prior.append('');continue
     mvs=[defs['AtkParam_Pc'].get(r,'atkPhysCorrection') for r in at]
     stance=sum(defs['EquipParamWeapon'].get(w,'saWeaponDamage')*defs['AtkParam_Pc'].get(r,'atkSuperArmorCorrection')/100+defs['AtkParam_Pc'].get(r,'atkSuperArmor') for r in at)
     prior.append(f'{mvs} / {stance:g}')
    why='旧参数不足，未证实版本原因'
    if any(prior):why='同 ID 样本倍率与削韧一致' if all(v==f'{u[1]} / {sa:g}' for v in prior if v) else '历史同 ID 参数存在变化，未证实旧表来源'
    if prev[1]!=u[1] and sorted(prev[1])==sorted(u[1]):why='命中顺序差异'
    if u[6][0]=='a058_031230':why='落地与空中判定不同，已拆分'
    t.writerow([items[k]['n'],g,u[0],prev[1],u[1],prev[2],[s[3] for s in ss],old,sa,u[6][2],why,*prior])

