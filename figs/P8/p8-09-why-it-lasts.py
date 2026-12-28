"""P8, Chapter 9: the price of the surface of one drop against the tension."""

from _p8_09 import BACK, EDGE, FULL, KT, SEAT, curve, figure, mark, math, page, plot, says, tint, words

AREA = 4 * math.pi * 10 ** 2                 # nm², a drop with a radius of 10 nm


def price(g):
    """In kT, for a tension g in mN/m."""
    return g * 1e-21 * AREA / KT


assert round(AREA, -1) == 1260 and [round(price(g), -2) for g in (50, 5)] == [15300, 1500] and round(price(0.01)) == 3


@figure("p8-09-why-it-lasts", size=(FULL, 2.85), kind="graph",
        alt="Price of the surface of a drop with a radius of 10 nanometres against the tension, both on scales of tens. A straight line goes from 3 kT at 0.01 "
            "millinewton per metre over 1500 at 5 to 15000 at 50. A green band covers prices up to 10 kT.")
def lasts(c):
    page(c, FULL, 2.85)
    ticks = (0.001, 0.01, 0.1, 1, 10, 100)
    at = plot(c, (1.6, 1.4, 12.7, 6.1), (0.001, 100), (0.1, 1e5), ticks, (1, 10, 100, 1000, 10000), "tension, mN/m", "price of the surface, $k_\\mathrm{B}T$", grid=True, logx=True, logy=True, tick=lambda v: f"{v:g}")
    a, b = at(0.001, 0.1), at(100, 10)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(SEAT, 0.72), layer=BACK)
    words(c, *at(3, 0.8), ["the disorder can pay this:", "drops come by themselves"], colour="ink")
    curve(c, at, price, 0.001, 100, EDGE, 2.2, log=True)
    for g, t, dx, dy, pos in ((0.01, "microemulsion: 3", -0.15, 0.32, "left"), (5, "with soap: 1500", -0.2, 0.25, "left"), (50, "clean water: 15,000", -0.2, 0.3, "left")):
        p = at(g, price(g))
        mark(c, p, EDGE, 0.09)
        words(c, p[0] + dx + (1.2 if g == 0.01 else 0), p[1] + dy + (0.35 if g == 0.01 else 0), t, pos=pos)
    says(c, 13.2, 0.25, "computed for a drop with a radius of 10 nm")
