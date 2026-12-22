"""F1, Chapter 2, fig:lgs-prob-background. A decay with a constant background, on ordinary and on semi-logarithmic paper."""

import math

from _f1_02 import BLUE, RED, lg, log_lines

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TIMES = (0, 5, 10, 15, 20, 25, 30, 40, 50)
COUNTS = [800 * 2 ** (-t / 5) + 40 for t in TIMES]
SEEN = (840, 440, 240, 140, 90, 65, 52, 43, 41)
assert all(abs(a - b) <= 0.5 for a, b in zip(COUNTS, SEEN, strict=True))
assert [round(math.log(n - 30), 2) for n in SEEN[:8]] == [6.70, 6.02, 5.35, 4.70, 4.09, 3.56, 3.09, 2.56]
assert [round(math.log(n - 45), 2) for n in SEEN[:7]] == [6.68, 5.98, 5.27, 4.55, 3.81, 3.00, 1.95]


@figure("f1-02-prob-background", size=(FULL, 2.7), kind="graph",
        alt="The same nine counts twice against the time to 50 minutes. On ordinary paper they fall steeply and then run level near 40 counts per "
            "minute. On semi-logarithmic paper they fall like a line until 15 minutes, bend, and become level near 40.")
def prob_background(c):
    f = ph.Frame(c, (0, 52), (0, 900), box=(0, 0, 7.8, 8.2))
    f.axes("t", r"\text{counts per minute}", r"\mathrm{min}", "", xticks=(0, 20, 40), yticks=(0, 400, 800), over=0.25)
    c.points([f(*p) for p in zip(TIMES, SEEN, strict=True)], color=RED, r=3.0)
    g = ph.Frame(c, (0, 52), (1, 3), box=(12.2, 0, 20.0, 8.2))
    log_lines(c, g, 1, 3)
    g.axes("t", r"\text{counts per minute}", r"\mathrm{min}", "", xticks=(0, 20, 40), yticks=(1, 2, 3), yticklabels=("10", "100", r"1{,}000"), over=0.25)
    c.points([g(t, lg(n)) for t, n in zip(TIMES, SEEN, strict=True)], color=BLUE, r=3.0)
