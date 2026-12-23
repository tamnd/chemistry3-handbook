"""P4, Chapter 12, fig:cro-reach. The distance at which the pull of two single charges is RT, in water and in hexane."""

from _p4_12 import EPS_HEXANE, FULL, RC, UNDER, ion, math, page, reach, water

from chb.figlib import figure
from chb.figlib import physics as pl

K = 6.4                      # cm for 1 nm in the upper picture
W = 0.14                     # radius of a water molecule, nm


@figure("p4-12-where-pull-equals-heat", size=(FULL, 2.75), kind="drawing",
        alt="Above, in water, a plus ion and a minus ion with 0.72 nanometres between the centres. Water molecules at the same scale fill the room, and one "
            "or two of them fit between the ions. Below, in hexane and at a much smaller scale, a line of 30 nanometres, and beside it the 0.72 "
            "nanometres of water as a short mark.")
def heat(c):
    page(c, FULL, 2.75)
    c.text((0.1, 6.65), "in water", pos="right", gap=0)
    y, x0 = 4.75, 4.45
    p, q = (x0, y), (x0 + K * RC, y)
    waters = [(x0 - 3.2, y + 0.3), (x0 - 1.45, y - 0.15), (x0 + 1.4, y + 0.35), (x0 + 3.0, y - 0.35), (q[0] + 1.45, y + 0.2), (q[0] + 3.2, y - 0.25)]
    assert all(math.dist(w, o) > K * W * 0.96 + 0.55 for w in waters for o in (p, q)) and all(math.dist(a, b) > 1.92 * K * W for a in waters for b in waters if a != b)
    for w in waters:
        water(c, *w, K * W * 0.96, k=0.88)
    ion(c, *p, "+", 0.6)
    ion(c, *q, "-", 0.6)
    pl.dimension(c, (p[0], 3.2), (q[0], 3.2), "")
    c.label(((p[0] + q[0]) / 2, 2.85), r"0.72\ \mathrm{nm}", pos="center")
    k = 11.4 / reach(EPS_HEXANE)
    c.text((0.1, 2.05), "in hexane, drawn 17 times smaller", pos="right", gap=0)
    assert round(K / k) == 17 and 40 < reach(EPS_HEXANE) / RC < 42
    a, b = (1.0, 1.25), (12.4, 1.25)
    c.segment(a, b, color="muted", width=0.9, layer=UNDER)
    ion(c, *a, "+", 0.2)
    ion(c, *b, "-", 0.2)
    c.label((6.7, 0.95), r"30\ \mathrm{nm}", pos="center")
    c.segment((1.0, 0.35), (1.0 + k * RC, 0.35), color="ink", width=3.0)
    c.text((1.45, 0.35), "0.72 nm at this scale", pos="right", gap=0, size="footnotesize", color="muted")
