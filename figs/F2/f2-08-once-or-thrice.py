"""F2, Chapter 8, fig:dis-once-or-thrice. What stays in the water against E = KV/W, for one part, three parts and endless parts."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def left(e, n):
    return 100 * (1 + e / n) ** -n if n else 100 * math.exp(-e)


assert [round(left(2.7, n), 1) for n in (1, 3)] == [27.0, 14.6] and [round(left(9, n), 1) for n in (1, 3)] == [10.0, 1.6]


@figure("f2-08-once-or-thrice", size=(WIDE, 2.8), kind="graph",
        alt="Three falling curves on a logarithmic scale from 100 percent. At 2.7 on the horizontal axis the curve for one part is at 27.0 percent and the curve for three parts at 14.6. "
            "At 9 they are at 10.0 and 1.6 percent. The curve for endless parts is a straight line below both.")
def once(c):
    f = ph.Frame(c, (0, 10.5), (-0.35, 2), box=(0, 0, 8.4, 5.0))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 1, 2), xticklabels=("0", "2", "4", "6", "8", "10"), yticklabels=("1", "10", "100"))
    c.text(f(0, 2) + (0.2, 0.25), "left in the water, \\%", pos="right")
    c.text(f(10.5, -0.35) + (0, -0.75), "$KV/W$", pos="left")
    for n, col, at, name in ((1, "series1", 6.2, "one part"), (3, "series2", 6.2, "three parts"), (0, "muted", 3.4, "endless parts")):
        top = 10.4 if n else 5.3
        c.curve([f(top * i / 60, math.log10(left(top * i / 60, n))) for i in range(61)], color=col, width=1.4)
        c.text(f(at, math.log10(left(at, n))), name, pos="above right" if n else "below left", color=col if n else "ink")
    for e in (2.7, 9.0):
        for n, col in ((1, "series1"), (3, "series2")):
            y = left(e, n)
            c.circle(f(e, math.log10(y)), 0.1, fill=col, color=col)
            c.text(f(e, math.log10(y)), f"{y:.1f}", pos="above right" if n == 1 or e < 5 else "below left", size="footnotesize")
