"""E1, Chapter 5, fig:tea-exr-points. Four cups in the plane of strength and yield, for a problem."""

from _e1_05 import TEAL, page, say

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

CUPS = {"P": (15, 3.0), "Q": (15, 1.8), "R": (25, 5.0), "S": (25, 3.0)}
AT = {n: (100 * d / 250, 100 * d / g) for n, (g, d) in CUPS.items()}
assert {n: (round(a, 2), round(b)) for n, (a, b) in AT.items()} == {"P": (1.2, 20), "Q": (0.72, 12), "R": (2.0, 20), "S": (1.2, 12)}


@figure("e1-05-problem-four-points", size=(WIDE, 2.4), kind="graph",
        alt="A plane with the strength in percent across and the yield in percent upward. P is at 1.2 and 20, Q at 0.72 and 12, R at 2.0 and 20, S at 1.2 and 12.")
def points(c):
    page(c, WIDE, 2.4)
    f = ph.Frame(c, (0, 2.5), (0, 25), box=(1.0, 0.95, 7.6, 5.2))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=range(0, 26, 5), xticklabels=("0", "0.5", "1.0", "1.5", "2.0", "2.5"))
    say(c, 1.2, 5.75, "yield in percent", pos="right")
    say(c, 7.95, 0.95, "strength", pos="right")
    say(c, 7.95, 0.5, "in percent", pos="right")
    for n, q in AT.items():
        c.circle(f(*q), 0.12, color=TEAL, width=0.8, fill=TEAL)
        say(c, f(*q)[0] + 0.25, f(*q)[1] + 0.25, rf"\textbf{{{n}}}", pos="right")
