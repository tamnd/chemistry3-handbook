"""F3, Chapter 4, fig:tru-three-sizes-of-scatter. The acid of one juice in one morning, in one week, in five laboratories."""

from _f3_04 import JUICE, LATER, MEAN, READ, SPREAD, deviation, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (("one morning", "morning", READ), ("five days", "days", LATER), ("five laboratories", "laboratories", SPREAD))


@figure("f3-04-three-sizes-of-scatter", size=(FULL * 0.9, 2.1), aspect="auto", kind="graph",
        alt="Three rows of five dots on an axis from 6.2 to 6.7 grams per litre. In the row of one morning the dots nearly touch, in the "
            "row of five days they spread over 0.18, and in the row of five laboratories over 0.41.")
def three_sizes(c):
    f = ph.Frame(c, (5.93, 6.86), (0, 3))
    c.segment(f(6.17, 0), f(6.68, 0), width=0.6)
    for k in (62, 63, 64, 65, 66):
        c.segment(f(k / 10, 0), f(k / 10, -0.08), width=0.6)
        c.text(f(k / 10, -0.27), f"{k / 10:.1f}", size="footnotesize", pos="center")
    c.text(f(6.42, -0.6), "acid, in g/L", pos="center")
    for i, (words, key, colour) in enumerate(ROWS):
        y, v = 2.75 - 0.97 * i, JUICE[key]
        m, s = mean(v), deviation(v)
        c.text(f(6.15, y - 0.1), words, pos="left", gap=0, color=colour)
        for x in v:
            c.point(f(x, y), color=colour, r=2.8)
        c.segment(f(m - s, y - 0.3), f(m + s, y - 0.3), color=MEAN, width=1.8)
        c.segment(f(m, y - 0.37), f(m, y - 0.23), color=MEAN, width=1.2)
        c.label(f(6.72, y - 0.1), f"s = {s:.3f}" if s < 0.1 else f"s = {s:.2f}", pos="right", color=MEAN)
