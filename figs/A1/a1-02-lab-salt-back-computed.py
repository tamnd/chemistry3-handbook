"""A1, Chapter 2, fig:sep-lab-computed. The salt that plates A and B should show when the sand keeps 6 mL."""

from _a1_02 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.0
SALT, KEEP, ERR = 5.00, 6.0, 0.05
A = SALT * (1 - KEEP / 60)
B = SALT * (1 - KEEP / 20 * (KEEP / (KEEP + 20)) ** 2)
assert round(A, 2) == 4.50 and round(B, 2) == 4.92 and round(100 * B / SALT, 1) == 98.4


@figure("a1-02-lab-salt-back-computed", size=(FULL, H), aspect="auto", kind="graph",
        alt="Salt that comes back, in grams, on a line from 4.3 to 5.0. Plate A, one wash with 60 millilitres: 4.50. Plate B, three washes with 20 millilitres: 4.92. Each has a bar of 0.05 to both "
            "sides, and the bars are far apart. A dashed line stands at 5.00, all of the salt.")
def computed(c):
    page(c, FULL, H)
    f = ph.Frame(c, (4.3, 5.05), (0, 3), box=(3.3, 1.15, 12.6, 4.4))
    f.axes("", "", "", "", xticks=(4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0), xticklabels=("4.3", "4.4", "4.5", "4.6", "4.7", "4.8", "4.9", "5.0"), yticks=(), grid=True)
    c.text((7.9, 0.3), STRUT + "salt that comes back, g", color="mutedtext")
    c.segment(f(SALT, 0), f(SALT, 3), color="muted", width=1.2, dash="dashed")
    c.text((f(SALT, 3)[0], 4.75), STRUT + "all of it", color="mutedtext")
    for y, v, t in ((2.1, A, "A: one wash, 60 mL"), (0.9, B, "B: three times 20 mL")):
        c.segment(f(v - ERR, y), f(v + ERR, y), color=ANALYTE, width=1.6)
        for d in (-ERR, ERR):
            p = f(v + d, y)
            c.segment((p[0], p[1] - 0.13), (p[0], p[1] + 0.13), color=ANALYTE, width=1.6)
        c.circle(f(v, y), 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
        p = f(v, y)
        c.text((p[0], p[1] + 0.42), STRUT + f"{v:.2f}", color=ANALYTE)
        c.text((3.1, p[1]), STRUT + t, pos="left")
