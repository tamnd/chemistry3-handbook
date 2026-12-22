"""P2, Chapter 2, fig:sol-split. The table of the simulation mix-ions: 75 mL in all, and each way to split it."""

import math
import os

from _p2_02 import BASE, SOLID

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_t = pl.read_table(os.path.join(ROOT, "sims", "P2", "mix-ions", "out", "split.csv"))
V, CHALK, CA, CO3 = _t["v_calcium_mL"], _t["chalk_g"], _t["calcium_mol_per_L"], _t["carbonate_mol_per_L"]
AT = {round(float(v), 1): k for k, v in enumerate(V)}
TOP, EX = AT[37.5], AT[50.0]
assert max(CHALK) == CHALK[TOP] and round(float(CHALK[TOP]), 3) == 0.375 and round(float(CHALK[EX]), 3) == 0.250
assert abs(CA[TOP] - CO3[TOP]) < 1e-9 and round(float(CA[TOP]) * 1e5, 1) == 7.0 and round(float(CO3[EX]) * 1e7, 1) == 1.5
assert 18.5 < CO3[TOP] / CO3[AT[38.0]] < 19.5
CALCIUM = "#2F7FA8"        # calcium is pale in the other drawings, too pale for a line


@figure("p2-02-split", size=(FULL, 2.5), panels=2, kind="graph",
        alt="Left: grams of chalk against millilitres of calcium chloride out of 75. The line rises from zero to 0.375 at "
            "37.5 millilitres and falls to zero at 75; the point at 50 has 0.250. Right: the calcium and the carbonate "
            "that stay in the water, on a log axis. One is large where the other is tiny, and they cross at 37.5.")
def split(a, b):
    f = pl.Frame(a, (0, 75), (0, 0.4), box=(0, 0, 5.5, 4.4))
    f.axes("", "\\text{chalk}", yunit="g", xticks=[0, 25, 37.5, 50, 75], yticks=[0, 0.125, 0.25, 0.375],
           xticklabels=["0", "25", "", "50", "75"], yticklabels=["0", "0.125", "0.250", "0.375"])
    a.path([f(v, m) for v, m in zip(V, CHALK)], color=SOLID, width=1.4)
    a.circle(f(50, CHALK[EX]), 0.11, color=None, fill="ink")
    a.text(f(51.5, 0.272), "the example", pos="right", gap=0)
    g = pl.Frame(b, (0, 75), (-7.8, 0), box=(0, 0, 5.5, 4.4))
    g.axes("", "c", yunit="mol/L", xticks=[0, 25, 37.5, 50, 75], xticklabels=["0", "25", "", "50", "75"],
           yticks=[-7, -5, -3, -1], yticklabels=["10^{-7}", "10^{-5}", "10^{-3}", "10^{-1}"])
    for c, colour in ((CA, CALCIUM), (CO3, BASE)):
        b.path([g(v, math.log10(q)) for v, q in zip(V, c) if q > 10 ** -7.8], color=colour, width=1.4)
    b.text(g(4, -2.0), "carbonate", pos="right", gap=0, color=BASE)
    b.text(g(72, -2.0), "calcium", pos="left", gap=0, color=CALCIUM)
    for c in (a, b):
        c.text((2.75, -1.15), "calcium chloride (mL)")
