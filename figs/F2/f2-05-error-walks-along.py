"""F2, Chapter 5, fig:mak-error-walks. The error after each step of a row, for a steady lean of 1 percent and for the limits of good glass."""

import math

from _f2_05 import GOOD, PUSH

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LEAN = [100 * (1 - 0.99 ** n) for n in range(5)]
ONE = math.hypot(100 * 0.02 / 10, 100 * 0.08 / 100)
LIMIT = [ONE * math.sqrt(n) for n in range(5)]
assert abs(LEAN[3] - 2.97) < 0.01 and abs(ONE - 0.215) < 0.001 and abs(LIMIT[3] - 0.373) < 0.001


@figure("f2-05-error-walks-along", size=(WIDE, 2.7), kind="graph",
        alt="Error in percent against the number of steps from 0 to 4. The upper line goes up evenly, 1 percent for each step, to 3.9 percent. The lower one starts at 0.22 percent and "
            "climbs less and less, to 0.43 percent.")
def walks(c):
    f = ph.Frame(c, (0, 4.9), (0, 4.4), box=(0, 0, 8.0, 5.0))
    f.axes(r"\text{step}", r"\text{error (\%)}", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 1, 2, 3, 4))
    for ys, colour, words, where in ((LEAN, PUSH, "the same slip each time", (2.35, 3.2)), (LIMIT, GOOD, "good glass", (2.6, 0.62))):
        c.path([f(n, y) for n, y in enumerate(ys)], color=colour, width=1.4)
        for n, y in enumerate(ys):
            if n:
                c.circle(f(n, y), 0.09, fill=colour, color=colour)
        c.text(f(*where), words, color=colour, pos="above left" if ys is LEAN else "above", gap=0)
        c.text(f(4.08, ys[4]), "3.9" if ys is LEAN else "0.43", pos="right", color=colour)
