"""Verify the release inputs before packaging."""
from pathlib import Path
import hashlib,sys

root=Path(__file__).resolve().parent/'runtime'
bad=[]
entries=(root/'SHA256SUMS').read_text('utf8').splitlines()
for line in entries:
    digest,name=line.split('  ',1)
    f=(root/name).resolve()
    if not f.is_relative_to(root) or not f.is_file():
        bad.append(name)
        continue
    with f.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=digest:
            bad.append(name)
if bad:
    sys.exit('Missing or changed: '+', '.join(bad))
print('Verified',len(entries),'runtime files')
