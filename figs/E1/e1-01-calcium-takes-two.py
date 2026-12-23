"""E1, Chapter 1, fig:soa-calcium-takes-two. A calcium ion and two soap ions in water, and the piece without charge that they make."""

from _e1 import ion, page, surfactant, water
from _e1_01 import STRUT, h2o, polar

from chb.figlib import FULL, figure

CALCIUM = r"\mathrm{Ca^{2+}}"


@figure("e1-01-calcium-takes-two", size=(FULL, 1.95), kind="particles",
        alt="Left: a purple calcium ion with two plus charges and two soap ions with one minus each, apart from each other, and each held by molecules "
            "of water. An arrow. Right: the calcium ion sits between the two heads, the tails point away on both sides, and the piece has no charge.")
def calcium_takes_two(c):
    page(c, FULL, 1.95)
    water(c, 0.1, 0.75, 6.3, 4.85, skin=False)
    water(c, 7.4, 0.75, 13.36, 4.85, skin=False)
    ca = (1.65, 2.75)
    ion(c, ca, CALCIUM, 0.36)
    for k in range(6):
        h2o(c, polar(ca, 60 * k + 20, 0.72), 60 * k + 20, r=0.17, bond=0.22)
    for p in ((3.75, 3.85), (3.75, 1.65)):
        surfactant(c, p, 0, length=1.75, r=0.21, bend=10)
        for a in (95, 145, 215, 265):
            q = polar(p, a, 0.48)
            h2o(c, q, a + 52, r=0.15, bond=0.2)
    c.arrow((6.45, 2.8), (7.25, 2.8), width=1.4)
    p = (10.4, 2.8)
    ion(c, p, CALCIUM, 0.36)
    for s in (1, -1):
        surfactant(c, (p[0] + s * 0.6, p[1]), 90 - 90 * s, length=1.75, r=0.21, bend=10 * s)
    c.text((3.2, 0.35), STRUT + "2 plus, and 1 minus on each soap ion")
    c.text((10.4, 0.35), STRUT + "2 plus and 2 minus: no charge")
