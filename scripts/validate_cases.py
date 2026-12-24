"""Check the JSONL fixtures: three cases per folder, required fields, preferred answer in a/b/c, unique IDs."""
import json, pathlib, sys

FIELDS = ["product", "id", "title", "record", "question", "option_a", "option_b", "option_c", "preferred", "rationale"]
root = pathlib.Path(__file__).resolve().parent.parent
errors, seen = [], set()
folders = sorted(p.parent for p in root.glob("*/cases.jsonl"))
for folder in folders:
    rows = [json.loads(l) for l in (folder / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(rows) != 3:
        errors.append(f"{folder.name}: {len(rows)} cases, expected 3")
    for r in rows:
        missing = [f for f in FIELDS if not str(r.get(f, "")).strip()]
        if missing:
            errors.append(f"{folder.name} {r.get('id')}: missing {missing}")
        if str(r.get("preferred", "")).strip().lower() not in ("a", "b", "c"):
            errors.append(f"{folder.name} {r.get('id')}: preferred must be a, b or c")
        if r.get("product") != folder.name:
            errors.append(f"{folder.name} {r.get('id')}: product field is {r.get('product')}")
        if r.get("id") in seen:
            errors.append(f"duplicate id {r.get('id')}")
        seen.add(r.get("id"))
    if not (folder / "Free_Exercise.pdf").exists():
        errors.append(f"{folder.name}: Free_Exercise.pdf missing")
print(f"{len(folders)} folders, {len(seen)} cases")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("OK")
