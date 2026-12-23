"""E1, Chapter 4, fig:sun-glass. A window stops the short waves and lets the long ones pass."""

from _e1_04 import UVA, UVB, VIS, cross, lines, page, photon, quad, say

from chb.figlib import FULL, figure


@figure("e1-04-what-glass-does", size=(FULL, 2.0), kind="drawing",
        alt="A pane of glass, cut. Light from the left meets it. UVB stops in the glass. Most of the UVA and all of the colours go through into the room.")
def pane(c):
    page(c, FULL, 2.0)
    quad(c, 6.2, 0.35, 6.75, 4.55, fill="#D5E6EE", colour="muted", width=0.8)
    say(c, 6.47, 4.8, "glass")
    for y, colour, name, waves in ((3.75, UVB, "UVB", 9), (2.45, UVA, "UVA", 7), (1.15, VIS, "blue light", 5)):
        say(c, 0.4, y, name, colour, "right")
        photon(c, (2.4, y), (6.15, y), colour, 0.13, waves, 1.5)
    cross(c, 6.47, 3.75, 0.2, UVB, 2.2)
    photon(c, (6.8, 2.45), (9.6, 2.45), UVA, 0.10, 6, 1.5)
    photon(c, (6.8, 1.15), (9.6, 1.15), VIS, 0.13, 4, 1.5)
    lines(c, 9.9, 3.95, ("nearly all of it", "stays outside"), pos="right")
    lines(c, 9.9, 2.65, ("most of it", "comes in"), pos="right")
    say(c, 9.9, 1.15, "comes in", pos="right")
