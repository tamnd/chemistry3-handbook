"""Check the sums of the data lab with the three fermentations. Nothing is fetched, because the rows are invented.

    python -I fetch.py --check
"""

import csv
from pathlib import Path

here = Path(__file__).parent
KINDS = {"lactic acid": (90.08, 3, 12), "ethanol": (46.07, 2, 12), "glycerol": (92.09, 3, 14), "acetic acid": (60.05, 2, 8), "carbon dioxide": (44.01, 1, 0)}
said = {"A": (20.1, 121), "B": (4.3, 17), "C": (0.1, 82)}
missing = {key: [60.0, 240.0] for key in said}
for row in csv.DictReader((here / "extract" / "masses.csv").read_text(encoding="utf-8").splitlines()):
    mass, carbon, electrons = KINDS[row["product"]]
    amount = float(row["mass_mg"]) / mass
    missing[row["cells"]][0] -= amount * carbon
    missing[row["cells"]][1] -= amount * electrons
for key, (carbon, electrons) in missing.items():
    print(f"{key}: missing carbon {carbon:.2f} mmol, electrons {electrons:.1f} mmol")
    assert abs(carbon - said[key][0]) < 0.06 and abs(electrons - said[key][1]) < 0.6, key
assert abs(missing["A"][1] / missing["A"][0] - 6.0) < 0.05 and abs(missing["B"][1] / missing["B"][0] - 4.0) < 0.05
print("all checks passed")
