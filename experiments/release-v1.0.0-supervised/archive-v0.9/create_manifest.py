from __future__ import annotations
import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
exclude={'provenance.json','package-sha256.json'}
files={}
for p in sorted(root.rglob('*')):
 if p.is_file() and p.name not in exclude and '__pycache__' not in p.parts:
  files[p.relative_to(root).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
(root/'package-sha256.json').write_text(json.dumps({'algorithm':'SHA-256','files':files},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'manifest_files':len(files)}))
