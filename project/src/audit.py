from bs4 import BeautifulSoup
from pathlib import Path
import re,json,collections,unicodedata,csv
def read(f):return json.loads(Path(f).read_text('utf8'))
def norm(s):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
def wiki(n):
 t=BeautifulSoup(Path('cache/'+n+'.html').read_text('utf8'),'html.parser')
 return [[c.get_text(' ',strip=True) for c in r.select('td,th')] for r in max(t.select('table'),key=lambda x:len(x.select('tr'))).select('tr')[1:]]
d=read('cache/local.json')
db=read('site/data.json');items=db['items'];reg=db['reg']
r=collections.Counter();report=[]
for f,types in [('Weapons_Comparison_Tables',['武器']),('Spells',['魔法','祷告']),('Talisman',['护符']),('Crystal_Tears',['灵药'])]:
 idx={norm(o['en']):i for i,o in items.items() if o['t'] in types}
 for row in wiki(f):
  if len(row)<3:continue
  k=idx.get(norm(row[0].replace(' (Incantation)','').replace('Aspect of the Crucible','Aspects of the Crucible').replace('Gurrang','Gurranq')))
  if not k:report.append([f,row[0],'未唯一匹配','','']);continue
  x=d['items'].setdefault(k,{});o=items[k];text='';flag='';base=[]
  if f.startswith('Weapons'):
   w=next(w for w in reg['weapons'] if w['key']==o['w'])
   t=reg['reinforceTypes'][str(w['reinforceTypeId'])][-1]
   base=[int(dict(w['attack']).get(j,0)*t['attack'][str(j)]+.0001) for j in range(5)]
   web=[int(v) if v.isdigit() else 0 for v in row[2:7]]
   text='满强化基础攻击';x['class']=row[1]
  elif f=='Spells' and o.get('spell'):
   base=o['spell'];web=[int(row[j]) if row[j].isdigit() else row[j] for j in [5,6,7,3,8,4]]
   if isinstance(web[3],str) and re.match(r'^\d+\s*\(',web[3]):
    x['fpText']=web[3];web[3]=int(re.match(r'^\d+',web[3])[0])
   text='智 / 信 / 感 / FP / 精力 / 格';x['school']=row[9]
  elif f=='Talisman':
   base=[o['weight']];web=[float(row[2]) if re.fullmatch('[0-9.]+',row[2]) else row[2]];text='重量'
  elif f=='Crystal_Tears':
   base=[o.get('effect',{}).get('effectEndurance','—')];web=[row[3]];text='时长（秒）'
  else:continue
  flag='一致' if all(str(a)==str(b) or str(a).endswith('.0') and str(a)[:-2]==str(b) for a,b in zip(base,web)) else '需复核'
  r[f+' '+flag]+=1
  x['wiki']=[f,text,web,flag]
  report.append([f,row[0],flag,str(base),str(web)])
print(r)
with open('../Fextralife核对.tsv','w',encoding='utf-8-sig',newline='') as fp:csv.writer(fp,delimiter='\t').writerows([['来源表','名称','状态','本地','网站']]+report)
special={'Claymore':'重击及双手翻滚、蹲下攻击为刺击','Zweihander':'重击有独特突刺','Carian Knight’s Sword':'重击挥出前带防御判定，蓄力可延长防御','Guardian’s Swordspear':'与罗蕾塔的战镰共享特殊轻击，重击沿用常规戟动作','Cross-Naginata':'轻击连段包含刺击和斩击','Knight’s Greatsword':'双手轻击使用特殊连段','Banished Knight’s Greatsword':'双手轻击使用特殊连段','Rogier’s Rapier':'重击快速连续突刺两次','Godslayer’s Greatsword':'具有区别于常规特大剑的轻击连段'}
special={norm(k):v for k,v in special.items()}
groups=collections.defaultdict(list)
for i,x in d['items'].items():
 if 'typ' in x:
  groups[x['typ']].append(x)
  if norm(items[i]['en']) in special:x['special']=special[norm(items[i]['en'])]
for g in groups.values():
 for x in g:
  x['diff']=[]
  if x['mv']==None:continue
  for side in ['1h','2h']:
   def sig(obj):return [(a[0],a[1],a[2]) for a in d['moves'][obj['mv']].get(side,[])]
   pool=[sig(o) for o in g if o['mv']!=None]
   if len(pool)<3:continue
   common=max(pool,key=pool.count)
   if pool.count(common)<2:continue
   x['diff']+=[side+' '+t[0] for t in sig(x) if t not in common]
d['bless']=[1,1.1,1.2,1.25,1.3,1.35,1.42,1.5,1.55,1.6,1.65,1.75,1.85,1.87,1.9,1.92,1.95,1.97,2,2.02,2.05]
print('special',sum(bool(x.get('special')) for x in d['items'].values()),'diff',sum(bool(x.get('diff')) for x in d['items'].values()))
Path('site/battle.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')

