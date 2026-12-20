exec(open('data32.py',encoding='utf-8-sig').read().split('po=b')[0])
src=Path('history/base33/site')
b=json.loads((src/'battle.json').read_bytes())
for k,s in b['skills'].items():
 a=get('SwordArtsParam',int(k))
 assert s[1]==[a['useMagicPoint_'+v] for v in ['L2','R1','R2','L1']],(k,s[1])
for k,v in b['costs'].items():assert get('BehaviorParam_PC',int(k))['stamina']==v
b['res33']={str(r.id):list(struct.unpack('<10f',r.data))for r in params['ResistCorrectParam'].rows}
for e in b['enemies']:
 a=get('NpcParam',int(e['id']))
 e['mechanics33']=[round(a['saRecoveryRate'],5),[a['resistCorrectId_'+k] for k in ('poison','disease','blood','freeze','sleep','madness','curse')]]
cnt=collections.Counter()
for group in b['moves']:
 for hand in ['1h','2h']:
  for m in group[hand]:
   rates=[]
   for z in m[6][1]:
    a=get('AtkParam_Pc',z[0]) if z[0] in rows['AtkParam_Pc'] else None
    rates.append(a['statusAilmentAtkPowerCorrectRate'] if a else None)
   m.append(rates);cnt.update(rates)
print(cnt.most_common(10),len(b['res33']),len(b['costs']))
for obj,name in [(b,'battle'),(json.loads((src/'data.json').read_bytes()),'data')]:
 obj['meta'].update(appVersion='3.1.0',generated=datetime.datetime.now(datetime.timezone.utc).isoformat())
 if name=='data':
  for o in obj['items'].values():
   if not o.get('descEN'):o['fallback33']=True;print(o['id'])
 Path('site/'+name+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')
