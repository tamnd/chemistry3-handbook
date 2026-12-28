"""Check the numbers of the data lab of B2, Chapter 11. The table is short and was copied by hand from the paper, so nothing is fetched.

    python -I fetch.py --check
"""

import csv
from pathlib import Path

LIMIT = 6 / (8 / 3 + 1)                                       # ATP for one atom of oxygen with succinate: six H+, a ring with eight teeth
SAID = {20: (0.30, 1.06, 1.53, 0.35), 25: (0.32, 0.99, 1.45, 0.39), 30: (0.33, 0.98, 1.47, 0.40)}      # as the book prints them

rows = {}
for r in csv.DictReader((Path(__file__).parent / "extract" / "toad-liver.csv").read_text(encoding="utf-8").splitlines()):
    rows.setdefault(int(r["temperature_c"]), {})[r["quantity"]] = (float(r["mean"]), float(r["sem"]))
assert round(LIMIT, 2) == 1.64
for t, q in rows.items():
    idle, work, made, slope = (q[k][0] for k in ("oxygen without ADP", "oxygen with ADP", "ATP made", "slope of ATP against oxygen"))
    got = (idle / work, made / work, made / (work - idle), 1 - made / work / LIMIT)
    print(t, "degrees:", *(f"{g:.3f}" for g in got), "slope in the paper", slope)
    assert all(abs(a - b) < 0.0051 for a, b in zip(got, SAID[t], strict=True)), t
    assert abs(got[2] - slope) < q["slope of ATP against oxygen"][1]
print("all checks passed")
