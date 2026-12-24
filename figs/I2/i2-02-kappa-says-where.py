"""I2, Chapter 2, fig:lig-kappa. Nitrite on a metal M through its nitrogen, and through one of its oxygen atoms."""

import math

from _i2_02 import HUE, atom, bond, f, letter, metal, page, panel

from chb.figlib import FULL, figure

UNIT = 1.25


def spot(p, way, r=UNIT):
    return p[0] + r * math.cos(math.radians(way)), p[1] + r * math.sin(math.radians(way))


@figure("i2-02-kappa-says-where", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Left a metal M joined to the nitrogen atom of nitrite, whose two oxygen atoms look away from the metal: nitrito-kappa-N. Right a metal M joined "
            "to one oxygen atom of nitrite, then nitrogen, then the other oxygen: nitrito-kappa-O.")
def kappa_says_where(c):
    page(c, FULL, 1.85)
    for x0, x1, name in ((0.1, 6.65, r"nitrito-$\kappa$N"), (6.8, 13.35, r"nitrito-$\kappa$O")):
        panel(c, x0, 0.15, x1, 4.55)
        c.text(((x0 + x1) / 2, 0.55), r"\strut " + name, gap=0)
    m = (1.9, 2.65)
    n = (m[0] + 1.75, m[1])
    bond(c, m, n, 0.36, 0.28, colour=HUE["N"], width=2.4)
    for way, order in ((58, 2), (-58, 1)):
        o = spot(n, way)
        bond(c, n, o, 0.28, 0.17, order=order)
        letter(c, o, "O", "O")
    atom(c, n, "N", r=0.28)
    metal(c, m, "M", 0.36)
    m = (8.2, 3.2)
    o = (m[0] + 1.62, m[1] - 0.66)
    bond(c, m, o, 0.36, 0.28, colour=HUE["O"], width=2.4)
    n = spot(o, 28)
    e = spot(n, -28)
    bond(c, o, n, 0.28, 0.17)
    bond(c, n, e, 0.17, 0.17, order=2)
    letter(c, n, "N", "N")
    letter(c, e, "O", "O")
    atom(c, o, "O", r=0.28)
    metal(c, m, "M", 0.36)
    assert f("M") == r"$\mathrm{M}$"
