"""P7, Chapter 6, fig:ent-what-is-left-over. The rest after a line and after a curve of second degree."""

from _p7 import measured, page
from _p7_06 import CURVE, LINE, POINTS, at, graph, say

from chb.figlib import FULL, figure

BOW = {t: v - at(LINE, t) for t, v in POINTS.items()}
FLAT = {t: v - at(CURVE, t) for t, v in POINTS.items()}
assert (round(min(BOW.values()), 1), round(max(BOW.values()), 1)) == (-1.7, 0.9) and max(map(abs, FLAT.values())) < 0.12


@figure("p7-06-what-is-left-over", size=(FULL, 2.7), kind="graph",
        alt="What is left of thirteen voltages after a fit, from 0 to 60 degrees Celsius. After a straight line: open dots on a bow, from -1.7 millivolts at 0 over 0.9 near 30 to -1.6 at 60. "
            "After a curve of second degree: full dots close to zero.")
def rest(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 60), (-2, 1.5), (1.7, 1.25, 12.6, 5.95), (0, 10, 20, 30, 40, 50, 60), (-2, -1, 0, 1), "temperature, °C", "voltage minus fit, mV", yl=["−2", "−1", "0", "1"])
    c.segment(f(0, 0), f(60, 0), width=1.0)
    f.curve(lambda t: at(CURVE, t) - at(LINE, t), 0, 60, width=1.1, dash="dashed", color="accent")
    for t, v in BOW.items():
        c.circle(f(t, v), 0.08, color="accent", fill="#FFFFFF", width=1.1)
    measured(c, [f(t, v) for t, v in FLAT.items()])
    say(c, f(30, 1.25), "after a straight line", pos="center", gap=0, color="accent")
    say(c, f(30, -0.4), "after a curve of second degree", pos="center", gap=0)
