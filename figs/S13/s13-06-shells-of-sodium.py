"""S13, Chapter 6, fig:tea-shells-of-sodium. The shell model of sodium, 2, 8, 1, beside its fences."""

from _s13 import page, shells
from _s13_06 import PRICES, SHELLS, bars, core, fence

from chb.figlib import FULL, figure
import math

SMALL = [math.log10(v) for v in PRICES["Na"]]


@figure("s13-06-shells-of-sodium", size=(FULL, 2.8), kind="particles",
        alt="Left, the eleven bars of sodium on a scale of tens, with two fences that leave groups of 1, 8 and 2. Right, a nucleus with "
            "11 plus and three dashed rings around it. The inner ring carries 2 electrons, the middle one 8 and the outer one 1. "
            "Under the rings stands: a count, not a path.")
def rings(c):
    page(c, FULL, 2.8)
    x0, s = 0.5, 0.52
    bars(c, (x0, 1.6, x0 + 11 * s, 5.4), SMALL, 3.4, groups=(1, 8, 2))
    fence(c, x0 + s, 1.6, 4.9)
    fence(c, x0 + 9 * s, 1.6, 5.4)
    for u, words in ((0.5, "1"), (5, "8"), (10, "2")):
        c.label((x0 + u * s, 1.6), words, pos="below", gap=4)
    c.text((x0 + 5.5 * s, 0.45), "prices on a scale of tens")
    x, y = 10.1, 3.95
    shells(c, x, y, SHELLS["Na"], first=0.8, step=0.75, r=0.14, start=90)
    core(c, x, y, 11, r=0.4)
    for r, words, a in ((0.8, "2", 0), (1.55, "8", 22.5), (2.3, "1", 0)):
        p = (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
        c.circle(p, 0.21, color="white", fill="white", width=0.2)
        c.label(p, words, pos="center", size="footnotesize", tick=True)
    c.text((x, 0.95), "2, 8, 1")
    c.text((x, 0.45), "a count, not a path")
