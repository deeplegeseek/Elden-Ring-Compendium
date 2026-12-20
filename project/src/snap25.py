from pathlib import Path
import json,csv,hashlib,collections,re
def read(n):
 with open('../25'+n+'.tsv',encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter='\t'))
def write(n,t):
 with open('../25'+n+'.tsv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter='\t').writerows(t)
root=Path('../历史规则字段_2.5');root.mkdir(exist_ok=True)
header,*t=read('历史规则字段快照')
summary=[['内部版本','表数','非空字段','文件','SHA256']]
for j,v in enumerate(header[3:],3):
 data={}
 for table,i,k,*r in t:
  x=r[j-3]
  if x:data.setdefault(table,{}).setdefault(i,{})[k]=json.loads(x)
 f=root/(v+'.json')
 f.write_text(json.dumps({'version':v,'source':'local' if v=='11730034' else 'reconstructed','scope':'audited fields only','tables':data},ensure_ascii=False,indent=1),'utf8')
 summary.append([v,len(data),sum(len(r) for g in data.values() for r in g.values()),f.name,hashlib.sha256(f.read_bytes()).hexdigest()])
write('规则字段文件索引',summary)
snap={v:json.loads((root/(v+'.json')).read_bytes())['tables'] for v in header[3:]}
head,*audit=read('追查5592条')
final=[head+['该表之后首次变化','变化前','变化后','旧值与表值之差']]
for r in audit:
 v,i,key=r[1],r[3],r[5]
 def val(n):return snap[n]['AtkParam_Pc'][i][key]
 assert abs(val(v)-float(r[6]))<=.00051 and val('11730034')==float(r[8])
 change=next(n for n in snap if n>v and val(n)!=val(v))
 final.append(r+[change,val(v),val(change),round(val(v)-float(r[6]),6)])
assert len(final)==5593
write('逐条定位首次变化',final)
print(len(t),len(snap),len(audit))
