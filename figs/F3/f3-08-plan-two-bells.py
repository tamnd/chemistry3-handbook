"""F3, Chapter 8, fig:two-plan-two-bells. The found gap when there is no gap, and when the true gap is 2.80 u."""

import math

from _f3_08 import AIR, GAP, MADE, tint
from _f3_08b import below

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LIMIT, FURTHER = 1.96, 0.84                       # step 1 and step 2 of der:two-plan
TRUE = LIMIT + FURTHER
assert f"{TRUE:.2f}" == "2.80"
assert f"{100 * 2 * below(-LIMIT):.0f}" == "5" and f"{100 * below(LIMIT - TRUE):.0f}" == "20"


def bell(x, centre):
    return math.exp(-(x - centre) ** 2 / 2)


@figure("f3-08-plan-two-bells", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two bells one above the other on one axis, the gap found divided by u. The upper bell stands over zero, and the parts beyond minus "
            "1.96 and plus 1.96 are marked: together 5 of 100. The lower bell stands over 2.80. The part below 1.96 is "
            "marked, 20 of 100 missed, and 80 of 100 lie above the limit.")
def plan_two_bells(c):
    f = ph.Frame(c, (-3.4, 7.6), (-0.95, 2.75))
    for base, centre, colour, pieces in ((1.5, 0.0, AIR, ((-3.3, -LIMIT), (LIMIT, 3.3))), (0.0, TRUE, MADE, ((TRUE - 3.3, LIMIT),))):
        for a, b in pieces:
            xs = [a + (b - a) * k / 60 for k in range(61)]
            c.polygon([f(a, base)] + [f(x, base + bell(x, centre)) for x in xs] + [f(b, base)], fill=tint(colour, 0.45), color=None)
        c.path([f(-3.35, base), f(6.4, base)], width=0.8)
        xs = [centre - 3.3 + 6.6 * k / 160 for k in range(161)]
        c.path([f(x, base + bell(x, centre)) for x in xs], color=colour, width=1.4)
    c.path([f(LIMIT, 0), f(LIMIT, 2.62)], color=GAP, width=1.0, dash="dashed")
    c.path([f(-LIMIT, 1.5), f(-LIMIT, 1.95)], color=GAP, width=1.0, dash="dashed")
    c.text(f(LIMIT, 2.62), "the limit", pos="right", gap=4, color=GAP)
    c.text(f(3.0, 2.12), "there is no gap:", pos="right", gap=0, color=AIR)
    c.text(f(3.0, 1.85), "5 of 100 false alarms, at both ends", pos="right", gap=0, color=AIR)
    c.text(f(4.45, 0.82), "the true gap is 2.80 $u$:", pos="right", gap=0, color=MADE)
    c.text(f(4.45, 0.55), "80 of 100 found", pos="right", gap=0, color=MADE)
    c.text(f(0.75, 0.55), "20 of 100 missed", pos="left", gap=0, color=MADE)
    for x, words in ((-LIMIT, "$-1.96$"), (0, "0"), (LIMIT, "1.96"), (TRUE, "2.80")):
        c.tick(f(x, 0))
        c.text(f(x, 0), words, pos="below", gap=3)
    c.path([f(TRUE, 0), f(TRUE, 1)], color=MADE, width=0.6, dash="dotted")
    c.text(f(1.5, -0.72), "gap that you find, divided by its uncertainty $u$", pos="center")
