import math
import random

from _p8 import EDGE, GLASS, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, MAIN, figure

COLOURS = "real"
TC, RHOC = 647.096, 322.0


def densities(t):
    """The densities of water and of its steam in kg/m3 at t °C on the line where both are there (the equations of W. Wagner and
    A. Pruss, 1993). Below they are compared with the tables of the NIST WebBook."""
    x = 1 - (t + 273.15) / TC
    liquid = 1 + sum(b * x ** p for b, p in ((1.99274064, 1 / 3), (1.09965342, 2 / 3), (-0.510839303, 5 / 3), (-1.75493479, 16 / 3),
                                             (-45.5170352, 43 / 3), (-6.7469445e5, 110 / 3)))
    steam = sum(b * x ** p for b, p in ((-2.03150240, 2 / 6), (-2.68302940, 4 / 6), (-5.38626492, 8 / 6), (-17.2991605, 18 / 6),
                                        (-44.7586581, 37 / 6), (-63.9201063, 71 / 6)))
    return RHOC * liquid, RHOC * math.exp(steam)


for _t, _l, _v in ((300.14, 711.84, 46.278), (370.11, 450.14, 202.93)):
    assert abs(densities(_t)[0] - _l) < 0.6 and abs(densities(_t)[1] - _v) < 0.2


@figure("p8-01-edge-that-disappears", size=(FULL, 2.7), kind="particles",
        alt="Three closed cells with dots. At 100 degrees dense water below and nearly nothing above, with a sharp line between. At "
            "300 degrees the water is less dense and the steam has some dots. At 370 degrees both sides are nearly alike.")
def edge_goes(c):
    page(c, FULL, 2.7)
    rnd = random.Random(12)
    w, h, y0 = 3.5, 5.0, 1.2
    for n, t in enumerate((100, 300, 370)):
        x0 = 0.5 + 4.35 * n
        liquid, steam = densities(t)
        level = (RHOC - steam) / (liquid - steam) * h          # the cell holds as much water as at the critical point
        c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + level), (x0, y0 + level)], closed=True, color=None,
               fill=tint(WATER, 1 - 0.3 * liquid / 1000), layer=BACK)
        c.path([(x0, y0 + level), (x0 + w, y0 + level), (x0 + w, y0 + h), (x0, y0 + h)], closed=True, color=None,
               fill=tint(WATER, 1 - 0.3 * steam / 1000), layer=BACK)
        for rho, a, b in ((liquid, y0, y0 + level), (steam, y0 + level, y0 + h)):
            count = round(rho * (b - a) / 9)
            gap = 0.62 * math.sqrt(w * (b - a) / max(count, 1))
            done = []
            while len(done) < count:
                p = (rnd.uniform(x0 + 0.08, x0 + w - 0.08), rnd.uniform(a + 0.07, b - 0.07))
                if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in done):
                    done.append(p)
                    c.circle(p, 0.05, color=None, fill=EDGE, layer=MAIN)
        c.segment((x0, y0 + level), (x0 + w, y0 + level), color=tint(EDGE, (0.0, 0.35, 0.75)[n]), width=(1.6, 1.2, 0.8)[n])
        c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.12, color=GLASS, width=2.2)
        c.text((x0 + w / 2, 0.55), STRUT + f"{t} °C")
