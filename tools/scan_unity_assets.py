#!/usr/bin/env python3
"""Best-effort inventory of Unity serialized objects; does not modify game files."""
from pathlib import Path
import json
import re
import sys

import UnityPy

source = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

rows = []
errors = []
hits = []
accessory_hits = []
ACCESSORY_RE = re.compile(r"FinalGiantSkull|GiantSkull|giant[-_/ ]?(helm|helmet|armor|armour|club|weapon)|upgrades/", re.I)
try:
    env = UnityPy.load(str(source))
    for obj in env.objects:
        try:
            typ = obj.type.name
            data = obj.read()
            name = getattr(data, "name", "") or ""
            row = {
                "type": typ,
                "name": str(name),
                "path_id": int(obj.path_id),
                "size": int(getattr(obj, "byte_size", 0) or 0),
            }
            rows.append(row)
            if re.search(r"boss|giant|titan|final", str(name), re.I):
                hits.append(row)
            if ACCESSORY_RE.search(str(name)):
                accessory_hits.append(row)
        except Exception as exc:
            errors.append({"path_id": int(getattr(obj, "path_id", 0)), "error": str(exc)[:240]})
except Exception as exc:
    errors.append({"stage": "UnityPy.load", "error": str(exc)[:1000]})

# Search printable strings in raw Unity data chunks as a secondary clue.
for path in source.rglob("*"):
    if not path.is_file():
        continue
    try:
        raw = path.read_bytes()
        for match in re.finditer(rb"[ -~]{5,}", raw):
            value = match.group(0).decode("ascii", "ignore")
            if re.search(r"boss|giant|titan|final", value, re.I):
                start = max(0, match.start() - 160)
                end = min(len(raw), match.end() + 240)
                context = raw[start:end].decode("ascii", "ignore")
                item = {
                    "type": "RawString",
                    "file": path.name,
                    "offset": match.start(),
                    "name": value[:500],
                    "context": context[:900],
                }
                hits.append(item)
                if ACCESSORY_RE.search(value) or ACCESSORY_RE.search(context):
                    accessory_hits.append(item)
    except Exception as exc:
        errors.append({"file": path.name, "error": str(exc)[:240]})

summary = {
    "input": str(source),
    "unitypy_objects_scanned": len(rows),
    "object_type_counts": {},
    "named_matches": len(hits),
    "parse_errors": len(errors),
}
for row in rows:
    summary["object_type_counts"][row["type"]] = summary["object_type_counts"].get(row["type"], 0) + 1

(out / "unity_objects.json").write_text(json.dumps(rows, indent=2))
(out / "boss_giant_candidates.json").write_text(json.dumps(hits, indent=2))
(out / "boss_giant_accessories.json").write_text(json.dumps(accessory_hits, indent=2))
(out / "scan_errors.json").write_text(json.dumps(errors, indent=2))
(out / "summary.json").write_text(json.dumps(summary, indent=2))
with (out / "summary.txt").open("w") as f:
    f.write(json.dumps(summary, indent=2) + "\n")
    f.write("\nNamed candidate matches:\n")
    for hit in hits[:500]:
        f.write(json.dumps(hit, ensure_ascii=False) + "\n")
print(json.dumps(summary, indent=2))
