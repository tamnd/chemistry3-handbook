"""F2, Chapter 9, fig:tlc-solvent-ladder. Two spots in five mixtures of hexane and ethyl acetate. Drawn, not measured."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STEPS = (0, 25, 50, 75, 100)


def height(a, b, share):
    """A stretched S: the logarithm of R/(1 - R) grows with the share of ethyl acetate."""
    return 1 / (1 + math.exp(-(a + b * share / 100)))


FAST, SLOW = (-0.6, 4.0), (-4.0, 5.0)
GAP = [height(*FAST, s) - height(*SLOW, s) for s in STEPS]
assert max(GAP) == GAP[2] and min(GAP) == GAP[4] and all(height(*FAST, s) > height(*SLOW, s) for s in STEPS)


@figure("f2-09-solvent-ladder", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of the retention factor against the share of ethyl acetate in hexane, with five steps from 0 to 100 percent. The less polar substance rises from 0.35 to 0.97 and the more polar one from 0.02 to 0.73. "
            "The two are farthest apart in the middle.")
def solvent_ladder(c):
    f = ph.Frame(c, (0, 100), (0, 1))
    f.axes("", "", xticks=list(STEPS), yticks=[0, 0.2, 0.4, 0.6, 0.8, 1], over=(0.06, 0.06))
    for (a, b), colour in ((FAST, "ink"), (SLOW, "accent")):
        c.path(f.pts(range(101), [height(a, b, x) for x in range(101)]), color=colour, width=1.5)
        for s in STEPS:
            f.point(s, height(a, b, s), color=colour, r=2.4)
    c.text(f(50, -0.17), "ethyl acetate in the liquid (percent)", gap=0, size="footnotesize")
    c.text(f(3, 1.07), r"$R_\mathrm{f}$", pos="right", gap=0)
    s = 50
    c.path([f(s, height(*SLOW, s) + 0.03), f(s, height(*FAST, s) - 0.03)], color="muted", width=0.9, arrow="<->")
    c.text(f(s - 2, 0.36), "farthest apart", pos="left", gap=0, size="footnotesize")
    c.text(f(20, 0.74), "less polar", gap=0, size="footnotesize")
    c.text(f(88, 0.42), "more polar", gap=0, size="footnotesize", color="accent")
