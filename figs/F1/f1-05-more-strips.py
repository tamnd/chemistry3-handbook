"""F1, Chapter 5, fig:are-more-strips. The gap between the low sum and the high sum, pushed into one column.

The still picture of interactive/ice-strips.
"""

from _f1_05 import AREA, CURVE, GAP, cut, sums

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-more-strips", size=(FULL, 2.45), kind="graph",
        alt="Three times the heat capacity of ice from 20 to 270 kelvin, with 5, 10 and 25 strips. On top of each strip a box shows "
            "the gap between the low and the high sum. To the right of each picture the boxes stand on top of each other in one "
            "column. All three columns have the same height, and with more strips the column is thinner: 1767, 884 and 353 joules.")
def more_strips(c):
    for i, (n, words) in enumerate(((5, "1767 J"), (10, "884 J"), (25, "353 J"))):
        points = cut(n)
        low, high = sums(points)
        assert f"{high - low:.0f} J" == words
        f = ph.Frame(c, (20, 330), (0, 40), box=(5.35 * i, 0, 5.35 * i + 4.8, 4.8))
        for p, q in zip(points, points[1:], strict=False):
            c.polygon([f(p[0], 0), f(q[0], 0), f(q[0], p[1]), f(p[0], p[1])], fill=tint(AREA, 0.65), color="none", width=0)
            for x in (p[0], 278):                      # the box on its strip, and the same box in the column
                c.polygon([f(x, p[1]), f(x + q[0] - p[0], p[1]), f(x + q[0] - p[0], q[1]), f(x, q[1])],
                          fill=tint(GAP, 0.45), color=GAP, width=0.4)
        c.path([f(20, 0), f(270, 0)], width=0.9)
        c.path([f(20, 0), f(20, 41)], width=0.9)
        c.path([f(t, h) for t, h in cut(50)], color=CURVE, width=1.3)
        c.text(f(20, 0), "20 K", pos="below", gap=4)
        c.text(f(262, 0), "270 K", pos="below", gap=4)
        c.text(f(28, 37), f"{n} strips", pos="right", gap=0)
        c.text(f(28, 31.5), f"gap {words}", pos="right", gap=0, color=GAP)
