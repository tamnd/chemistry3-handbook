"""M2, Chapter 7, fig:rtb-small-rings. The levels of the rings with 3, 4, 6 and 10 equal atoms on one scale."""

from _m2_bands import (
    ATOM,
    BACK,
    FULL,
    MARK,
    figure,
    ladder,
    limits,
    math,
    page,
    ring,
    say,
)


@figure("m2-07-levels-of-small-rings", size=(FULL, 3.0), kind="energy-profile",
        alt="Four columns of levels for rings with 3, 4, 6 and 10 atoms, with the ring drawn below each. Each ring has its lowest level at alpha plus 2 beta. The rings "
            "with 4, 6 and 10 atoms have their highest level at alpha minus 2 beta, the ring of three stops at alpha minus beta. In between the levels are pairs.")
def rings(c):
    page(c, FULL, 3.0)
    y0, s = 4.75, 1.15
    limits(c, 1.95, 13.2, y0, s)
    for n, x in ((3, 3.3), (4, 5.9), (6, 8.6), (10, 11.6)):
        ladder(c, x, y0, s, ring(n), electrons=n)
        r = 0.62
        p = [(x + r * math.sin(2 * math.pi * k / n), 1.15 + r * math.cos(2 * math.pi * k / n)) for k in range(n)]
        c.polygon(p, color="muted", width=1.0, layer=BACK)
        for q in p:
            c.circle(q, 0.1, color=None, fill=ATOM, layer=MARK)
        say(c, x, 0.25, f"{n} atoms")
