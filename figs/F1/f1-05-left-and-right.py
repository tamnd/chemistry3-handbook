"""F1, Chapter 5, fig:are-left-and-right. Five strips with the heights at the left ends and at the right ends."""

from _f1_05 import AREA, CURVE, GAP, cut, sums

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-left-and-right", size=(FULL, 2.7), kind="graph",
        alt="Twice the heat capacity of ice from 20 to 270 kelvin with five strips of 50 kelvin. On the left the strips stay under "
            "the curve, and their sum is 4349 joules. On the right they stand above it, and their sum is 6116 joules.")
def left_and_right(c):
    points = cut(5)
    totals = sums(points)
    for i, (hue, words) in enumerate(((AREA, "too small: 4349 J"), (GAP, "too large: 6116 J"))):
        assert f"{totals[i]:.0f} J" in words
        f = ph.Frame(c, (0, 280), (0, 42), box=(7.9 * i, 0, 7.9 * i + 7.0, 5.8))
        for p, q in zip(points, points[1:], strict=False):
            h = (p, q)[i][1]
            c.polygon([f(p[0], 0), f(q[0], 0), f(q[0], h), f(p[0], h)], fill=tint(hue, 0.6), color=hue, width=0.8)
        f.axes("", "", "", "", xticks=(20, 70, 120, 170, 220, 270), yticks=(0, 10, 20, 30, 40),
               yticklabels=("0", "10", "20", "30", "40") if i == 0 else [""] * 5, over=0.3)
        c.path([f(20 + 5 * k, h) for k, (_, h) in enumerate(cut(50))], color=CURVE, width=1.6)
        c.points([f(*(p if i == 0 else q)) for p, q in zip(points, points[1:], strict=False)], color=hue, r=2.2)
        c.text(f(14, 37.5), words, pos="right", color=hue, gap=0)
    c.text((0.1, 6.5), "heat capacity (J/K)", pos="right", gap=0)
    c.text((14.9, -1.25), "temperature (K)", pos="left", gap=0)
