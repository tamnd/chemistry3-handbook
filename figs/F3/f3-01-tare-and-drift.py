"""F3, Chapter 1, fig:val-tare-and-drift. A simulated empty pan whose zero walks, with the button "tare" pressed two times."""

import random

from _f3_01 import MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SEED, RATE, NOISE = 1961, 3.0, 0.6                     # drift in mg per minute, and the scatter of one display in mg
random.seed(SEED)
TIMES = [k / 6 for k in range(61)]                     # one display each ten seconds
raw = [RATE * t + random.gauss(0, NOISE) for t in TIMES]
AT = [0, 36]                                           # the displays at which the button is pressed: 0 and 6 minutes
SHOWN = [round(v - raw[AT[1] if k >= AT[1] else AT[0]]) for k, v in enumerate(raw)]
assert SHOWN[0] == SHOWN[36] == 0 and 15 <= SHOWN[35] <= 21 and 9 <= SHOWN[60] <= 15


@figure("f3-01-tare-and-drift", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="The display of an empty pan over ten minutes, in milligrams. It starts at 0 and climbs with small jumps to about 18 after "
            "six minutes. There the button is pressed, and it falls to 0. Then it climbs again, to about 12 after ten minutes.")
def tare_and_drift(c):
    f = ph.Frame(c, (0, 10), (-2, 22))
    f.axes("", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 5, 10, 15, 20), over=(0, 0))
    for a, b in ((0, 36), (36, 61)):
        c.path(f.pts(TIMES[a:b], SHOWN[a:b]), color=READ, width=0.9)
        c.points(f.pts(TIMES[a:b], SHOWN[a:b]), color=READ, r=1.1)
    for t, words in ((0, "tare"), (6, "tare")):
        c.arrow(f(t + 0.75, 5.2 if t else 9.0), f(t + 0.07, 0.8), color=MEAN, width=1.0)
        c.text(f(t + 0.8, 10.2 if not t else 6.6), words, pos="center", color=MEAN)
    c.text(f(0, 23.8), "Display (mg)", pos="right", gap=0)
    c.text(f(5, -6.6), "Time (min)", pos="center")
