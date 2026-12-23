"""P3, Chapter 2, fig:acc-open-or-shut. One mole of nitrogen gets 10 K warmer, behind a locked and behind a free piston."""

from _p3 import GREY, HEAT, STRUT, WORK, page
from _p3_02 import COOL, R, cylinder, flame, molecules

from chb.figlib import FULL, figure

W, H = FULL, 2.7
LOCKED, FREE = 20.8 * 10, 29.2 * 10
assert (round(LOCKED), round(FREE), round(FREE - LOCKED)) == (208, 292, 84) and abs(10 * R - 84) < 1


@figure("p3-02-open-or-shut", size=(W, H), kind="drawing",
        alt="Two cylinders with one mole of nitrogen over a flame. Left: pins hold the piston. 208 joules of heat come in, and the gas gets 10 kelvin warmer. Right: the piston is free and goes up a little. 292 joules of heat come in "
            "for the same 10 kelvin, and 84 joules go out as work on the air.")
def open_shut(c):
    page(c, W, H)
    for x, free, q, words in ((1.0, False, LOCKED, "locked"), (7.6, True, FREE, "free, at 1 bar")):
        top = cylinder(c, x, 1.35, 2.4, 3.6, 2.45 if free else 2.0, fill=COOL, stops=not free, rod=0.6)
        if free:
            c.segment((x + 0.05, 3.35), (x + 2.35, 3.35), color=GREY, width=0.8, dash="dashed")
            c.arrow((x + 2.62, 3.35), (x + 2.62, 4.0), color=WORK, width=1.3)
            for k in range(4):
                c.arrow((x + 0.35 + (0.3 if k > 1 else 0) + 0.42 * k, top + 0.75), (x + 0.35 + (0.3 if k > 1 else 0) + 0.42 * k, top + 0.06), color=GREY, width=0.9)
        molecules(c, (x, 1.4, x + 2.4, 1.3 + (2.45 if free else 2.0)), 13, seed=11, colour=COOL)
        flame(c, x + 1.2, 0.4, 1.1)
        c.text((x + 1.2, 6.25), STRUT + words)
        c.text((x + 2.9, 2.35), f"$q = +{q:.0f}$ J", pos="right", gap=0, color=HEAT)
        c.text((x + 2.9, 3.72), f"$w = {-84}$ J" if free else "$w = 0$", pos="right", gap=0, color=WORK)
        c.text((x + 2.9, 1.75), r"$\Delta U = +208$ J", pos="right", gap=0)
        c.text((x + 2.9, 0.75), r"$\Delta T = +10$ K", pos="right", gap=0, color="mutedtext")
