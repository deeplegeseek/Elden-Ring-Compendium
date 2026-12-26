"""Recheck weapon-hit categories and extract tagged resident damage multipliers.

Run from the project root. Keep this table separate from spell passives because
the weapon-only categories (e.g. 116 and 133) are absent from the spell pool.
"""
import collections
from pathlib import Path

# Load the same local files, hash check and row readers as the spell extractor.
exec(Path('history/spells101.py').read_text('utf8').split('out = {')[0])
attack_def = paramdef.load(Path('history/atk41.xml'))
assert attack_def.row_size == len(next(iter(tables['AtkParam_Pc'][1].values())))
tables['AtkParam_Pc'] = attack_def, tables['AtkParam_Pc'][1]
used = collections.Counter()
for key, tags in battle['tags41'].items():
    actual = cats(row('AtkParam_Pc', int(key)), 'subCategory')
    assert set(actual) == set(tags), (key, actual, tags)
    used.update(actual)
for skill in battle['skills'].values():
    assert all(str(hit[1]) in battle['tags41'] for hit in skill[2])
for art in ('4130','5130','5140'):
    for hit in battle['skills'][art][2]:
        tags = battle['tags41'][str(hit[1])]
        assert 133 in tags and 22 not in tags

rules = {}
for key in db:
    table = {'P':'EquipParamProtector', 'W':'EquipParamWeapon'}.get(key[0])
    if not table:
        continue
    entry = row(table, int(key[1:]))
    for name, fx in entry.items():
        if not name.startswith('residentSpEffectId') or fx <= 0:
            continue
        if fx not in tables['SpEffectParam'][1]:
            assert (key,fx) in [('W18050000',5180500),('W22030000',5220300),('W24510000',5245100)]
            continue
        record = row('SpEffectParam',fx)
        tags = sorted(set(cats(record,'magicSubCategoryChange')).intersection(used))
        if not tags:
            continue
        pre = [round(record[ch+'AttackRate'],6) for ch in ('physics','magic','fire','thunder','dark')]
        post = {round(record['atkEnemyDmgCorrectRate_'+ch],6) for ch in ('Physics','Magic','Fire','Thunder','Dark')}
        assert len(post)==1 and min(pre)>0
        post = post.pop()
        assert post>0 and pre[2]==pre[3]==pre[4]
        if pre == [1]*5 and post == 1:
            continue
        # Leda and jump-attack armor are already processed via independent tables.
        if key in ('P5000100','P930100','P5230100'):
            assert fx in (6500010,6093010,6523010) and post==1.1
            continue
        assert key not in battle['fx41']
        rules.setdefault(key,[]).append(dict(id=fx,tags=tags,pre=pre[2],post=post,
            physical=pre[0]/pre[2],magic=pre[1]/pre[2],category=record['spCategory']))

assert rules['W14100000'][0]['tags']==[106,116] and rules['W14100000'][0]['pre']==1.1
for slot in ('P5200000','P5200100','P5200200','P5200300'):
    assert rules[slot][0]['tags']==[22,133] and rules[slot][0]['pre']==1.02
assert rules['P5252000'][0]['pre']==1.04 and rules['P5290000'][0]['pre']==1.05
Path('history/tags102.json').write_text(json.dumps(dict(attackPassives102=rules),separators=(',',':'))+'\n','utf8')
print('Checked',len(battle['tags41']),'attack rows.',len(rules),'equipment entries,',
      sum(map(len,rules.values())),'rules.',{k:used[k] for k in (106,116,124,22,133)})
