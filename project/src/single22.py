import csv,json,ast,re,bs4
from pathlib import Path
d=Path('history')
b=json.loads(Path('site/battle.json').read_bytes())
records=[]
for r in list(csv.reader(open('../版本差异逐项核对.tsv',encoding='utf-8-sig'),delimiter='\t'))[1:]:
 k,cn,en,diff=r[:4];base=ast.literal_eval(r[7]);urlkey={'G4410':'Zamor','A1021':'A1020','A1022':'A1020'}.get(k,k)
 soup=bs4.BeautifulSoup((d/('fx'+urlkey+'.html')).read_bytes(),'html.parser')
 url=soup.select_one('link[rel=canonical]')['href'];assert url.startswith('https://eldenring.wiki.fextralife.com/')
 text=soup.get_text(' ',strip=True)
 tests=[]
 def check(name,pat,index):
  a=re.search(pat,text,re.I)
  tests.append([name,float(a[1]) if a else None,base[index]])
 if k.startswith('W'):
  if k=='W33250000':check('物理',r'Power Phy (\d+)',0)
  else:
   a=[tr for tr in soup.select('tr') if re.match(r'(Std|Standard)\s*\+(10|25)',tr.get_text(' ',strip=True))][-1]
   nums=[i.get_text(' ',strip=True) for i in a.select('td')]
   for i,v in enumerate(base):
    if v:tests.append(['物魔火雷圣'[i],int(nums[i+(1 if k=='W2530000' and i else 0)]),v])
 elif k.startswith('A'):check('同页重量',r'Weight (\d+\.\d+)',0)
 elif k=='G11025':check('秒',r'consume FP for (\d+) seconds',0)
 elif k=='G11017':check('秒',r'delay of (\d+\.\d+) seconds',0)
 elif r[4]!='口径相同':
  if 'FP' in diff:check('FP',r'FP Cost\s*:?\s*(\d+)',3)
  if '精力' in diff:check('精力',r'Stamina Cost\s*:?\s*(\d+)',4)
 label='无常规时长' if not tests else '单页未完整列出' if any(t[1]==None for t in tests) else '单页仍有差异' if any(t[1]!=t[2] for t in tests) else '单页与本机一致'
 if k in ['A1021','A1022']:label='共享单页，未分等级'
 line='、'.join(f'{a} {v:g}' if v!=None else a+' 未提取' for a,v,_ in tests)
 x=b['items'][k]
 x['individual']=[url,label,line]
 records.append([k,cn,en,r[3],label,line,r[4],r[5],url])
 if label in ('单页仍有差异','单页未完整列出'):print(k,cn,line,base)
with open('../Fextralife单页复核.tsv','w',encoding='utf-8-sig',newline='') as f:
 t=csv.writer(f,delimiter='\t');t.writerow(['编号','名称','英文','网站总表→本机','单页核对','单页字段','版本结论','版本依据','单页链接']);t.writerows(records)
from collections import Counter
print(Counter(t[4] for t in records))
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')
