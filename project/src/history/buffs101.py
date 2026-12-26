"""Re-extract PvE buff effects, defense curves and equipment tags from local rules."""
import hashlib
from pathlib import Path
exec(Path('extract.py').read_text('utf8').split('dvd=DvdBnd')[0])
db=json.loads(Path('site/data.json').read_bytes())
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==db['meta']['sha256']
defs={p.stem:paramdef.load(p)for p in Path('defs').glob('*.xml')}
rows={k:{r.id:r.data for r in params[k].rows}for k in defs}
def get(k,i):return defs[k].as_dict(rows[k][i])
def fx(i):return get('SpEffectParam',i)
types=['Physics','Magic','Fire','Thunder','Dark']
def post(r):
 return [round(r['atkEnemyDmgCorrectRate_'+t],5) for t in types]
def neg(r):
 return [round(r['defEnemyDmgCorrectRate_'+t]*r[('neutral' if j==0 else t.lower())+'DamageCutRate'],5) for j,t in enumerate(types)]
def resist(r):
 return [r['change'+x+'ResistPoint']for x in ('Poison','Blood','Sleep','Curse')]
cat={}
for item,i in dict(G6600=1660000,W18040000=1768,J60300=1730,G2003170=20503170,G3500=503501,J60500=1870,W2070000=1836,
 G7330=1733000,G3550=503550,G830=500830,G3520=503520,G6050=1605000,G820=500820,G1210=3950,G6060=1606000,G6260=1627000,G6330=1633000,G6340=1634000,G6450=1645000,G6460=1646000,G6470=1647000,G6480=1648000,G6490=1649000,G7903=1790300).items():
 r=fx(i);a=fx(503522 if i==503520 else 1876 if i==1870 else i)
 group=fx(503521)['spCategory'] if i==503520 else r['spCategory']
 assert group in (151,160),(item,i,group)
 e=cat[item]=dict(id=i,group='aura' if group==160 else 'body',duration=r['effectEndurance'],post=post(a),taken=neg(a),res=resist(a),sp=round(a['maxStaminaRate'],4),regen=a['staminaRecoverChangeSpeed'])
 if i==503501:e['bubble']=neg(fx(503500))
 if i==1836:e['holy']=fx(1838)['darkAttackPower']
 if i in (1730,1768,1870,1836):e['skill']={1730:603,1768:1010,1870:605,1836:1053}[i]
effects={}
for id in (6201001,6202001,20382204,6500010,6112000,6532000,6013000,20381901):
 r=fx(id)
 effects[id]=dict(post=post(r),duration=r['effectEndurance'],tags=[r[k]for k in ('magicSubCategoryChange1','magicSubCategoryChange2') if r[k]>0],magic=round(r['magicAttackRate'],4),taken=neg(r))
for id in (6013010,6013020,6013030,6013110):
 assert fx(id)['magicAttackRate']==fx(6013000)['magicAttackRate']
res={}
for key in db['items']:
 if key.startswith('A'):
  ref=get('EquipParamAccessory',int(key[1:]))['refId']
  if ref in rows['SpEffectParam'] and any(v:=resist(fx(ref))):res[key]=v
curves={i:list(get('CalcCorrectGraph',i).values())[:15] for i in (102,110,116,120,126,130,131,132,133,134,135)}
assert all(a==1 for r in curves.values() for a in r[10:])
out=dict(buffCatalog=cat,equipment101=effects,defenseCurves101=curves,resistance101=res,dex101={k:fx(i)['dexterityCancelSystemOnlyAddDexterity'] for k,i in [('A3070',330700),('W33230000',1933),('A8190',20381900)]})
Path('history/buffs101.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':')),'utf8')
