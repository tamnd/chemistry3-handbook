"""F3, Chapter 10, fig:odd-looks-better. What the closest two of three seem to say about the scatter, and what is true."""

import math

from _f3_10 import FAR, READ, near

from chb.figlib import FULL, figure

SEEM = 0.4159          # the standard deviation from the closest two, root of the mean square (Lieblein 1952, Table 1b)
assert near(math.sqrt(0.4535 ** 2 + 0.3746 ** 2) / math.sqrt(2), SEEM, 4)       # from the mean and the scatter of the gap
ROWS = ((("scatter of one reading", SEEM, 1.0)), ("scatter of the answer", SEEM / math.sqrt(2), 0.7986))


@figure("f3-10-looks-better", size=(FULL, 1.75), kind="graph",
        alt="Two pairs of bars. The scatter of one reading: the report says 0.42, the truth is 1.00. The scatter of the answer: the report says "
            "0.29, the truth is 0.80.")
def looks_better(c):
    for k, (words, seem, true) in enumerate(ROWS):
        y = -1.55 * k
        for j, (v, colour, who) in enumerate(((seem, FAR, "in the report"), (true, READ, "in truth"))):
            yy = y - 0.52 * j
            c.polygon([(0, yy), (6.2 * v, yy), (6.2 * v, yy + 0.42), (0, yy + 0.42)], fill=colour, color=colour, width=0.3)
            c.text((6.2 * v + 0.15, yy + 0.21), f"{v:.2f} {who}", pos="right", color=colour, gap=0)
        c.text((-0.2, y - 0.05), words, pos="left", gap=0)
    c.segment((0, -2.2), (0, 0.55), width=0.6)
    assert near(SEEM / math.sqrt(2), 0.29, 2)
