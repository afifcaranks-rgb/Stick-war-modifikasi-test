#!/usr/bin/env python3
"""Extract embedded Spine JSON/atlas-like strings from Unity data files for inspection."""
from pathlib import Path
import json, re, sys, hashlib

source=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
found=[]
for p in source.rglob('*'):
    if not p.is_file(): continue
    raw=p.read_bytes()
    for m in re.finditer(rb'[\x20-\x7e]{80,}',raw):
        s=m.group().decode('utf-8','ignore')
        if '"skeleton"' not in s and '"bones"' not in s and 'stickwar-giant' not in s.lower(): continue
        rec={'file':p.name,'offset':m.start(),'length':len(s),'sha256':hashlib.sha256(m.group()).hexdigest(),'preview':s[:1200]}
        try:
            obj=json.loads(s)
            rec['json_valid']=True
            sk=obj.get('skeleton',{}) if isinstance(obj,dict) else {}
            rec['skeleton_hash']=sk.get('hash')
            rec['spine_version']=sk.get('spine')
            rec['bone_names']=[b.get('name') for b in obj.get('bones',[]) if isinstance(b,dict)][:250]
            rec['skin_names']=list((obj.get('skins') or {}).keys())[:100] if isinstance(obj.get('skins'),dict) else []
            rec['animation_names']=list((obj.get('animations') or {}).keys())[:100] if isinstance(obj.get('animations'),dict) else []
        except Exception:
            rec['json_valid']=False
        found.append(rec)
(out/'spine_candidates.json').write_text(json.dumps(found,indent=2))
(out/'spine_candidates.txt').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in found))
print(json.dumps({'candidate_strings':len(found),'files':sorted(set(x['file'] for x in found))},indent=2))
