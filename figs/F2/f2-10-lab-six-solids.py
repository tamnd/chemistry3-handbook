"""F2, Chapter 10, fig:mel-lab-six-solids. All values of the data lab, one row for each solid, from data/F2/melting-points/extract/values.csv."""

import collections
import csv

from _f2_04 import STEEL
from _f2_10 import MELT, STRANGER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open("data/F2/melting-points/extract/values.csv", newline="", encoding="utf-8") as g:
    ROWS = [(r["substance"], float(r["low_c"]), float(r["high_c"])) for r in csv.DictReader(g)]
ORDER = ("benzoic acid", "cinnamic acid", "urea", "salicylic acid", "aspirin", "sucrose")
SPREAD = {n: max(h for s, _, h in ROWS if s == n) - min(lo for s, lo, _ in ROWS if s == n) for n in ORDER}
assert len(ROWS) == 75 and [round(SPREAD[n]) for n in ORDER] == [2, 2, 4, 4, 7, 28]


@figure("f2-10-lab-six-solids", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Six rows of marks over a scale from 115 to 195 degrees Celsius. Benzoic acid lies close to 122, cinnamic acid at 133, urea from 132 to 136, salicylic acid from 157 to 161. "
            "Aspirin has a high stack at 135 and single marks up to 142. Sucrose spreads from 160 to 188 degrees.")
def six(c):
    f = ph.Frame(c, (115, 195), (0, 6.15))
    f.axes(r"\text{melting point / °C}", "", xticks=list(range(120, 191, 10)), yticks=[], over=(3, 0.2))
    for i, name in enumerate(ORDER):
        base = 5 - i + 0.1
        colour = STRANGER if name in ("aspirin", "sucrose") else MELT
        c.segment(f(115, base - 0.1), f(195, base - 0.1), color=STEEL, width=0.4)
        high = collections.Counter()
        bars = 0
        for _, lo, hi in sorted(r for r in ROWS if r[0] == name):
            if hi > lo:
                bars += 1
                y = base + 0.96 - 0.11 * bars
                c.segment(f(lo, y), f(hi, y), color=colour, width=1.8)
                continue
            k = round(lo)
            f.point(k, base + 0.03 + 0.054 * high[k], color=colour, r=1.5)
            high[k] += 1
        side = {"sucrose": (150, "left"), "aspirin": (150, "right"), "salicylic acid": (166, "right"), "urea": (142, "right"), "cinnamic acid": (142, "right"), "benzoic acid": (130, "right")}[name]
        c.text(f(side[0], base + 0.35), f"{name}, {SPREAD[name]:.0f} °C apart", pos=side[1], gap=0, size="small", color=colour)
