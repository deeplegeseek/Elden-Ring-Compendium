"""Persistent enemy IDs. Never reassign known identifiers."""
import uuid,argparse,json,re
from pathlib import Path
def allocate(key):
 return str(uuid.uuid5(uuid.NAMESPACE_URL,'urn:ringdesk:enemy:'+key))
def validate(records,registry):
 keys=set();legacy=set();ids=set()
 for row in records:
  key=row['key35'];uid=row['key36'];old=row['legacy36']
  if not re.fullmatch(re.escape(str(row['id']))+r'-[0-9a-f]{16}',key):raise ValueError('Invalid key '+key)
  if str(uuid.UUID(uid))!=uid or registry.get(key)!=uid or key in keys or uid in ids:raise ValueError('Invalid identity '+uid)
  if not re.fullmatch('er:'+re.escape(str(row['id']))+r':(0|[1-9]\d*)',old):raise ValueError('Invalid legacy '+old)
  keys.add(key);ids.add(uid);legacy.add(int(old.split(':')[-1]))
 if legacy!=set(range(len(records))) or keys!=set(registry):raise ValueError('Incomplete or duplicated registry')
if __name__=='__main__':
 parser=argparse.ArgumentParser(description='Print existing UUID or deterministic UUID for a new key35. Preserve all previous values.')
 parser.add_argument('key35');key=parser.parse_args().key35
 print(json.loads(Path(__file__).with_name('enemy-ids.json').read_bytes()).get(key,allocate(key)))
