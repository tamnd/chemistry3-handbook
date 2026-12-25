"""P7, Chapter 8, fig:wal-donnan-dial. The voltage of a gel against the salt outside."""

import math

from _p7 import CATION, STRUT, page
from _p7_08 import MARK, donnan, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FIXED = -0.10
MARKS = [(c, donnan(FIXED, c)[0]) for c in (0.01, 0.1)]
assert [round(v, 1) for _, v in MARKS] == [-59.4, -12.4]
assert round(donnan(FIXED, 1e-4)[0] - donnan(FIXED, 1e-3)[0]) == -59


@figure("p7-08-donnan-dial", size=(FULL, 2.9), kind="graph",
        alt="The voltage of the gel in millivolts against the salt outside, from 0.0001 to 10 moles per litre, each step a factor of ten. The curve begins at "
            "minus 177 on the left, rises as a straight line, bends near 0.1 and is close to zero from 1 on. Two points: minus 59 at 0.01 and minus 12 at 0.1.")
def dial(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (-4, 1), (-200, 20), box=(1.6, 1.25, 12.7, 6.2))
    f.axes("", "", "", "", xticks=(-4, -3, -2, -1, 0, 1), xticklabels=("0.0001", "0.001", "0.01", "0.1", "1", "10"), yticks=(-200, -150, -100, -50, 0), over=0.12, xat=-200)
    names(c, f, "salt outside, mol/L", "voltage of the gel, mV", down=0.85, up=0.2)
    xs = [-4 + 0.02 * k for k in range(251)]
    f.curve((xs, [donnan(FIXED, 10**x)[0] for x in xs]), color="accent", width=2.2)
    line = [(x, 1000 * 0.025692579 * math.log(10**x / -FIXED)) for x in (-4, -1)]
    c.segment(f(*line[0]), f(*line[1]), color="ink", width=1.0, dash="dashed")
    for s, v in MARKS:
        c.circle(f(math.log10(s), v), 0.1, color=CATION, width=0.6, fill=CATION, layer=MARK)
    c.text(f(-2, MARKS[0][1]), r"$-59$", pos=-30, gap=5)
    c.text(f(-1, MARKS[1][1]), r"$-12$", pos=-40, gap=5)
    c.text(f(-2.6, -137), STRUT + "dashed: a wall for potassium only", pos="right", gap=0)
    c.text(f(-0.5, -40), STRUT + "much salt hides", pos="right", gap=0, color="mutedtext")
    c.text(f(-0.5, -58), STRUT + "the fixed charges", pos="right", gap=0, color="mutedtext")
