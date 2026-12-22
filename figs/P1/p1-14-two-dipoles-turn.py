"""P1, Chapter 14, fig:sti-two-dipoles-turn. Two dipoles of water at 300 pm; the right one turns, and the pull becomes a push."""

import math

from _p1_14 import HOT, PULL, dipoles

from chb.figlib import BACK, FULL, figure, tint

APART, BODY, HALF = 4.6, 1.35, 0.72
MOMENTS = ((0, "0°: −15.3 kJ/mol"), (90, "90°: 0"), (180, "180°: +15.3 kJ/mol"))


def dipole(c, x, turn):
    u = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
    c.circle((x, 0), BODY, fill=tint(PULL, 0.8), width=0.8, layer=BACK)
    c.arrow((x - HALF * u[0], -HALF * u[1]), (x + HALF * u[0], HALF * u[1]), width=1.8)
    c.label((x + 1.03 * u[0], 1.03 * u[1]), "+", pos="center")
    c.label((x - 1.03 * u[0], -1.03 * u[1]), "-", pos="center")


@figure("p1-14-two-dipoles-turn", size=(FULL, 1.8), panels=3, share=False, kind="drawing",
        alt="Three states of two dipoles side by side. The left one always points to the right. First the right one points to "
            "the right too: plus faces minus, and the energy is minus 15.3 kilojoules per mole. Turned by 90 degrees the "
            "energy is zero. Turned by 180 degrees plus faces plus, and the energy is plus 15.3.")
def two_dipoles(*panels):
    assert round(2 * dipoles(1.85, 300), 1) == 15.3
    for c, (turn, words) in zip(panels, MOMENTS, strict=True):
        dipole(c, 0, 0)
        dipole(c, APART, turn)
        way = {0: 1, 180: -1}.get(turn)
        if way:
            c.arrow((0, 1.95), (1.4 * way, 1.95), color=HOT, width=1.6)
            c.arrow((APART, 1.95), (APART - 1.4 * way, 1.95), color=HOT, width=1.6)
        c.view(-1.6, APART + 1.6, -1.6, 2.4)
        c.caption = words
