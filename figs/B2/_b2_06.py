"""Shared by the figures of B2, Chapter 6: the numbers of the text, small molecules with letters, cells, sugar and ethanol.

The functions assert the numbers of the text, so a change of one of them stops the figures.
"""

import math

from _b2 import CARBON, ELECTRON, GIBBS, GREY, PHOSPHATE, PROTON, RIGHT, STRUT, WRONG, adp, atp, cross, hook, page, phosphate, proton, tray
from _b2_plot import FINE, INK, Plot, card, rect, words
from chb.figlib import BACK, FILL, FULL, figure, tint

HEAT, SUGAR, YEAST, OXYGEN, GAS = "#BE123C", "#0F766E", "#B45309", "#B91C1C", "#64748B"
LACTATE, ALCOHOL = "#7C2D12", "#4D7C0F"
MOLAR = {"glucose": 180.16, "CO2": 44.01, "ethanol": 46.07, "sucrose": 342.30}
LITRES = 24.79                            # one mole of a gas at 25 °C and 1 bar
BURNED, FERMENTED = 30.0, 2.0             # ATP from one glucose


def near(x, y, digits):
    assert round(x, digits) == y, (x, y)


def need(share, atp_wanted=60.0):
    """Glucose for so many ATP if a share of it is burned."""
    return atp_wanted / (BURNED * share + FERMENTED * (1 - share))


for _x, _n in ((0, 30.0), (0.1, 12.5), (1, 2.0)):
    near(need(_x), _n, 1)
near(2 * 10 / MOLAR["glucose"] * MOLAR["CO2"], 4.9, 1)
near(4 * 10 / MOLAR["sucrose"] * MOLAR["CO2"], 5.1, 1)
LIMIT = 4 * 10 / MOLAR["sucrose"] * MOLAR["CO2"]

# the cup of the lab, invented: minutes, foam in cm, gas in g
MINUTES = (0, 10, 20, 30, 40, 50, 60)
FOAM = (0, 1.0, 3.2, 5.0, 5.6, 5.4, 5.0)
GONE = (0, 0.05, 0.2, 0.6, 1.0, 1.4, 1.8)
near(GONE[-1] / LIMIT, 0.35, 2)


def sugar(c, x, y, r=0.3, ink=SUGAR, words_=""):
    """One glucose as a hexagon."""
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint(ink, 0.78), color=ink, width=1.1)
    if words_:
        words(c, x, y - r - 0.27, words_, ink)


def group(c, x, y, said, colour=INK, r=0.24, fill="white"):
    """The letters of an atom or of a group on a white disc, so that the bonds end before it."""
    c.circle((x, y), r, fill=fill, color=None)
    c.text((x, y), said, color=colour, gap=0)


def bond(c, p, q, order=1, colour=INK, width=1.1, a=0.24, b=0.24, dash="solid"):
    """A bond from the middle of one group to that of the other. a and b are the free ends."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for s in ((0,) if order == 1 else (-0.055, 0.055)):
        c.segment((p[0] + a * u[0] - s * u[1], p[1] + a * u[1] + s * u[0]), (q[0] - b * u[0] - s * u[1], q[1] - b * u[1] + s * u[0]), color=colour, width=width, dash=dash)


def minus(c, x, y, r=0.105, colour=HEAT):
    """One negative charge."""
    c.circle((x, y), r, fill="white", color=colour, width=0.9)
    c.segment((x - 0.6 * r, y), (x + 0.6 * r, y), color=colour, width=1.0)


def pair(c, x, y, turn, r=0.05, half=0.09, colour=ELECTRON):
    """Two electrons at (x, y); the dots stand across the direction `turn` in degrees."""
    t = math.radians(turn + 90)
    for s in (-1, 1):
        c.circle((x + s * half * math.cos(t), y + s * half * math.sin(t)), r, fill=colour, color=None)


def bent(c, p, q, bow, colour=ELECTRON, width=1.4):
    """A curved arrow for two electrons from p to q. bow is how far it stands out to the left of the way."""
    d = math.dist(p, q)
    n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    m = ((p[0] + q[0]) / 2 + 2 * bow * n[0], (p[1] + q[1]) / 2 + 2 * bow * n[1])
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (k / 24 for k in range(25))]
    c.path(pts, color=colour, width=width, arrow="->")


def oval(c, x, y, a, b, colour, fill=None, width=1.4, n=60):
    c.polygon([(x + a * math.cos(2 * math.pi * k / n), y + b * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill or tint(colour, 0.9), color=colour, width=width)


def cup(c, x, y, w, h, level, foam=0.0, liquid="#FDE68A", froth="#FEF3C7"):
    """An open cup with its bottom at (x, y): water up to `level` and foam above it, both in cm of the drawing."""
    def side(v):
        return w / 2 * (0.84 + 0.16 * v / h)
    for lo, hi, ink in ((0.05, level, liquid), (level, level + foam, froth)):
        if hi > lo:
            c.polygon([(x - side(lo) + 0.04, y + lo), (x + side(lo) - 0.04, y + lo), (x + side(hi) - 0.04, y + hi), (x - side(hi) + 0.04, y + hi)], fill=ink, color=None)
    if foam > 0.2:
        for i in range(int(foam / 0.2)):
            for k in range(int(w / 0.27)):
                u, v = x - w / 2 + 0.3 + 0.25 * k + 0.12 * (i % 2), level + 0.12 + 0.2 * i
                if abs(u - x) < side(v) - 0.14:
                    c.circle((u, y + v), 0.09, fill="white", color="#D6A95B", width=0.5)
    c.path([(x - side(h), y + h), (x - side(0), y), (x + side(0), y), (x + side(h), y + h)], color=GREY, width=1.5)


def model(c, x, y, said="invented", pos="left"):
    words(c, x, y, said, GREY, pos=pos)


CH3, COO, CO2 = r"$\mathrm{CH_3}$", r"$\mathrm{COO^-}$", r"$\mathrm{CO_2}$"
NADH, NAD = "NADH", r"$\mathrm{NAD^+}$"



def from_tray(c, third, product, before, giver):
    """The hydride goes from a full tray to a C=O carbon. third is the third group on this carbon: H, or the charged end of pyruvate."""
    ink = ELECTRON
    wide = 0.24 if third == "H" else 0.42
    x = 3.75
    tray(c, 1.0, 3.0, full=True, words="", r=0.45)
    words(c, 1.0, 2.2, NADH, ink)
    bond(c, (1.0, 3.0), (2.2, 3.0), a=0.45, colour=ink, width=1.4)
    group(c, 2.2, 3.0, "H", ink)
    group(c, x, 3.0, "C")
    group(c, x, 4.35, "O", OXYGEN)
    bond(c, (x, 3.0), (x, 4.35), 2)
    group(c, x + 1.05, 2.1, CH3, r=0.36)
    bond(c, (x, 3.0), (x + 1.05, 2.1), b=0.36)
    group(c, x - 0.75, 1.75, third, r=wide)
    bond(c, (x, 3.0), (x - 0.75, 1.75), b=wide)
    group(c, x + 1.75, 4.75, r"$\mathrm{H^+}$", PROTON, r=0.32)
    words(c, x + 1.35, 5.35, giver, GREY)
    bent(c, (1.78, 3.1), (x - 0.27, 3.12), 0.38)
    bent(c, (x + 0.12, 3.68), (x + 0.3, 4.3), -0.3)
    bent(c, (x + 0.12, 4.62), (x + 1.4, 4.85), 0.18)
    words(c, 3.6, 0.75, before)
    c.arrow((6.35, 3.0), (7.55, 3.0), color=INK, width=1.6)
    tray(c, 8.35, 3.0, full=False, words="", r=0.45)
    words(c, 8.35, 2.2, NAD, ink)
    words(c, 9.15, 3.0, "+")
    x = 11.0
    group(c, x, 3.0, "C")
    group(c, x, 4.35, "OH", OXYGEN, r=0.32)
    bond(c, (x, 3.0), (x, 4.35), b=0.3)
    group(c, x - 1.15, 3.0, "H", ink)
    bond(c, (x - 1.15, 3.0), (x, 3.0), colour=ink, width=1.4)
    group(c, x + 1.05, 2.1, CH3, r=0.36)
    bond(c, (x, 3.0), (x + 1.05, 2.1), b=0.36)
    group(c, x - 0.75, 1.75, third, r=wide)
    bond(c, (x, 3.0), (x - 0.75, 1.75), b=wide)
    words(c, x, 0.75, product)


__all__ = [
    "ALCOHOL",
    "BACK",
    "BURNED",
    "CARBON",
    "CH3",
    "CO2",
    "COO",
    "ELECTRON",
    "FERMENTED",
    "FILL",
    "FINE",
    "FOAM",
    "FULL",
    "GAS",
    "GIBBS",
    "GONE",
    "GREY",
    "HEAT",
    "INK",
    "LACTATE",
    "LIMIT",
    "LITRES",
    "MINUTES",
    "MOLAR",
    "NAD",
    "NADH",
    "OXYGEN",
    "PHOSPHATE",
    "PROTON",
    "RIGHT",
    "STRUT",
    "SUGAR",
    "WRONG",
    "YEAST",
    "Plot",
    "adp",
    "atp",
    "bent",
    "bond",
    "card",
    "cross",
    "cup",
    "figure",
    "from_tray",
    "group",
    "hook",
    "minus",
    "model",
    "near",
    "need",
    "oval",
    "page",
    "pair",
    "phosphate",
    "proton",
    "rect",
    "sugar",
    "tint",
    "tray",
    "words",
]
