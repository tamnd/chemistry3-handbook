"""F2, Chapter 3, fig:eha-face-shield-and-goggles. A face shield alone and over goggles, with a beaker below that spits."""

from _f2_03 import beaker, goggles, head, place, shield, way

from chb.figlib import WIDE, figure

S = 1.45


@figure("f2-03-face-shield-and-goggles", size=(WIDE, 2.95), kind="drawing",
        alt="Two heads with a face shield, seen from the side, and below each of them a beaker on the bench. In a a drop from the beaker goes up under the "
            "edge of the shield and reaches the eye. In b the head has goggles under the shield, and the drop ends at the goggles. In both a drop from the "
            "front ends at the shield.")
def shield_and_goggles(c):
    c.view(0, 10.75, 0, 7.4)
    for x, letter in ((1.3, "(a)"), (6.8, "(b)")):
        at = (x, 4.9)
        head(c, at, S)
        if letter == "(b)":
            goggles(c, at, S)
        shield(c, at, S)
        way(c, place([(1.95, 0.42), (1.24, 0.42)], at, S), blocked=True)
        start = (x + 1.75, 1.6)
        if letter == "(a)":
            way(c, [start, *place([(1.0, -0.9), (0.92, -0.3), (0.62, 0.2)], at, S)])
        else:
            way(c, [start, *place([(1.0, -0.9), (0.9, -0.3), (0.8, 0.0)], at, S)], blocked=True)
        beaker(c, x + 1.75, 0.35, 1.15, 1.15, 0.6)
        c.segment((x - 0.9, 0.35), (x + 3.3, 0.35), width=1.2, color="muted")
        c.text((x - 0.9, 0.75), letter, pos="right", gap=0)
