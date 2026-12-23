"""F2, Chapter 5, fig:mak-lab-syrup. One litre of water with more and more sugar: the careless and the true concentration, and how wrong the first one is."""

import csv
from pathlib import Path

from _f2_05 import GOOD, PUSH

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROOT = Path(__file__).resolve().parents[2]
ROWS = [(float(r["sugar_percent"]), float(r["density_g_ml"]))
        for r in csv.DictReader(line for line in (ROOT / "data/F2/sugar-densities/extract/densities.csv").read_text().splitlines() if line[0] != "#")]
WATER, MOLE = 998.234, 342.3
POINTS = []
for w, rho in ROWS:
    m = WATER * w / (100 - w)
    v = (m + WATER) / rho / 1000
    POINTS.append((m, m / MOLE, m / MOLE / v, 100 * (1 - 1 / v)))
assert len(POINTS) == 14 and abs(POINTS[5][2] - 0.806) < 0.001 and abs(POINTS[-1][3] - 53.8) < 0.1


@figure("f2-05-lab-syrup", size=(FULL, 3.1), panels=2, kind="graph",
        alt="Left: concentration against the mass of sugar in one litre of water, up to 1854 grams. The careless value goes up in a straight line to 5.4 moles per litre, and the true value "
            "bends down and ends at 2.5. Right: how much too weak the solution is, in percent, against the careless value. The dots climb from 0 to 54 percent and lie on a smooth curve. A cross for salt lies at 1 mole and 1.8 percent.")
def syrup(a, b):
    a.caption = "two concentrations"
    f = ph.Frame(a, (0, 1950), (0, 5.9), box=(0, 0, 7.0, 4.8))
    a.text((3.5, -0.75), "grams of sugar in 1 L of water", pos="below")
    f.axes("", r"\text{concentration (mol/L)}", "", "", xticks=(0, 500, 1000, 1500), yticks=(0, 1, 2, 3, 4, 5))
    for k, colour in ((1, PUSH), (2, GOOD)):
        a.path([f(p[0], p[k]) for p in POINTS], color=colour, width=1.2)
        for p in POINTS:
            a.circle(f(p[0], p[k]), 0.07, fill=colour, color=colour)
    a.text(f(1250, 4.4), "careless", pos="left", color=PUSH, gap=4)
    a.text(f(1450, 1.75), "true", pos="below", color=GOOD, gap=0)
    b.caption = "how much too weak"
    f = ph.Frame(b, (0, 5.8), (0, 60), box=(0, 0, 7.0, 4.8))
    b.text((3.5, -0.75), "careless concentration, mol/L", pos="below")
    f.axes("", r"\text{mistake (\%)}", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 10, 20, 30, 40, 50))
    room = 0.62 * MOLE / 1000
    b.path([f(x / 20, 100 * room * x / 20 / (1 + room * x / 20)) for x in range(113)], color="muted", width=1.0)
    for p in POINTS:
        b.circle(f(p[1], p[3]), 0.08, fill=GOOD, color=GOOD)
    x, y = f(1, 1.8)
    for s in (-1, 1):
        b.segment((x - 0.12, y - 0.12 * s), (x + 0.12, y + 0.12 * s), color=PUSH, width=1.3)
    b.text((x + 0.1, y + 0.02), "1 mol of salt", pos="right", color=PUSH, gap=4)
    b.text(f(2.6, 32), "sugar", pos="below right", color=GOOD, gap=4)
