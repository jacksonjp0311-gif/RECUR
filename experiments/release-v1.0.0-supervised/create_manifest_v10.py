from __future__ import annotations
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
EXCLUDE={'package-sha256.json','recur-v1.0.0-rc1.zip','release-archive-sha256.json'}
files={}
for p in sorted(ROOT.rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(ROOT).as_posix()
 if rel.split('/')[0]=='runs' or '__pycache__' in rel.split('/') or p.suffix=='.pyc' or rel in EXCLUDE:continue
 files[rel]=hashlib.sha256(p.read_bytes()).hexdigest()
(ROOT/'package-sha256.json').write_text(json.dumps({'package':'RECUR supervised v1.0.0 human review','algorithm':'sha256','files':files},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(files),'manifest':'package-sha256.json'}))
