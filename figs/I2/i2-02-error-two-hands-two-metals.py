"""I2, Chapter 2, fig:lig-three-drawings. Cobalt(III) with en, drawn by three people."""

import math

from _i2_02 import HUE, atom, metal, page, pair, panel
from _i2_complex import SIX, bridge, hashed, octahedron, plain, wedge

from chb.figlib import FULL, figure

BOW = "#1D4ED8"


def held(c, o, p, k, r=0.24):
    (plain if k < 2 else wedge if k < 4 else hashed)(c, o, p, 0.3, r)


@figure("i2-02-error-two-hands-two-metals", size=(FULL, 2.65), aspect="auto", kind="structure",
        alt="J: a cobalt ion with six nitrogen atoms. Three arcs join them in pairs of neighbours. K: a cobalt ion with six nitrogen atoms, and from each an arc "
            "goes to a second nitrogen that sits on another cobalt. L: a cobalt ion with three nitrogen atoms. From each an arc goes to a second nitrogen "
            "that touches no metal and has a lone pair.")
def error_two_hands_two_metals(c):
    page(c, FULL, 2.65)
    for x0, x1, name in ((0.1, 3.75, "J"), (3.9, 8.95, "K"), (9.1, 13.35, "L")):
        panel(c, x0, 0.15, x1, 6.55)
        c.text((x0 + 0.32, 6.17), rf"\strut\textbf{{{name}}}", gap=0)
    o = (1.92, 3.3)
    at = octahedron(c, *o, "Co", ("N",) * 6, s=1.2, r=0.25, m=0.32)
    for i, j in ((0, 4), (1, 3), (2, 5)):
        bridge(c, at[i], at[j], o, 0.25, BOW, bulge=1.75)
    o = (6.42, 3.3)
    for k in (4, 5, 0, 1, 2, 3):
        u, v = SIX[k]
        n = math.hypot(u, v)
        p, q, m = ((o[0] + t * u, o[1] + t * v) for t in (0.93, 1.86, 2.5))
        side = (o[0] + 1.395 * u - 0.55 * v / n, o[1] + 1.395 * v + 0.55 * u / n)
        away = (2 * (p[0] + q[0]) / 2 - side[0], 2 * (p[1] + q[1]) / 2 - side[1])
        held(c, o, p, k)
        atom(c, p, "N", r=0.24)
        plain(c, q, m, 0.24, 0.2)
        atom(c, q, "N", r=0.24)
        c.circle(m, 0.22, fill="#E2E8F0", color="muted", width=0.9)
        bridge(c, p, q, away, 0.24, BOW, bulge=1.7)
    metal(c, o, "Co", 0.32)
    o = (11.15, 3.2)
    for k, way in ((0, 90), (1, 210), (2, 330)):
        a = math.radians(way)
        p = (o[0] + 0.98 * math.cos(a), o[1] + 0.98 * math.sin(a))
        b = math.radians(way + 38)
        q = (o[0] + 1.72 * math.cos(b), o[1] + 1.72 * math.sin(b))
        plain(c, o, p, 0.32, 0.24)
        atom(c, p, "N", r=0.24)
        atom(c, q, "N", r=0.24)
        pair(c, q, way + 60, 0.36, element="N", size=1.7)
        bridge(c, p, q, o, 0.24, BOW, bulge=1.35)
    metal(c, o, "Co", 0.32)
    assert HUE["N"]
