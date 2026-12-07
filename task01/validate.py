"""Validate practice-data CSV against documented constraints. Usage: python3 validate.py <file.csv>"""
import csv, sys
FIELDS = ["component","environment","requests","storage_gb","unit_cost"]
COMPONENTS = {"storage","network","compute"}
ENVS = {"local","preview"}

def main(path):
    errors = []
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
        f.seek(0); header = next(csv.reader(f), [])
    if header != FIELDS:
        print(f"ERROR: header {header} != expected {FIELDS}"); return 1
    if not rows:
        print("ERROR: no data rows (empty input)"); return 1
    for i, r in enumerate(rows, start=2):
        for k in FIELDS:
            if r[k] is None or r[k].strip() == "":
                errors.append(f"line {i}: missing value for '{k}'")
        if r["component"] not in COMPONENTS: errors.append(f"line {i}: component '{r['component']}' not in {sorted(COMPONENTS)}")
        if r["environment"] not in ENVS: errors.append(f"line {i}: environment '{r['environment']}' not in {sorted(ENVS)}")
        for k, lo_ok in (("requests", lambda v: v >= 0), ("storage_gb", lambda v: v >= 0), ("unit_cost", lambda v: v > 0)):
            try:
                if not lo_ok(float(r[k])): errors.append(f"line {i}: {k}={r[k]} violates constraint")
            except (ValueError, TypeError):
                errors.append(f"line {i}: {k}='{r[k]}' is not a number")
    if errors:
        print(f"FAIL: {len(errors)} problem(s) in {len(rows)} rows")
        for e in errors: print("  -", e)
        return 1
    from collections import Counter
    print(f"PASS: {len(rows)} rows valid")
    print("components:", dict(Counter(r['component'] for r in rows)))
    print("environments:", dict(Counter(r['environment'] for r in rows)))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
