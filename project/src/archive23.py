import json,re,collections,csv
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

versions=['1.03.2','1.04.1','1.05','1.06','1.07','1.08.1','1.09.1','1.10','1.12','1.12.3','1.13','1.14','1.16.1','1.17.2']
for v,num in zip(versions,[*range(19,7,-1),6,5]):
 f=zipfile.ZipFile(d/('mv23.xlsx' if num==5 else 'mvA%d.xlsx'%num))
 sheets=[a.get('name') for a in ET.fromstring(f.read('xl/workbook.xml')).findall('.//{*}sheet')]
 strings=[''.join(t.itertext()) for t in ET.fromstring(f.read('xl/sharedStrings.xml'))]

 out={}
 for j,name in enumerate(sheets,1):
  if not name.startswith(('Ashes','Spell','Motion Values','Poise Damage - PvE','Physical AtkAttribute')):continue
  if name.startswith('Spell') and name not in ('Spell Motion Values','Spell Attack Data'):continue
  t=readsheet(j);header=next(t);data=[]
  for r in t:
   if name.startswith(('Ashes','Spell')):
    try:key=int(float(r['C']))
    except:continue
    a={header[k]:z for k,z in r.items() if k in header}
    a['id']=key;data.append(a)
   elif r.get('B') in ['Dancing Blade of Ranah',"Death Knight's Twin Axes","Rellana's Twin Blades"]:
    data.append({header[k]:z for k,z in r.items() if k in header})
  out[name.split(' ')[0]]=data
 print(v,[(k,len(a)) for k,a in out.items()])
 (d/('ver'+v+'.json')).write_text(json.dumps(out,ensure_ascii=False),'utf8')
(d/'vlist.json').write_text(json.dumps(versions))

