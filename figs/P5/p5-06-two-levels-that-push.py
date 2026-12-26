"""P5, Chapter 6, fig:nmd-push. Two levels with a coupling of 51 cm-1 come close and do not cross."""

import math

from _p5 import GREY, SHAKE, page, says

from chb.figlib import figure

PUSH = 51.4                              # half of 102.75, the distance of the pair of carbon dioxide


def found(gap):
    return math.sqrt(gap**2 + 4 * PUSH**2)


assert round(found(0)) == 103 and round(math.sqrt(1000**2 + 99.14**2)) == 1005


@figure("p5-06-two-levels-that-push", size=(5.3, 2.8), kind="graph",
        alt="Height of two levels against their distance without a coupling, from minus 300 to 300. Two dashed straight lines cross in the middle. Two solid curves follow them at the sides and stay apart in the middle, where the smallest distance is 2 w, 103 per centimetre.")
def push(c):
    page(c, 5.3, 2.8)
    fx, fy = lambda g: 6.6 + g / 300 * 4.6, lambda e: 4.05 + e / 160 * 2.45
    c.segment((2.0, 1.25), (11.2, 1.25), width=0.8)
    for t in (-300, -200, -100, 0, 100, 200, 300):
        c.segment((fx(t), 1.25), (fx(t), 1.15), width=0.8)
        c.text((fx(t), 1.12), r"\strut " + (str(t) if t >= 0 else f"$-${-t}"), pos="below", size="small", gap=0)
    c.text((6.6, 0.65), r"\strut distance without a coupling, $\Delta$, in cm$^{-1}$", pos="below", size="small", gap=0)
    for s in (-1, 1):
        c.segment((fx(-300), fy(-150 * s)), (fx(300), fy(150 * s)), color=GREY, width=1.0, dash="dashed")
        c.path([(fx(g), fy(s * found(g) / 2)) for g in range(-300, 301, 5)], color=SHAKE, width=1.7)
    c.arrow((fx(0), fy(-PUSH)), (fx(0), fy(PUSH)), width=1.1, both=True)
    c.text((fx(0), fy(0)), r"\strut $2w = 103$", pos="right", size="small", gap=5)
    c.arrow((1.5, fy(-90)), (1.5, fy(90)), width=0.9)
    c.text((1.4, fy(0)), r"\strut energy", pos="left", size="small", gap=0)
    c.text((fx(300), fy(150)), r"\strut dance 1", pos="right", size="small", gap=3)
    c.text((fx(300), fy(-150)), r"\strut dance 2", pos="right", size="small", gap=3)
    c.text((fx(-300), fy(150)), r"\strut dance 2", pos="left", size="small", gap=3)
    c.text((fx(-300), fy(-150)), r"\strut dance 1", pos="left", size="small", gap=3)
    c.text((fx(0), fy(-PUSH)), r"\strut half and half", pos="below", size="small", gap=4)
    says(c, 13.2, 0.25, "calculated")
