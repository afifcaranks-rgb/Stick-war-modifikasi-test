#!/usr/bin/env python3
"""Extract embedded Spine 2D skeleton JSON objects from Unity binary assets."""
from pathlib import Path
import hashlib
import json
import sys

source = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
json_dir = out / "spine_json"
json_dir.mkdir(exist_ok=True)

MAX_OBJECT = 12 * 1024 * 1024
found = []
seen = set()

def extract_object(data: bytes, start: int):
    depth = 0
    quoted = False
    escaped = False
    for i in range(start, min(len(data), start + MAX_OBJECT)):
        c = data[i]
        if quoted:
            if escaped:
                escaped = False
            elif c == 92:
                escaped = True
            elif c == 34:
                quoted = False
            continue
        if c == 34:
            quoted = True
        elif c == 123:
            depth += 1
        elif c == 125:
            depth -= 1
            if depth == 0:
                return data[start:i + 1]
    return None

def names_from_skins(skins):
    if isinstance(skins, dict):
        return list(skins.keys())
    if isinstance(skins, list):
        return [x.get("name") for x in skins if isinstance(x, dict) and x.get("name")]
    return []

for path in source.rglob("*"):
    if not path.is_file():
        continue
    raw = path.read_bytes()
    pos = 0
    while True:
        pos = raw.find(b'"skeleton"', pos)
        if pos < 0:
            break
        start = raw.rfind(b"{", max(0, pos - 64), pos + 1)
        pos += 10
        if start < 0:
            continue
        blob = extract_object(raw, start)
        if not blob:
            continue
        digest = hashlib.sha256(blob).hexdigest()
        if digest in seen:
            continue
        try:
            obj = json.loads(blob.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
        if not isinstance(obj, dict) or not isinstance(obj.get("skeleton"), dict):
            continue
        seen.add(digest)
        skeleton = obj["skeleton"]
        bones = obj.get("bones", [])
        slots = obj.get("slots", [])
        animations = obj.get("animations", {})
        skins = obj.get("skins", [])
        record = {
            "file": path.name,
            "offset": start,
            "length": len(blob),
            "sha256": digest,
            "skeleton_hash": skeleton.get("hash"),
            "spine_version": skeleton.get("spine"),
            "skeleton_width": skeleton.get("width"),
            "skeleton_height": skeleton.get("height"),
            "bone_count": len(bones) if isinstance(bones, list) else 0,
            "bone_names": [b.get("name") for b in bones if isinstance(b, dict)],
            "slot_count": len(slots) if isinstance(slots, list) else 0,
            "slot_names": [s.get("name") for s in slots if isinstance(s, dict)],
            "skin_names": names_from_skins(skins),
            "animation_names": list(animations.keys()) if isinstance(animations, dict) else [],
            "json_file": f"spine_json/{digest}.json"
        }
        (out / record["json_file"]).write_bytes(blob)
        found.append(record)

found.sort(key=lambda x: (x["file"], x["offset"]))
(out / "spine_candidates.json").write_text(json.dumps(found, indent=2), encoding="utf-8")
(out / "spine_candidates.txt").write_text(
    "\n".join(json.dumps(x, ensure_ascii=False) for x in found), encoding="utf-8"
)
summary = {
    "valid_spine_skeletons": len(found),
    "source_files": sorted({x["file"] for x in found}),
    "versions": sorted({x["spine_version"] for x in found if x["spine_version"]}),
    "json_exports": len(list(json_dir.glob("*.json")))
}
(out / "spine_extraction_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
print(json.dumps(summary, indent=2))
