"""Check the three cells and the numbers of the data lab.

    python -I fetch.py --check    without the network
    python -I fetch.py FOLDER     the same, and get the two pages into FOLDER

The numbers were typed from the pages, so this program does not write them.
"""

import csv
import math
import sys
import urllib.request
from pathlib import Path

here = Path(__file__).parent
first, second = ((here / part / "cells.csv").read_text(encoding="utf-8") for part in ("extract", "typed-again"))
assert first == second, "the two typings differ"
RT, STANDARD = 0.008314 * 310.15, -30.5


def real(atp, adp, phosphate):
    return STANDARD + RT * math.log(adp * phosphate / atp / 1000)


said = {"E. coli in glucose": -47.9, "red blood cell": -55.0, "tired": -44.2}
for row in csv.DictReader(first.splitlines()):
    three = [float(row[k]) for k in ("ATP_mmol_per_L", "ADP_mmol_per_L", "phosphate_mmol_per_L")]
    fall = real(*three)
    print(f"{row['cell']}: {fall:.1f} kJ/mol")
    assert abs(fall - said[row["cell"]]) < 0.06, row["cell"]
    moves = [real(three[0] * 1.1, *three[1:]) - fall, real(three[0], three[1] * 2, three[2]) - fall, real(*three[:2], three[2] * 1.1) - fall]
    for got, text in zip(moves, (-0.25, 1.79, 0.25)):
        assert abs(got - text) < 0.006, (row["cell"], got)
    assert abs(math.hypot(*moves) - 1.8) < 0.05
print("all checks passed")
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    for name, url in (("bennett", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2754216/"), ("glycolysis", "https://en.wikipedia.org/wiki/Glycolysis")):
        request = urllib.request.Request(url, headers={"User-Agent": "textbook-check/1.0"})
        (Path(sys.argv[1]) / f"{name}.html").write_bytes(urllib.request.urlopen(request, timeout=60).read())
