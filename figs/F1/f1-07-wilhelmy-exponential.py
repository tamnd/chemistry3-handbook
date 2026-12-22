"""F1, Chapter 7, fig:req-wilhelmy. The sugar of 1850 with an exponential from its first two hours, and the differences."""

import math

from _f1_04 import END, T, TURN
from _f1_07 import A, B

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LEFT = [(float(t), 100 * (float(a) - END) / (float(TURN[0]) - END)) for t, a in zip(T, TURN)]     # percent of the sugar
FIRST = [(t, math.log(s / 100)) for t, s in LEFT if t <= 120]
K = -sum(t * y for t, y in FIRST) / sum(t * t for t, _ in FIRST)     # the best line of the logarithm through the start
REST = {t: s - 100 * math.exp(-K * t) for t, s in LEFT}
assert round(K, 5) == 0.00315 and len(FIRST) == 9
assert [round(REST[t], 1) for t in (60, 120, 240, 390, 510, 630)] == [0.3, -0.3, -1.0, -3.6, -2.4, -0.7]
assert [round(100 * math.exp(-K * t), 1) for t in (60, 120, 240, 390, 510, 630)] == [82.8, 68.6, 47.0, 29.3, 20.1, 13.8]
_left = dict(LEFT)
assert [round(math.log(_left[a] / _left[b]) / (b - a), 4) for a, b in ((240, 330), (450, 630))] == [0.0038, 0.0028]


@figure("f1-07-wilhelmy-exponential", size=(FULL, 3.5), kind="graph",
        alt="Above: twenty readings of the sugar that is left, from 100 percent down to 13 percent after 630 minutes, with a falling curve. "
            "Between 270 and 570 minutes the readings lie a little below it. Below: the differences, near zero for four hours, down to "
            "minus 3.6 at 390 minutes and back to minus 0.7.")
def wilhelmy_exponential(c):
    f = ph.Frame(c, (0, 660), (0, 105), box=(0, 3.9, 18.4, 9.4))
    f.axes("", "", "", "", xticks=range(0, 661, 60), xticklabels=[""] * 12, yticks=(0, 25, 50, 75, 100), over=0.25)
    c.text((0.35, 9.7), "sugar left, percent", pos="right", gap=0)
    c.curve(f.fn(lambda t: 100 * math.exp(-K * t)), color=A, width=1.5)
    g = ph.Frame(c, (0, 660), (-4.5, 1.5), box=(0, 0, 18.4, 2.9))
    c.path([g(0, -4.5), g(0, 1.9)], width=0.7)
    c.path([g(0, 0), g(660, 0)], color=A, width=1.2)
    for y in (-4, -2, 0):
        c.segment(g(-4, y), g(4, y), width=0.6)
        c.label(g(-5, y), f"{y}".replace("-", "-"), pos="left", gap=1.5, size="footnotesize")
    for t in range(60, 601, 60):
        c.segment(g(t, -0.12), g(t, 0.12), width=0.6)
        c.label(g(t, -4.5), str(t), pos="below", gap=1.5, size="footnotesize")
    c.text(g(662, -4.75), "min", pos="below", gap=1.5)
    c.text((0.35, 3.15), "difference", pos="right", gap=0)
    for t, s in LEFT:
        early = t <= 120
        c.segment(g(t, 0), g(t, REST[t]), color=B, width=0.7)
        for p in (f(t, s), g(t, REST[t])):
            c.circle(p, 0.11, width=1.0, color=B, fill=B if early else "white")
    for t, words in ((15, "15.5 °C"), (330, "18 °C"), (630, "14.5 °C")):
        c.text(f(max(t, 45), _left[t] + (15 if t > 15 else 2)), words, pos="right" if t == 15 else "above", gap=0, color="muted")
    c.view(-1.0, 19.6, -0.9, 10.2)
