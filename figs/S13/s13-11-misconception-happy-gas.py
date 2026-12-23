"""S13, Chapter 11, fig:fam-misconception-happy-gas. An atom of argon with a face, crossed out, and an atom of argon with its price."""

import math

from _s13 import page, shells
from _s13_11 import card, core, cross, hook

from chb.figlib import FULL, figure

assert f"{card('Ar').price:.2f}" == "15.76"


@figure("s13-11-misconception-happy-gas", size=(FULL, 2.2), kind="drawing",
        alt="On the left a ball with the letters Ar has a smiling face, and a cross stands beside it. On the right stands a shell picture of argon with 2, 8 and 8 electrons and a hook. An arrow pulls one electron away, with the price 15.76 electronvolts.")
def two(c):
    page(c, FULL, 2.2)
    x, y = 2.6, 3.0
    c.circle((x, y), 1.25, color="ink", width=1.0, fill="#A5F3FC")
    for s in (-1, 1):
        c.circle((x + 0.42 * s, y + 0.35), 0.09, color="ink", fill="ink", width=0.4)
    c.path([(x + 0.6 * math.cos(math.radians(a)), y + 0.05 + 0.6 * math.sin(math.radians(a))) for a in range(205, 336, 10)], color="ink", width=1.4)
    c.label((x, y + 0.75), r"\mathrm{Ar}", pos="center")
    cross(c, 4.6, 4.2, 0.28)
    c.text((x, 1.1), "“It is happy with eight.”", pos="center")
    x = 8.2
    last = shells(c, x, y, (2, 8, 8), first=0.6, step=0.38, r=0.085)
    core(c, x, y, 18, 0.33)
    c.arrow((x + last + 0.15, y), (x + last + 1.3, y), color="#1D4ED8", width=1.6)
    c.label((x + last + 1.45, y), r"15.76\ \mathrm{eV}", pos="right", gap=0)
    hook(c, 10.4, 4.3, 0.3)
    c.text((x + 0.6, 1.1), "One electron costs 15.76 eV.", pos="center")
