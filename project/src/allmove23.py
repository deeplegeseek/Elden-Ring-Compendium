import json,re,collections,csv,unicodedata
from pathlib import Path
d=Path('history')
import zipfile,xml.etree.ElementTree as ET
f=zipfile.ZipFile(d/'mv23.xlsx')
sheets=[a.get('name') for a in ET.fromstring(f.read('xl/workbook.xml')).findall('.//{*}sheet')]
strings=[''.join(t.itertext()) for t in ET.fromstring(f.read('xl/sharedStrings.xml'))]
def readsheet(n):
 for e,t in ET.iterparse(f.open('xl/worksheets/sheet%d.xml'%n)):
  if t.tag.endswith('}row'):
   a={}
   for v in t.findall('{*}c'):
    val=v.findtext('{*}v')
    if val:a[re.sub('[0-9]','',v.get('r'))]=strings[int(val)] if v.get('t')=='s' else val
   if a:yield a
   t.clear()

norm=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
b=json.loads(Path('site/battle.json').read_bytes());o=json.loads(Path('site/data.json').read_bytes())['items']
tables=[]
for j in (2,10,13):
 a=readsheet(j);h=next(a);tab={}
 for r in a:
  if not r.get('B'):continue
  tab[norm(r['B'])]={h[k]:z for k,z in r.items() if k in h}
 tables.append(tab)
def content(s):
 if not re.fullmatch(r'[0-9 .+]+',s):return []
 return [round(float(t),4) for t in re.findall(r'[0-9]+[.]?[0-9]*',s)]
cnt=collections.Counter()
separate=[];diff=[];empty=[];per=collections.Counter()
for k,x in b['items'].items():
 if x.get('mv') is None:continue
 n=norm(o[k]['en'])
 for g in ['1h','2h']:
  for u in b['moves'][x['mv']][g]:
   key=g+' '+u[0];ss=u[6][1]
   mv,sa,ty=[t.get(n,{}).get(key,'') for t in tables]
   if '(' in mv:
    separate.append([o[k]['n'],key,mv,sa,ty,u[6][0]])
    def firstval(val):
     while '(' in val:
      new=re.sub(r'\([^()]*\)','',val)
      if val==new:break
      val=new
     return ' + '.join(y.strip() for y in val.split('+') if y.strip())
    mv,sa,ty=map(firstval,(mv,sa,ty))
   em,es=content(mv),content(sa);et=[y.strip().lower() for y in ty.split('+')]
   lm,ls,lt=u[1],[s[2] for s in ss],[s[3] for s in ss]
   tags=[]
   if em and lm!=em:tags.append('顺序' if sorted(lm)==sorted(em) else '倍率')
   if es and ls!=es:tags.append('削韧顺序' if sorted(ls)==sorted(es) else '削韧')
   if all(y in ['standard','strike','pierce','slash'] for y in et):
    if len(et)==1:et*=len(lt)
    if lt!=et:tags.append('属性')
   else:et=[]
   if not em or not es or not et:empty.append([o[k]['n'],o[k]['en'],key,mv,sa,ty])
   if tags:
    if len(u[6])<=6:u[6]=u[6][:3]+(u[6][3:6]+[[],[],[]])[:3]+[[mv,sa,ty]]
    cnt.update(tags);per[tuple(tags)]+=1
    diff.append([o[k]['n'],o[k]['en'],key,'、'.join(tags),mv,lm,sa,ls,ty,lt,u[6][0],[s[0] for s in ss],u[6][2]])
print(len(diff),len(empty),cnt,per.most_common(5));print(empty[:3]);print(diff[:1])
for name,cols,records in [('另列弹道及范围伤害','名称 动作 原表倍率 原表削韧 原表属性 本机动画',separate),('全动作同版差异','中文 英文 动作 差异 外表倍率 本机倍率 外表削韧 本机削韧 外表属性 本机属性 动画 攻击ID 备注',diff),('全动作缺少同口径字段','名称 英文 动作 外表倍率 外表削韧 外表属性',empty)]:
 with open('../'+name+'.tsv','w',encoding='utf-8-sig',newline='') as stream:
  t=csv.writer(stream,delimiter='\t');t.writerow(cols.split());t.writerows(records)
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')
