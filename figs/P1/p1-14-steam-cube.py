"""P1, Chapter 14, fig:sti-steam-cube. One millilitre of boiling water and its steam as two cubes on one scale."""

from _p1_14 import COLD, HOT, STEAM

from chb.figlib import FULL, figure, tint

LIQUID = 53.197                                          # mol/L of water at 373.12 K and 1.01325 bar (WebBook)
EDGE = (LIQUID / STEAM) ** (1 / 3)
FAR = 11.0                                               # where the large cube begins
assert round(EDGE, 1) == 11.7 and round(EDGE ** 3 / 1000, 1) == 1.6


def cube(c, x, y, e, colour):
    s = 0.34 * e
    c.polygon([(x, y), (x + e, y), (x + e, y + e), (x, y + e)], fill=tint(colour, 0.85), width=0.9)
    c.polygon([(x, y + e), (x + s, y + e + s), (x + e + s, y + e + s), (x + e, y + e)], fill=tint(colour, 0.93), width=0.9)
    c.polygon([(x + e, y), (x + e + s, y + s), (x + e + s, y + e + s), (x + e, y + e)], fill=tint(colour, 0.7), width=0.9)


@figure("p1-14-steam-cube", size=(FULL, 2.2), kind="drawing",
        alt="Two cubes on one scale. The small one is 1 millilitre of boiling water with an edge of 1 centimetre. The large "
            "one is the steam from it, 1.6 litres, with an edge of 11.7 centimetres.")
def steam_cube(c):
    cube(c, 0, 0, 1.0, COLD)
    cube(c, FAR, 0, EDGE, HOT)
    c.arrow((2.2, 0.65), (FAR - 0.8, 0.65), width=1.4)
    c.text((-0.1, 3.4), "1 mL of boiling water,", pos="right")
    c.text((-0.1, 2.2), "edge 1.0 cm", pos="right")
    c.text((FAR + 1.34 * EDGE + 0.8, 8.6), "the steam from it,", pos="right")
    c.text((FAR + 1.34 * EDGE + 0.8, 7.4), "1.6 L, edge 11.7 cm", pos="right")
    c.view(-0.5, 39, -0.3, 1.34 * EDGE + 0.3)
