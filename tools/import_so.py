"""Copy published questions from the Section Officer bank into the civil Part A units.

Mapping (Section Officer unit -> civil unit):
  A1.1-A1.7 (general awareness)              -> A1   General Awareness and Contemporary Issues
  B2.1 verbal, B2.4 mental ability            -> A2.1 Logical Reasoning
  B2.3 quantitative, B2.5 data interpretation -> A2.2 Numerical Reasoning
  B2.2 non-verbal (figures)                   -> A2.3 Spatial Reasoning

Usage: python tools/import_so.py [path-to-section-officer-quiz]
       (default: ../section-officer-quiz next to this project)
Writes content/imported/<civil-unit>.json. Re-run it after the Section Officer bank changes.
"""
import collections
import json
import sys
from pathlib import Path

from qlib import CONTENT, ROOT, UNITS, dump_json

MAP = {"A1.1": "A1", "A1.2": "A1", "A1.3": "A1", "A1.4": "A1", "A1.5": "A1", "A1.6": "A1", "A1.7": "A1",
       "B2.1": "A2.1", "B2.4": "A2.1", "B2.3": "A2.2", "B2.5": "A2.2", "B2.2": "A2.3"}
PUBLISH = {"verified", "reviewed", "generated", "legacy"}


def main():
    so = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "section-officer-quiz"
    src = so / "content"
    if not src.exists():
        sys.exit(f"Section Officer content not found at {src}")
    out = collections.defaultdict(list)
    for f in sorted(src.rglob("*.json")):
        if f.name == "stimuli.json":
            continue
        for q in json.loads(f.read_text(encoding="utf-8")).get("questions", []):
            unit = MAP.get(q.get("unit"))
            if not unit or q.get("status") not in PUBLISH or q.get("stimulus"):
                continue
            q = json.loads(json.dumps(q))  # deep copy
            old = q["id"]
            q["id"] = "SO-" + old
            for o in q["options"]:
                o["id"] = "SO-" + o["id"]
            q["topic"] = f"{q.get('subject', q['unit'])}: {q.get('topic', '')}".strip(": ")
            q["unit"], q["part"], q["subject"] = unit, unit[0], UNITS[unit]["name"]
            q["source"] = f"{q.get('source', '')} [Section Officer bank {old}]".strip()
            out[unit].append(q)
    for unit, qs in sorted(out.items()):
        dump_json(CONTENT / "imported" / f"{unit}.json", {"importedFrom": "section-officer-quiz", "questions": qs})
        print(f"{unit}: {len(qs)}")


if __name__ == "__main__":
    main()
