"""F1, Chapter 10, fig:wav-prob-tone. A tone to read."""

import math

from _f1_10 import FIRST, TURN

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def tone(t):
    return 1.5 * math.cos(TURN * 2.5 * t - math.pi / 4)


assert abs(tone(0.05) - 1.5) < 1e-12 and abs(tone(0.45) - 1.5) < 1e-12


@figure("f1-10-prob-tone", size=(WIDE, 2.4), kind="graph",
        alt="A wave on a grid with the time from 0 to 1 ms. Its crests are at 0.05, 0.45 and 0.85 ms and have the height 1.5 mV.")
def prob_tone(c):
    f = ph.Frame(c, (0, 1), (-2, 2), box=(0, 0, 9.2, 4.2))
    for k in range(21):
        c.segment(f(k / 20, -2), f(k / 20, 2), color="muted", width=0.6 if k % 4 == 0 else 0.25)
    for k in range(-4, 5):
        c.segment(f(0, k / 2), f(1, k / 2), color="muted", width=0.6 if k % 2 == 0 else 0.25)
    f.axes("t", "s", "ms", "mV", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-2, -1, 0, 1, 2), over=(0.3, 0.3), grid=False)
    c.curve(f.fn(tone, n=300), color=FIRST, width=1.6)
    c.view(-0.8, 10.7, -0.7, 5.0)
