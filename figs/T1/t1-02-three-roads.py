"""T1, Chapter 2, Section 2. Mass, volume and amount as three towns, with a road between each two."""

import math

from _t1 import BACK, GREY, MASS, SUGAR, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 2.6
TOWNS = {"mass": ((2.1, 5.2), MASS, "g or kg"), "amount": ((11.3, 5.2), SUGAR, "mol"), "volume": ((6.7, 1.25), WATER, "L")}


def road(c, a, b, gap=1.0):
    (x0, y0), (x1, y1) = TOWNS[a][0], TOWNS[b][0]
    d = math.hypot(x1 - x0, y1 - y0)
    u = ((x1 - x0) / d, (y1 - y0) / d)
    p, q = (x0 + gap * u[0], y0 + gap * u[1]), (x1 - gap * u[0], y1 - gap * u[1])
    for s in (-0.13, 0.13):
        o = (-s * u[1], s * u[0])
        c.segment((p[0] + o[0], p[1] + o[1]), (q[0] + o[0], q[1] + o[1]), color=GREY, width=1.0)
    c.segment(p, q, color=GREY, width=0.7, dash="dashed")


@figure("t1-02-three-roads", size=(FULL, H), kind="drawing",
        alt="Three towns in a triangle: mass in grams or kilograms, amount in moles, volume in litres. The road from mass to amount is the molar mass M: divide by M, back multiply by M. The road from mass to volume is the density rho: divide by rho, back multiply. The road from amount to volume is the molar volume V m: multiply, back divide. At this road stands a note: for a gas, ask for temperature and pressure.")
def way(c):
    page(c, FULL, H)
    road(c, "mass", "amount", 1.55)
    road(c, "mass", "volume", 1.35)
    road(c, "amount", "volume", 1.35)
    for name, ((x, y), colour, unit) in TOWNS.items():
        c.rounded_rect(x - 1.35, y - 0.65, x + 1.35, y + 0.65, 0.3, color=colour, width=1.4, fill=tint(colour, 0.85), layer=BACK)
        words(c, x, y + 0.03, [name, f"in {unit}"])
    words(c, 6.7, 6.0, "molar mass M")
    words(c, 6.7, 4.6, ["to the amount: divide by M", "to the mass: multiply by M"], colour="mutedtext")
    words(c, 2.35, 2.75, ["density ρ", "to the volume: divide", "to the mass: multiply"])
    words(c, 11.1, 2.75, ["molar volume", "to the volume: multiply", "to the amount: divide", "for a gas, first ask", "for T and p"])
