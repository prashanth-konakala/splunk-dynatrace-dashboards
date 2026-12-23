"""Validate dashboard JSON and SPL query files. Exit 1 on problems."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
def validate(root=ROOT):
    problems = []
    for p in sorted(root.rglob("*.json")):
        try:
            data = json.loads(p.read_text())
        except json.JSONDecodeError as e:
            problems.append(f"{p}: invalid JSON: {e}"); continue
        if "tiles" in data and not data["tiles"]:
            problems.append(f"{p}: dashboard has no tiles")
    for p in sorted(root.rglob("*.spl")):
        text = p.read_text().strip()
        if not text:
            problems.append(f"{p}: empty query")
        if "index=" not in text:
            problems.append(f"{p}: query should scope an index=")
    return problems
if __name__ == "__main__":
    issues = validate()
    for i in issues: print("ERROR", i)
    print(f"checked dashboards under {ROOT}: {len(issues)} problem(s)")
    sys.exit(1 if issues else 0)
