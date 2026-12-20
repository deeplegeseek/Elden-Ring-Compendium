exec(open('probe25.py',encoding='utf-8-sig').read().split('for i in special')[0])
for i in (11101600,11101700):
 print(i,{k:v for k,v in get('Bullet',i).items() if v not in (-1,0,255,65535)})
 print(i,{k:v for k,v in get('AtkParam_Pc',i).items() if v not in (-1,0,255,65535)})
print('npc',len(rows.get('NpcParam',{})))
print({k:v for k,v in get('NpcParam',21300014).items() if re.search('cut|Cut|defense|Damage|Radius|HP|spEffectID',k)})
for i in (6400382,300000885,30300864):
 print(i,{k:v for k,v in get('AtkParam_Pc',i).items() if re.search('hit[0-9]+_',k) and v not in (-1,0,255,65535)})

