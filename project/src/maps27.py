exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
from erlib import msb
ref={int(r[1]) for r in tt};found=[];errors=[]
maps=(engine/'cache/map-list.txt').read_text().splitlines()
for line in maps:
 m=line.split()[0]
 try:
  f=msb.load(dcx.decompress(modfiles.read(dvd,None,'/map/mapstudio/'+m+'.msb.dcx'),oodle=helper))
  for p,name in f.entries('PARTS_PARAM_ST'):
   if f.i32(p+12)!=2:continue
   t=p+f.i64(p+104);id=f.i32(t+12)
   if id in ref:found.append([m,name,id,f.i32(t+24)])
 except Exception as ex:errors.append((m,str(ex)))
print(len(maps),len(errors),errors[:2],len(found),len(set(x[2] for x in found)),found[:2])
Path('history/maps27.json').write_text(json.dumps([found,errors]),'utf8')
