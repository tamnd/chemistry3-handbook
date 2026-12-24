"""O2, Chapter 13, fig:sug-bees. The enzyme of the bee cuts sucrose into glucose and fructose, with one molecule of water."""

from _o2_13 import BETA, CENTRE, IN, OUT, Flat, arrow, door, page, pair, say

from chb.figlib import FULL, figure

H = 3.2


@figure("o2-13-bees-cut-sucrose", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, sucrose: glucose and fructose joined by an oxygen atom, with closed locks at carbon 1 and carbon 2, and a dashed line between the oxygen atom and carbon 1 of glucose. An arrow with water and the enzyme goes down. Below, glucose with an OH and an open lock at carbon 1, and fructose with an OH and an open lock at carbon 2.")
def bees(c):
    page(c, FULL, H)
    a, b, o = pair(c, 4.95, 6.35, "sucrose", 0.95, 1.6, OUT)
    door(c, a, True, dx=0.4, dy=0.12)
    door(c, b, True, dx=0.4, dy=0.12)
    c.segment((o[0] - 0.16, 6.72), (o[0] - 0.16, 5.4), color=CENTRE, width=1.3, dash="dashed")
    say(c, o[0] - 0.16, 5.14, "cut here", CENTRE)
    arrow(c, (6.73, 4.75), (6.73, 3.75))
    say(c, 6.5, 4.2, "water, H$_2$O", IN, "left")
    say(c, 6.96, 4.2, "enzyme of the bee", pos="right")
    d = Flat(c, 3.6, 2.15, "glc", "a", 0.95, colours={1: IN})
    e = Flat(c, 9.75, 2.1, "frf", "b", 0.95, view="aside", colours={(2, "up"): OUT})
    door(c, d, False, dx=0.6, dy=0.05)
    door(c, e, False, dx=0.55, dy=0.0)
    say(c, 3.6, 0.35, "glucose")
    say(c, 9.75, 0.35, "fructose")
