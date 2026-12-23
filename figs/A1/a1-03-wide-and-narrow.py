"""A1, Chapter 3, fig:std-wide. How far the values of four certificates reach, on a scale in steps of ten."""

import math

from _a1_03 import INDICATOR, SALT, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (("dichromate, 136f", 0.0044, "0.0044 \\%"), ("phthalate, 84L", 0.0076, "0.0076 \\%"), ("table salt, 919b", 0.020, "0.020 \\%"),
        ("buffer salts, 186g", 100 * (10 ** 0.010 - 1), "2.3 \\%, from 0.010 in pH"))
assert round(ROWS[3][1], 1) == 2.3 and round(ROWS[3][1] / 0.0076, -2) == 300


@figure("a1-03-wide-and-narrow", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Four bars on a scale from 0.001 to 10 percent in steps of ten. Dichromate 0.0044 percent, phthalate 0.0076 percent, table salt 0.020 percent, and the buffer salts 2.3 percent in "
            "the activity of the hydrogen ions, from 0.010 in pH.")
def wide(c):
    page(c, FULL, 2.1)
    f = ph.Frame(c, (-3, 1), (0, 4), box=(3.4, 1.05, 12.9, 5.0))
    f.axes("", "", "", "", xticks=(-3, -2, -1, 0, 1), xticklabels=("0.001", "0.01", "0.1", "1", "10"), yticks=(), grid=True)
    for j, (name, u, words) in enumerate(ROWS):
        y, ink = 3.5 - j, INDICATOR if j == 3 else SALT
        p, q = f(-3, y - 0.28), f(math.log10(u), y + 0.28)
        c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=tint(ink, 0.65), color=ink, width=1.0)
        c.text((3.25, f(0, y)[1]), STRUT + name, pos="left")
        if j == 3:
            c.text((q[0] - 0.12, f(0, y)[1]), STRUT + words, pos="left")
        else:
            c.text((q[0] + 0.12, f(0, y)[1]), STRUT + words, pos="right")
    c.text((12.9, 0.28), STRUT + "$\\pm$ as a part of the value, \\%", pos="left", color="mutedtext")
