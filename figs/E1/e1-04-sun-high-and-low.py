"""E1, Chapter 4, fig:sun-high-low. The way of the light through the air, with a high and a low sun."""

import math

from _e1_04 import AMBER, lines, page, polar, quad, say, sun

from chb.figlib import BACK, FULL, figure

HIGH, LOW = 65, 20
WAY = {a: 1 / math.sin(math.radians(a)) for a in (HIGH, LOW)}
assert round(WAY[HIGH], 1) == 1.1 and round(WAY[LOW], 1) == 2.9


@figure("e1-04-sun-high-and-low", size=(FULL, 2.5), kind="drawing",
        alt="A layer of air over the ground. A ray from a sun that stands high takes a short way through it, 1.1 times the height of the layer. A ray from a low sun takes 2.9 times the height.")
def ways(c):
    page(c, FULL, 2.5)
    g, h = 0.95, 2.1
    quad(c, 0.2, g, 13.2, g + h, fill="#DCEAF5", layer=BACK)
    c.segment((0.2, g), (13.2, g), color="ink", width=1.6)
    c.segment((0.2, g + h), (13.2, g + h), color="muted", width=0.8, dash="dashed")
    say(c, 0.4, g + h - 0.3, "air", "mutedtext", "right")
    say(c, 0.4, g + h + 0.3, "nearly no air", "mutedtext", "right")
    foot = (3.6, g)
    for a, far in ((HIGH, 5.0), (LOW, 9.2)):
        s = polar(foot, a, far)
        sun(c, s, 0.36)
        top = polar(foot, a, h * WAY[a])
        c.arrow(polar(foot, a, far - 0.65), top, color=AMBER, width=1.3)
        c.arrow(top, foot, color=AMBER, width=2.6)
    say(c, 6.35, 5.5, "at noon", pos="right")
    lines(c, 3.35, 2.35, ("1.1 times", "the height"), pos="left", colour=AMBER)
    say(c, 11.6, 4.95, "early or late", pos="center")
    say(c, 7.6, 1.55, "2.9 times the height", AMBER, "right")
    say(c, 3.6, 0.45, "you")
