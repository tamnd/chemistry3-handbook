"""P2, Chapter 5, fig:far-larson-one-side. The constants of the reader against the printed ones, for two gases."""

from _p2_05 import BACKWARD
from _p2_05_lab import OFF, TRUE

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p2-05-larson-one-side", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Two rows of 28 points each on a scale of percent from minus 1.5 to plus 1. The upper row, for a gas of one part nitrogen "
            "and three hydrogen, lies wholly between minus 1.0 and minus 0.5. The lower row, for the gas with argon, lies "
            "on both sides of zero, between minus 0.2 and plus 0.6.")
def larson_one_side(c):
    f = pl.Frame(c, (-1.5, 1.0), (0, 10), box=(0, 0, 20, 8))
    f.axes("\\mathrm{difference}", "", "percent", xticks=(-1.5, -1, -0.5, 0, 0.5, 1), yticks=(), over=(0.8, 0))
    c.segment(f(0, 0), f(0, 10), color="ink", width=1.0)
    for values, y, col, word in ((OFF, 7.4, BACKWARD, "3 hydrogen to 1 nitrogen"), (TRUE, 2.6, "accent", "the gas that they had")):
        seen = {}
        for v in sorted(values.values()):              # points that would cover each other go up in a pile
            k = round(v / 0.05)
            seen[k] = seen.get(k, -1) + 1
            c.point(f(0.05 * k, y - 1.6 + 0.56 * seen[k]), r=1.9, color=col)
        c.text(f(-1.45 if y < 5 else 0.06, y), word, pos="right", gap=0, color=col)
