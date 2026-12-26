"""Check the code tables and the example codings. Standard library only.

Usage: python scripts/validate.py
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = re.compile(r"^(HF|DT)(\.[A-Z0-9-]+){1,3}$")


def read(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def split(cell):
    return [c for c in cell.split(";") if c]


def main():
    errors = []
    hf = read("data/hazard_factors.csv")
    dt = read("data/damage_types.csv")
    cases = read("examples/public_recalls.csv")

    for name, table in (("hazard_factors", hf), ("damage_types", dt)):
        for code, n in Counter(r["code"] for r in table).items():
            if n > 1:
                errors.append(f"{name}: duplicate code {code}")
            if not CODE.match(code):
                errors.append(f"{name}: malformed code {code}")
    for r in dt:
        if not 0 <= int(r["severity_min"]) <= int(r["severity_max"]) <= 5:
            errors.append(f"damage_types: bad severity range for {r['code']}")

    hf_codes = {r["code"] for r in hf}
    dt_codes = {r["code"] for r in dt}
    for r in cases:
        where = f"recall {r['cpsc_recall_no']}"
        causes = [r["hf_primary"], *split(r["hf_secondary"])]
        harms = split(r["dt_codes"])
        if not harms:
            errors.append(f"{where}: needs at least one DT code")
        for c in causes:
            if c not in hf_codes:
                errors.append(f"{where}: unknown HF code {c}")
        for c in harms:
            if c not in dt_codes:
                errors.append(f"{where}: unknown DT code {c}")
        # Rule 4: a user or bystander code never stands alone.
        if any(c.startswith(("HF.L0", "HF.L1")) for c in causes) and not any(
            c.startswith("HF.M") for c in causes
        ):
            errors.append(f"{where}: HF.L0/L1 needs an HF.M code beside it")

    print(f"{len(hf)} HF codes, {len(dt)} DT codes, {len(cases)} example recalls")
    print("Fit of the examples:", dict(Counter(r["fit"] for r in cases)))
    for e in errors:
        print("ERROR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
