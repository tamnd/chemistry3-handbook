"""P2, Chapter 1, fig:eqp-diamonds-1807. The apparatus of Allen and Pepys, a sketch from the words of the paper."""

from _p2_01 import CO2, MARK, OXYGEN

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

GRAIN = 0.06479891                                     # g
BURNED, FOUND = 4.01, 13.91                            # grains, allen1807a, p. 316
PROMISED = BURNED * 44.009 / 12.011
assert ch.conserved({"C": 1, "O2": 1}, {"CO2": 1})
assert [round(m * GRAIN, 3) for m in (BURNED, FOUND, PROMISED)] == [0.26, 0.901, 0.952]
assert round(1 - FOUND / PROMISED, 2) == 0.05
HEAT = "#B45309"
ALT = ("A sketch of an apparatus. Two glass receivers full of gas stand over mercury on the left and on the right. A "
       "platinum tube joins them. A tray with eleven small diamonds lies in the tube, and a furnace with a fire is "
       "under it. Arrows show that the gas goes to and fro.")


def gasometer(c, x, name, high):
    """An iron cylinder with mercury, and a glass receiver that slides up and down in it."""
    c.path([(x - 0.95, 0), (x + 0.95, 0), (x + 0.95, 1.5), (x - 0.95, 1.5)], closed=True, width=1.0,
           fill=tint("ink", 0.72), layer=BACK)
    c.path([(x - 0.7, 1.5), (x - 0.7, high), (x - 0.5, high + 0.22), (x + 0.5, high + 0.22), (x + 0.7, high),
            (x + 0.7, 1.5)], width=1.0, fill=tint(OXYGEN, 0.88))
    c.text((x, 0.75), "mercury")
    c.text((x, -0.4), name)


@figure("p2-01-diamonds-1807", size=(FULL, 2.6), alt=ALT, kind="apparatus")
def diamonds_1807(c):
    y, a, b = 4.0, 4.2, 9.2                            # the height and the ends of the platinum tube
    left, right = 1.3, 12.1
    gasometer(c, left, "gasometer 1", 3.1)
    gasometer(c, right, "gasometer 2", 2.2)
    for x, end, high in ((left, a, 3.32), (right, b, 2.42)):   # the glass tubes that join them
        c.path([(x, high), (x, y), (end, y)], width=3.4, color="muted", layer=BACK)
        c.path([(x, high), (x, y), (end, y)], width=2.0, color="white", layer=BACK)
    c.path([(a, y - 0.34), (b, y - 0.34), (b, y + 0.34), (a, y + 0.34)], closed=True, width=1.1, fill=tint(HEAT, 0.72),
           layer=BACK)
    c.path([(5.0, y - 0.05), (5.12, y - 0.2), (8.28, y - 0.2), (8.4, y - 0.05)], width=1.2)
    for i in range(11):
        x = 5.4 + 0.26 * i
        c.path([(x, y + 0.13), (x + 0.09, y), (x, y - 0.15), (x - 0.09, y)], closed=True, width=0.6, color=CO2,
               fill="white")
    c.path([(5.0, 0), (8.4, 0), (8.4, 2.3), (7.9, 2.3), (7.9, 0.9), (5.5, 0.9), (5.5, 2.3), (5.0, 2.3)], closed=True,
           width=1.0, fill=tint("ink", 0.86))
    for x, h in ((5.95, 1.7), (6.45, 2.2), (6.95, 2.0), (7.45, 1.6)):
        c.path([(x - 0.2, 0.95), (x - 0.22, 0.95 + 0.4 * h), (x, 0.95 + h), (x + 0.2, 0.95 + 0.45 * h), (x + 0.2, 0.95)],
               width=0.9, color=HEAT, fill=tint(HEAT, 0.7), smooth=True)
    c.text((6.7, 0.45), "furnace")
    c.text((6.7, y + 0.72), "platinum tube with 11 small diamonds")
    c.arrow((2.1, y - 0.42), (3.6, y - 0.42), color=MARK, width=1.1)
    c.arrow((11.3, y - 0.42), (9.8, y - 0.42), color=MARK, width=1.1)
