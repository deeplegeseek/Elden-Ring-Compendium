exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
from erlib import dcx,bnd4
import struct,ast,functools
d=Path('history')
src=(d/'er_files.py').read_text('utf8')
exec(src[src.index('def read_tae('):])
a=bnd4.BND4(dcx.decompress(modfiles.read(dvd,None,'/chr/c0000.anibnd.dcx'),oodle=helper))
taes=dict(read_tae(a.read(e)) for e in a.entries if e.name.endswith('.tae'))
def ev(sec,i,path=()):
 if (sec,i) in path or i not in taes.get(sec,{}):return []
 events,imp=taes[sec][i]
 return events+(ev(*divmod(imp,1000000),path+((sec,i),)) if imp else [])
b=json.loads(Path('site/battle.json').read_bytes())
get=functools.lru_cache(None)(row)
secmap=dict(zip([301,302,303,306,307,309,600,601,602,603,604,605,606,700,701,702,800,801,802,850,1010,1013,1042,1053,1169],[691,692,693,696,697,699,730,731,732,733,734,735,736,750,751,752,755,756,757,760,810,813,842,853,769]))
def evt(sec):return [(i,t,round(a*30,1),round(e*30,1),struct.unpack_from('<iii',p)) for i in taes.get(sec,{}) for t,a,e,p in ev(sec,i) if len(p)>=12]
secmap.update({1195:795,1197:797})
def flags(s):
 return sorted({p[0] for i,t,a,e,p in evt(s) if t in (66,67,331) and p[0] not in (45,430,100420)})
def judges(s):
 return sorted({p[2] for i,t,a,e,p in evt(s) if t in (1,2,307) and p[2] not in (504,550)})
for s in [691,750,752,842,755,756,757]:
 print(s,[(i,t,p[0] if t!=1 else p[2],a,e) for i,t,a,e,p in evt(s) if (t==0 and p[0]==8 or t in (331,66,67,1) and p[0] not in [45,100420,430])][:7])
print([(i,vals(get('SpEffectParam',i),'effectEndurance guardStaminaCutRate guardStaminaCutRate2 staminaAttackRate damageCutRate')) for i in [800,801,804,805,806,811,813]])
print([(k,v) for k,v in get('SpEffectParam',801).items() if 'rate' in k.lower() and v not in [0,1,-1,100]][:10])
