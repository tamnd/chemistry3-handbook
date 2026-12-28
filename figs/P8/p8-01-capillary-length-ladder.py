import math

from _p8 import EDGE, GREY, STRUT, WATER, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

EARTH, MOON = 9.80665, 1.62
# name, tension mN/m, density kg/m3, gravity, value in the text (mm)
ROWS = [("nitrogen, 77 K", 8.9, 807, EARTH, 1.06), ("hexane", 17.9, 655, EARTH, 1.67), ("methanol", 22.1, 786, EARTH, 1.69),
        ("benzene", 28.2, 873, EARTH, 1.81), ("mercury", 485.5, 13534, EARTH, 1.91), ("water", 72.0, 997, EARTH, 2.71),
        ("water on the Moon", 72.0, 997, MOON, 6.68)]


@figure("p8-01-capillary-length-ladder", size=(FULL, 2.6), kind="graph",
        alt="Seven bars from 0 to 7 millimetres: nitrogen 1.1, hexane 1.7, methanol 1.7, benzene 1.8, mercury 1.9, water 2.7 and "
            "water on the Moon 6.7.")
def lengths(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 7), (0, 7), box=(3.7, 1.2, 12.5, 6.2))
    f.axes("", "", xticks=range(8), yticks=[], over=(0.15, 0.0))
    for n, (name, gamma, rho, g, value) in enumerate(ROWS):
        y = 6.5 - n
        length = 1000 * math.sqrt(gamma / 1000 / (rho * g))
        assert abs(length - value) < 0.02, (name, length)
        p, q = f(0, y - 0.27), f(length, y + 0.27)
        moon = g == MOON
        c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=GREY if moon else EDGE, width=0.7,
               fill=tint(GREY if moon else WATER, 0.6))
        c.text(f(length, y), f"{length:.1f}", pos="right", gap=4)
        c.text(f(0, y), STRUT + name, pos="left", gap=3)
    c.text(f(3.5, 0) - (0, 0.85), STRUT + "capillary length, mm")
