"""P2, Chapter 3, fig:hea-cup-setup. Two paper cups, a lid with a hole and a thermometer, in section."""

from _p2_03 import RED, SYSTEM, WATER

from chb.figlib import BACK, FULL, figure, tint

FLOOR, TOP, LIQUID = 1.0, 10.0, 5.6                    # cm


def wall(r0, r1, y0, y1, y):
    """The radius of a cup with the floor r0 at y0 and the rim r1 at y1, at the height y."""
    return r0 + (r1 - r0) * (y - y0) / (y1 - y0)


@figure("p2-03-cup-setup", size=(FULL, 2.9), kind="apparatus",
        alt="A section of two paper cups, one inside the other, with air between them. A lid with a small hole covers the "
            "inner cup, and a thermometer goes through the hole into the liquid, which fills half of the cup. A dashed "
            "line around the liquid and the inner cup is the border of the system.")
def cup_setup(c):
    c.view(-10.5, 13.5, -0.4, 14)
    c.segment((-5.5, 0), (5.5, 0), width=1.0)
    c.path([(-3.6, 10.6), (-2.8, 0.05), (2.8, 0.05), (3.6, 10.6)], width=1.4, color="muted")
    r = wall(2.6, 3.5, FLOOR, TOP + 0.6, LIQUID)
    c.path([(-2.6, FLOOR), (2.6, FLOOR), (r, LIQUID), (-r, LIQUID)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    c.segment((-r, LIQUID), (r, LIQUID), color=WATER, width=0.8)
    c.path([(-3.45, TOP), (-2.6, FLOOR), (2.6, FLOOR), (3.45, TOP)], width=1.4)
    for x, y in ((-1.7, 2.0), (-1.2, 3.6), (-0.7, 2.7), (1.5, 2.3), (1.9, 3.9), (1.1, 4.7), (-1.9, 4.8), (-0.6, 4.6)):
        c.circle((x, y), 0.13, width=0.5, fill="white")
    # the lid with two holes, and the thermometer in one of them
    for x0, x1 in ((-3.9, -0.28), (0.28, 2.0), (2.3, 3.9)):
        c.path([(x0, TOP + 0.6), (x1, TOP + 0.6), (x1, TOP + 1.0), (x0, TOP + 1.0)], closed=True, width=0.7, fill="light")
    c.path([(-0.2, 2.6), (0.2, 2.6), (0.2, 13.6), (-0.2, 13.6)], closed=True, width=0.7, fill="white")
    c.segment((0, 2.4), (0, 9.2), color=RED, width=1.6)
    c.circle((0, 2.4), 0.36, width=0.7, fill=RED)
    # the border of the system
    c.path([(-3.0, 6.3), (-2.72, 0.62), (2.72, 0.62), (3.0, 6.3)], closed=True, color=SYSTEM, width=1.1, dash="dashed")
    for y, p, words in ((13.2, (0.3, 13.2), "thermometer, to 0.1 °C"), (12.0, (2.15, 10.9), "hole for the gas"),
                        (10.8, (3.95, 10.8), "lid: keeps warm vapour in"),
                        (8.4, (3.4, 8.4), "outer cup, with air between"), (3.2, (2.0, 3.2), "the liquid, weighed")):
        c.segment((5.3, y), p, color="muted", width=0.5)
        c.text((5.3, y), words, pos="right", gap=2)
    c.segment((-5.0, 4.4), (-2.95, 4.4), color=SYSTEM, width=0.5)
    c.text((-5.0, 4.4), "the system", pos="left", gap=2, color=SYSTEM)
