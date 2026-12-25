"""A3, Chapter 6, fig:flm-levels. Ten thousand sodium atoms at 2,500 K on two levels."""

from _a3 import ANALYTE, page
from _a3_06 import GLOW, atom, share, step, words
from _a3_numbers import SODIUM

from chb.figlib import WIDE, figure

H = 2.7
MEAN = sum(SODIUM) / 2
UP = 10000 * share(MEAN, 2500)
assert 1.5 < UP < 2
assert round(step(MEAN), 2) == 2.10


@figure("a3-06-boltzmann-in-a-flame", size=(WIDE, H), kind="energy-profile",
        alt="Two levels with an arrow of 2.10 electronvolts between them. On the lower one lie one hundred points, each for one hundred atoms. Over the upper one there are one or two single atoms.")
def levels(c):
    page(c, WIDE, H)
    c.segment((1.6, 1.0), (7.2, 1.0), color="ink", width=2.0)
    c.segment((1.6, 4.95), (7.2, 4.95), color="ink", width=2.0)
    for k in range(100):
        c.circle((1.95 + 0.255 * (k % 20), 1.2 + 0.25 * (k // 20)), 0.09, n=16, fill=ANALYTE, color=ANALYTE, width=0.4)
    atom(c, 4.1, 5.25, 0.06, bright=True)
    atom(c, 5.0, 5.25, 0.06, open_=True)
    c.arrow((0.95, 1.0), (0.95, 4.95), color=GLOW, width=1.4)
    words(c, 1.15, 3.4, "a step of", "2.10 eV", pos="right", color=GLOW)
    words(c, 7.45, 5.4, "one or two", "single atoms", pos="right")
    words(c, 7.45, 1.95, "100 points,", "each stands for", "100 atoms", pos="right", color=ANALYTE)
    words(c, 4.4, 0.5, "sodium at 2,500 K", color="mutedtext")
