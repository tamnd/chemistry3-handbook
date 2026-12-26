"""P5, Chapter 6, fig:nmd-wrong. Two pictures of water and its two lines: one line for each bond, or two dances."""

from _p5 import GREY, cross, hook, page
from _p5_06 import bent, water

from chb.figlib import figure


@figure("p5-06-wrong-one-bond-one-line", size=(5.3, 2.6), kind="drawing",
        alt="Left, crossed out: a water molecule with an arrow from its left bond to one line and an arrow from its right bond to another line, 3657 and 3756. Under it the words: equal bonds would give equal places. Right, with a hook: two molecules, each with arrows at both bonds, one over the line 3657 and one over the line 3756.")
def wrong(c):
    page(c, 5.3, 2.6)
    c.segment((5.6, 0.3), (5.6, 6.4), color="light", width=0.7)
    spots = bent(c, 2.8, 5.5, size=1.35)
    for s, name in ((-1, "3657"), (1, "3756")):
        x = 2.8 + 1.5 * s
        c.segment((x, 1.75), (x, 2.75), width=2.2)
        c.text((x, 1.7), r"\strut " + name, pos="below", size="small", gap=0)
        p = spots[1 if s < 0 else 2]
        c.arrow((p[0], p[1] - 0.3), (x, 2.9), color=GREY, width=1.1, dash="dashed")
    cross(c, 0.75, 5.7, r=0.22)
    c.text((2.8, 0.65), r"\strut equal bonds would give equal places", size="small")
    hook(c, 6.2, 5.7, r=0.24)
    _, low, high = water()
    for x, (_, ways), name in ((7.7, low, "3657"), (11.2, high, "3756")):
        bent(c, x, 5.5, ways=ways, size=1.15)
        c.arrow((x, 4.0), (x, 2.9), color=GREY, width=1.1, dash="dashed")
        c.segment((x, 1.75), (x, 2.75), width=2.2)
        c.text((x, 1.7), r"\strut " + name, pos="below", size="small", gap=0)
    c.text((9.45, 0.65), r"\strut each line belongs to both bonds", size="small")
