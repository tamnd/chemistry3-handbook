"""Shared by the figures of P2, Chapter 10: the ions with their charges, the stone, the water, the constants of the U.S.
Geological Survey, and the balance of limestone with carbon dioxide. A number that the text gives is checked here."""

import math

from _p2_02 import CLEAR, MARK, places, sign, tint

from chb.figlib import BACK
from chb.figlib import elements as el

STONE = "#D8CBB2"        # limestone
STONE_LINE = "#8C7B5C"
CARBONATE = "#9AA3AE"
OH = "#6A3FA0"
ACID = "#B3372B"         # oxonium, and what an acid does

# log10 K at 25 degrees, Ball and Nordstrom 1991, Table 2
LOGK = {"AgCl": -9.75, "AgBr": -12.27, "AgI": -16.07, "BaSO4": -9.97, "SrSO4": -6.63, "PbSO4": -7.79, "CaSO4": -4.58,
        "CaF2": -10.60, "PbI2": -8.07, "PbF2": -7.44, "Mg(OH)2": 16.84 - 28.00, "Ca(OH)2": 22.80 - 28.00}
KSP = 10 ** -8.48        # calcite
K1, K2, KH, KW = 10 ** -6.35, 10 ** -10.33, 10 ** -1.47, 1e-14
MASS = {"AgCl": 143.32, "AgBr": 187.77, "AgI": 234.77, "BaSO4": 233.39, "SrSO4": 183.68, "PbSO4": 303.3, "CaSO4": 136.14,
        "CaF2": 78.07, "PbI2": 461.0, "PbF2": 245.2, "Mg(OH)2": 58.32, "Ca(OH)2": 74.09, "CaCO3": 100.09}
TWO = ("CaF2", "PbI2", "PbF2", "Mg(OH)2", "Ca(OH)2")     # one metal ion with two others


def solubility(name):
    k = 10 ** LOGK[name]
    return (k / 4) ** (1 / 3) if name in TWO else math.sqrt(k)


assert round(solubility("AgCl") * 1e5, 1) == 1.3 and round(solubility("CaF2") * 1e4, 2) == 1.84
assert round(solubility("AgCl") * MASS["AgCl"] * 1000, 1) == 1.9 and round(solubility("CaF2") * MASS["CaF2"] * 1000) == 14


def halves(up, lo, hi):
    """The place where the function `up`, which is negative at lo and positive at hi, is zero."""
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if up(m) > 0 else (m, hi)
    return (lo + hi) / 2


def cave(p, ksp=KSP, k1=K1, k2=K2, kh=KH, kw=KW):
    """Water in balance with calcite and with carbon dioxide at p bar. The ions ignore each other. All in mol/L."""
    def parts(ph):
        h = 10 ** -ph
        co2 = kh * p
        hco3 = k1 * co2 / h
        co3 = k2 * hco3 / h
        return {"h": h, "co2": co2, "hco3": hco3, "co3": co3, "ca": ksp / co3, "oh": kw / h}

    def minus(ph):
        w = parts(ph)
        return w["hco3"] + 2 * w["co3"] + w["oh"] - w["h"] - 2 * w["ca"]

    ph = halves(minus, 3, 12)
    return {"ph": ph, **parts(ph)}


SOIL, AIR = cave(0.010), cave(4.2e-4)
assert round(SOIL["ph"], 2) == 7.26 and round(SOIL["ca"] * 100090) == 139
assert round(AIR["ph"], 2) == 8.18 and round(AIR["ca"] * 100090) == 49

# name: radius in the drawing, colour, charge
KIND = {"Ca^2+": (0.42, el.colour("Ca"), 2), "CO3^2-": (0.6, CARBONATE, -2), "Ag+": (0.44, el.colour("Ag"), 1),
        "Cl-": (0.56, el.colour("Cl"), -1), "F-": (0.4, el.colour("F"), -1), "I-": (0.66, el.colour("I"), -1),
        "Mg^2+": (0.36, el.colour("Mg"), 2), "OH-": (0.44, OH, -1), "HCO3-": (0.6, "#C6CCD3", -1),
        "H3O+": (0.42, ACID, 1), "NO3-": (0.58, el.colour("N"), -1), "Na+": (0.42, el.colour("Na"), 1),
        "Pb^2+": (0.5, "#6F7A86", 2), "SO4^2-": (0.6, el.colour("S"), -2), "Ba^2+": (0.52, el.colour("Ba"), 2)}


def disc(c, p, name, scale=1.0, ring=None):
    """An ion as a disc with one sign for each unit of charge. `ring` marks it."""
    r, colour, q = KIND[name]
    r *= scale
    if ring:
        c.circle(p, r + 0.14, color=ring, width=1.4, fill="white")
    c.circle(p, r, color="ink", width=0.5, fill=colour)
    n, s = abs(q), 0.4 * r if abs(q) == 1 else 0.24 * r
    for k in range(n):
        sign(c, (p[0] + (k - (n - 1) / 2) * 0.82 * r, p[1]), "+" if q > 0 else "-", s)


def box(c, x0, y0, x1, y1, fill=CLEAR):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, closed=True, layer=BACK, fill=fill)
    c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.6)


def spread(c, counts, x0, y0, x1, y1, seed, gap=0.12, scale=1.0):
    """The particles of `counts` at random places in the box."""
    order = [n for n, k in counts.items() for _ in range(k)]
    spots = places(x0, y0, x1, y1, [KIND[n][0] * scale for n in order], seed=seed, gap=gap)
    for n, p in zip(order, spots, strict=True):
        disc(c, p, n, scale)
    return spots


def charge(counts):
    return sum(KIND[n][2] * k for n, k in counts.items())


def block(c, x, y, columns, rows, pair=("Ca^2+", "CO3^2-"), step=1.12, scale=1.0, skip=()):
    """The edge of a crystal: rows of ions that change places, drawn flat. `skip` are places that are empty."""
    out = []
    for j in range(rows):
        for i in range(columns):
            if (i, j) in skip:
                continue
            p = (x + i * step, y + j * step)
            disc(c, p, pair[(i + j) % 2], scale)
            out.append((p, pair[(i + j) % 2]))
    return out


def rows(c, items, y0, step=1.0, x=0.0, width=1.0):
    for k, words in enumerate(items):
        c.text((x, y0 - k * step), words, pos="right", gap=0)


def bar(c, f, x0, y0, x1, y1, fill, width=0.5):
    """A filled rectangle between two points of the frame f."""
    a, b = f(x0, y0), f(x1, y1)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color="ink", width=width, fill=fill)


def proton(c, p, r, turn):
    """A small white hydrogen at the edge of a disc with radius r, in the direction `turn` in degrees."""
    a = math.radians(turn)
    c.circle((p[0] + 1.15 * r * math.cos(a), p[1] + 1.15 * r * math.sin(a)), 0.2, color="ink", width=0.5, fill="white")


def carbonate(c, p, protons=(), scale=1.0):
    """A carbonate ion with the protons that it has taken, at the angles in `protons`."""
    r, q = KIND["CO3^2-"][0] * scale, 2 - len(protons)
    for turn in protons:
        proton(c, p, r, turn)
    c.circle(p, r, color="ink", width=0.5, fill=tint(CARBONATE, 0.22 * len(protons)))
    for k in range(q):
        sign(c, (p[0] + (k - (q - 1) / 2) * 0.82 * r, p[1]), "-", 0.24 * r)


def dioxide(c, p, r=0.26, turn=0.0):
    """A molecule of carbon dioxide, straight."""
    a = math.radians(turn)
    for d in (-1, 1):
        c.circle((p[0] + d * 1.5 * r * math.cos(a), p[1] + d * 1.5 * r * math.sin(a)), r, color="ink", width=0.5, fill=el.colour("O"))
    c.circle(p, 0.95 * r, color="ink", width=0.5, fill=el.colour("C"))


__all__ = ["CLEAR", "MARK", "places", "tint", "sign"]
