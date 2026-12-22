"""F1, Chapter 7, fig:req-daughter-follows. Both activities on a column that nobody washes, on an axis of powers of ten."""

import math

from _f1_07 import A, B, BRANCH, HALF_MO, K1, K2, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def mother(t):
    return 100 * math.exp(-K1 * t)


def daughter(t):
    """k2 N2 in percent of the first k1 N1."""
    return 100 * BRANCH * K2 / K1 * middle(t, K1, K2)


assert round(daughter(200) / mother(200), 3) == 0.964 and round(daughter(top(K1, K2)) / mother(top(K1, K2)), 3) == 0.876
assert round(daughter(top(K1, K2))) == 69 and round(100 * math.exp(-K2 * 48), 1) == 0.4 and round(math.log(2) / K1) == round(HALF_MO) == 66
CUT = 72
assert round(daughter(CUT)) == 45


@figure("f1-07-daughter-follows", size=(FULL, 3.0), kind="graph",
        alt="Activity from 5 to 100 percent on an axis of powers of ten, against the time from 0 to 168 hours. The line of the molybdenum falls straight. The curve of the technetium rises steeply, "
            "comes close to it from below and runs beside it. A dashed line leaves the curve at 72 hours and falls much more steeply.")
def daughter_follows(c):
    f = ph.Frame(c, (0, 168), (math.log10(5), 2), box=(0, 0, 13.6, 6.8))
    log = math.log10
    f.axes("t", "", "h", "", xticks=(0, 24, 48, 72, 96, 120, 144, 168), yticks=[log(v) for v in (5, 10, 20, 50, 100)], yticklabels=("5", "10", "20", "50", "100"), over=0.3)
    c.curve(f.fn(lambda t: log(mother(t))), color=A, width=1.8)
    start = next(t / 100 for t in range(1, 1000) if daughter(t / 100) >= 5)
    c.curve(f.fn(lambda t: log(daughter(t)), start, 168, n=400), color=B, width=1.8)
    last = CUT + math.log(daughter(CUT) / 5) / K2
    c.curve(f.fn(lambda t: log(daughter(CUT) * math.exp(-K2 * (t - CUT))), CUT, last), color=B, width=1.4, dash="dashed")
    c.points([f(CUT, log(daughter(CUT)))], color=B, r=3)
    c.text(f(38, log(84)), "molybdenum-99", pos="right", gap=0, color=A)
    c.text(f(9, log(26)), "technetium-99m", pos="right", gap=0, color=B)
    c.text((14.1, f(168, log(17))[1] + 0.35), "with the molybdenum:", pos="right", gap=0)
    c.text((14.1, f(168, log(17))[1] - 0.35), "half in 66 h", pos="right", gap=0, color=B)
    c.text((f(last, 1)[0] + 0.2, 1.45), "taken off:", pos="right", gap=0)
    c.text((f(last, 1)[0] + 0.2, 0.7), "half in 6 h", pos="right", gap=0, color=B)
    c.text((0.1, 7.55), "activity, percent of the molybdenum at the start", pos="right", gap=0)
    c.view(-1.0, 19.9, -1.1, 7.9)
