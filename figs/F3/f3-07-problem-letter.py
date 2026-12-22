"""F3, Chapter 7, fig:rep-problem-letter. A bell at 51 with the width 2 mg/L, and a limit of 50."""

from _f3_07 import MEAN, READ, bell, inside, ruler

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert round(100 * inside(0.5)) == 69


@figure("f3-07-problem-letter", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A bell over an axis from 44 to 58 milligrams of nitrate per litre, with its top at 51. An upright line marks the limit at 50, a "
            "little to the left of the top.")
def letter(c):
    f = ph.Frame(c, (44, 58), (0, 0.23))
    ruler(c, f, [44, 46, 48, 50, 52, 54, 56, 58])
    c.path([f(44 + 0.1 * i, bell(44 + 0.1 * i, 51, 2)) for i in range(141)], color=READ, width=1.5)
    c.path([f(50, 0), f(50, 0.215)], color=MEAN, width=1.2)
    c.text(f(49.8, 0.215), "limit", pos="left", gap=0, color=MEAN)
    c.text(f(51, -0.052), "nitrate in mg/L", gap=0)
