"""Shared by the figures of Chapter 11 of E4: the constants of calcite and of the pairs, the index of a water, the numbers of Hem 1985 from
data/E4, and the small drawings that come back: a drop, a bed of limestone, a curtain, a well.

Water is blue, calcite and limestone are brown, carbon dioxide is orange, and each has its word beside it. A computed or an invented point is
an open ring, a measured one is a full dot, and the caption says which. No picture shows a real hill, cave or well.
"""

import math

from _e4_rbd import (
    BACK,
    BAD,
    BLACK,
    BROWN,
    FILL,
    FINE,
    FULL,
    GREEN,
    GREY,
    INK,
    LABEL,
    LEAF,
    MARK,
    MELT,
    METAL,
    PALE,
    RED,
    SULFUR,
    WATER,
    Plot,
    W,
    ball,
    blob,
    bold,
    card,
    cross,
    figure,
    lines,
    np,
    number,
    page,
    rect,
    ring,
    rows,
    signed,
    ten,
    tint,
    waves,
    way,
    words,
)

GAS, SOIL, CLAY, ROCK = MELT, "#6B4423", METAL, tint(BROWN, 0.72)
CA, HCO, SO, CO = "Ca$^{2+}$", "HCO$_3^-$", "SO$_4^{2-}$", "CO$_2$"
MASS = {"Ca": 40.078, "Mg": 24.305, "Na": 22.990, "NaK": 22.990, "K": 39.098, "HCO3": 61.017, "SO4": 96.06, "Cl": 35.45, "F": 18.998, "NO3": 62.004}
CHARGE = {"Ca": 2, "Mg": 2, "Na": 1, "NaK": 1, "K": 1, "HCO3": -1, "SO4": -2, "Cl": -1, "F": -1, "NO3": -1}
CALCITE = 100.087                                            # g/mol

# ------------------------------------------------------------------------------------------ calcite and the gas, 25 °C, concentrations as activities
KSP, KH, K1, K2 = 10**-8.48, 10**-1.47, 10**-6.35, 10**-10.33
CUBE = KSP * K1 * KH / K2                                    # [Ca][HCO3]^2 / P
AIR = 4.2e-4                                                 # bar


def calcium(p):
    """mol/L of calcium in water that is full of calcite under the pressure p in bar (eq:gwt-calcite-with-gas)."""
    return (CUBE * p / 4) ** (1 / 3)


def full(x):
    """The same against the dissolved carbon dioxide x in mol/L."""
    return calcium(x / KH)


def mixture(share, a=0.0030, b=0.10):
    """(x, y, y when it is full, index, y after it has dissolved calcite), in mmol/L, for the share of water B."""
    x = KH * (a * (1 - share) + b * share)
    y = calcium(a) * (1 - share) + calcium(b) * share
    lo, hi = 0.0, x
    for _ in range(80):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if full(x - d) > y + d else (lo, d)
    return 1e3 * x, 1e3 * y, 1e3 * full(x), 3 * math.log10(y / full(x)), 1e3 * (y + lo)


def short_index(ph, ca=80, hco=244):
    """eq:gwt-si-short, with mg/L."""
    return math.log10(ca / 40.08e3 * hco / 61.02e3) + ph - 10.33 + 8.48


assert [round(1e3 * MASS["Ca"] * calcium(p), 0) for p in (0.010, 0.030, 0.10)] == [56, 80, 120]
assert abs(1e3 * MASS["Ca"] * calcium(AIR) - 19.4) < 0.1      # 19.6 with the carbonate ions counted
assert [round(v, 2) for v in mixture(0.5)[:4]] == [1.75, 1.96, 2.40, -0.26]
assert [round(short_index(p), 2) for p in (6.5, 6.95, 7.5, 8.18)] == [-0.45, 0.0, 0.55, 1.23]


# ------------------------------------------------------------------------------------------ free ions and pairs
def constants(celsius):
    """log10 of K for calcite, for carbon dioxide in water and for the two steps of carbonic acid (Ball and Nordstrom 1991)."""
    t = celsius + 273.15
    q = math.log10(t)
    return (-171.9065 - 0.077993 * t + 2839.319 / t + 71.595 * q, 108.3865 + 0.01985076 * t - 6919.53 / t - 40.45154 * q + 669365 / t**2,
            -356.3094 - 0.06091964 * t + 21834.37 / t + 126.8339 * q - 1684915 / t**2, -107.8871 - 0.03252849 * t + 5151.79 / t + 38.92561 * q - 563713.9 / t**2)


PAIR = {("Ca", "HCO3"): 1.106, ("Ca", "CO3"): 3.224, ("Ca", "SO4"): 2.30, ("Mg", "HCO3"): 1.07, ("Mg", "CO3"): 2.98, ("Mg", "SO4"): 2.37}


def davies(strength, z):
    """The activity coefficient of an ion with z charges (eq:act-davies)."""
    r = math.sqrt(strength)
    return 10 ** (-0.5085 * z * z * (r / (1 + r) - 0.3 * strength))


def speciate(mg, celsius, ph):
    """{"SI": index of calcite, "free": share of the calcium, "SO4": share in pairs with sulfate, "HCO3": the same with the two carbonates}."""
    c = {k: v / MASS[k] / 1000 for k, v in mg.items() if k in MASS}
    ksp, _, _, k2 = constants(celsius)
    free = {k: c[k] for k in ("Ca", "Mg", "HCO3", "SO4")}
    strength = sum(v * CHARGE[k] ** 2 for k, v in c.items()) / 2
    for _ in range(300):
        g1, g2 = davies(strength, 1), davies(strength, 2)
        carbonate = free["HCO3"] * g1 * 10 ** (k2 + ph)
        act = {"HCO3": free["HCO3"] * g1, "CO3": carbonate, "SO4": free["SO4"] * g2}
        pair = {(m, x): 10**k * free[m] * g2 * act[x] / (g1 if x == "HCO3" else 1) for (m, x), k in PAIR.items()}
        for m in ("Ca", "Mg"):
            free[m] *= c[m] / (free[m] + sum(v for (q, _), v in pair.items() if q == m))
        free["SO4"] *= c["SO4"] / (free["SO4"] + pair["Ca", "SO4"] + pair["Mg", "SO4"])
        base = free["HCO3"] + 2 * carbonate / g2 + pair["Ca", "HCO3"] + pair["Mg", "HCO3"] + 2 * pair["Ca", "CO3"] + 2 * pair["Mg", "CO3"]
        free["HCO3"] *= c["HCO3"] / base
        strength = 2 * (free["Ca"] + free["Mg"] + free["SO4"] + carbonate / g2) + (free["HCO3"] + pair["Ca", "HCO3"] + pair["Mg", "HCO3"] + sum(c.get(k, 0) for k in ("Na", "NaK", "K", "Cl", "NO3", "F"))) / 2
    return {"SI": math.log10(free["Ca"] * g2 * carbonate) - ksp, "free": free["Ca"] / c["Ca"], "SO4": pair["Ca", "SO4"] / c["Ca"], "HCO3": (pair["Ca", "HCO3"] + pair["Ca", "CO3"]) / c["Ca"]}


def spring(name):
    """({substance: mg/L}, °C, pH) of data/E4/springs-hem-1985. A temperature or a pH that is missing is None."""
    sheet = {r["substance"]: float(r[name]) for r in rows("springs-hem-1985", "springs.csv") if r[name] != "-"}
    return {k: v for k, v in sheet.items() if k in MASS}, sheet.get("degree_C"), sheet.get("pH")


BIG = spring("big_spring")
assert round(speciate(*BIG)["SI"], 2) == -0.18
assert round(speciate(*spring("blackbird_spring"))["SI"], 2) == 0.42

# ------------------------------------------------------------------------------------------ the sea and the mean river
SEA = {r["substance"]: float(r["sea"]) for r in rows("sea-and-river", "waters.csv") if r["river"] != "-"}
RIVER = {r["substance"]: float(r["river"]) for r in rows("sea-and-river", "waters.csv") if r["river"] != "-"}
OLD = {r["element"]: float(r["years"]) for r in rows("sea-and-river", "times-of-1963.csv")}
STAY = 37000                                                 # years of river water in the sea
NAMES = {"Cl": "chloride", "Na": "sodium", "SO4": "sulfate", "Mg": "magnesium", "Ca": "calcium", "K": "potassium", "HCO3": "hydrogencarbonate", "SiO2": "silica"}


def stay(s):
    """Years that a substance stays in the sea (eq:gwt-time)."""
    return SEA[s] / RIVER[s] * STAY


assert [round(stay(s) / 1e6, 1) for s in ("Cl", "Na", "Mg", "Ca")] == [122.3, 75.4, 14.9, 1.1]


# ------------------------------------------------------------------------------------------ small drawings
def drop(c, x, y, r, color=WATER, k=0.72, width=1.2, layer=FILL):
    """A hanging drop with its middle at (x, y) and its tip 1.7 r above it."""
    pts = [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(math.radians(148), math.radians(392), 30)]
    c.polygon([(x, y + 1.75 * r)] + pts, fill=tint(color, k), color=color, width=width, layer=layer)


def gas(c, x, y, r=0.3, name=True, layer=MARK):
    """A molecule of carbon dioxide as an orange circle with its name."""
    c.circle((x, y), r, color=GAS, fill=tint(GAS, 0.8), width=1.0, layer=layer)
    if name:
        words(c, x, y, CO, color=GAS, size=FINE)


def joints(c, x0, y0, x1, y1, bed=0.75, block=1.5, seed=1, color=None, width=0.6):
    """The beds and the upright cracks of a limestone in a frame."""
    color, rng = color or tint(BROWN, 0.35), np.random.default_rng(seed)
    y, odd = y0 + bed, 0
    while y < y1 + bed:
        if y < y1:
            c.segment((x0, y), (x1, y), color=color, width=width, layer=BACK)
        x = x0 + block * (0.5 if odd else 1) + float(rng.uniform(-0.15, 0.15))
        while x < x1 - 0.1:
            c.segment((x, y - bed), (x, min(y, y1)), color=color, width=width, layer=BACK)
            x += block
        y, odd = y + bed, 1 - odd


def tree(c, x, y, s=1.0):
    """A small tree that stands at (x, y)."""
    c.segment((x, y), (x, y + 0.45 * s), color=SOIL, width=2.0, layer=FILL)
    c.polygon(blob(x, y + 0.75 * s, 0.38 * s, int(97 * x) + 3, rough=0.12), fill=tint(LEAF, 0.45), color=LEAF, width=0.9, layer=FILL)


def cloud(c, x, y, s=1.0):
    for dx, dy, r in ((-0.55, 0, 0.3), (-0.12, 0.18, 0.42), (0.42, 0.05, 0.34)):
        c.circle((x + s * dx, y + s * dy), s * r, color=None, fill=tint(GREY, 0.6), layer=FILL)
    rect(c, x - 0.6 * s, y - 0.3 * s, x + 0.5 * s, y, color=None, fill=tint(GREY, 0.6))


def rain(c, x0, x1, y0, y1, step=0.42, seed=2):
    rng = np.random.default_rng(seed)
    for x in np.arange(x0, x1, step):
        for y in np.arange(y0, y1, 0.75):
            u, v = float(x + rng.uniform(-0.1, 0.1)), float(y + rng.uniform(0, 0.35))
            c.segment((u, v + 0.28), (u - 0.07, v), color=WATER, width=1.1, layer=BACK)


def icicle(c, x, y, h, b, color=BROWN, k=0.5, up=False):
    """A hanging stone with its root at (x, y), of the length h and the width b; with up=True one that stands."""
    s = 1 if up else -1
    c.polygon([(x - b / 2, y), (x - b / 4, y + s * 0.5 * h), (x - 0.04, y + s * h), (x + 0.04, y + s * h), (x + b / 4, y + s * 0.5 * h), (x + b / 2, y)], fill=tint(color, k), color=color, width=0.9, layer=FILL)


def smooth(points, n=12):
    """A round line through the points (Catmull and Rom)."""
    p = [points[0]] + list(points) + [points[-1]]
    out = []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(float(0.5 * (2 * b[i] + (d[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * d[i] - e[i]) * t**2 + (3 * b[i] - a[i] - 3 * d[i] + e[i]) * t**3)) for i in (0, 1)))
    return out + [tuple(points[-1])]


def curtain(c, x0, x1, top, lengths, color=BROWN, k=0.6):
    """A curtain of stone that hangs from the line top(x), with one tip for each length."""
    n, pts = len(lengths), []
    b = (x1 - x0) / n
    for j, h in enumerate(lengths):
        x = x0 + (j + 0.5) * b
        notch = 0.45 * h
        pts += [(x - 0.5 * b, top(x - 0.5 * b) - notch), (x - 0.2 * b, top(x) - 0.85 * h), (x, top(x) - h), (x + 0.2 * b, top(x) - 0.85 * h)]
    pts.append((x1, top(x1) - 0.45 * lengths[-1]))
    c.polygon([(x0, top(x0))] + pts + [(x1, top(x1))], fill=tint(color, k), color=color, width=1.0, layer=FILL)
    for j in range(1, n):
        x = x0 + j * b
        c.segment((x, top(x) - 0.05), (x, top(x) - 0.38 * min(lengths[j - 1], lengths[j])), color=color, width=0.7, layer=MARK)


def crystal(c, x, y, s, color=BROWN, k=0.5, width=1.1, layer=FILL):
    """A small rhomb of calcite with its middle at (x, y)."""
    c.polygon([(x - s, y - 0.55 * s), (x + 0.6 * s, y - 0.55 * s), (x + s, y + 0.55 * s), (x - 0.6 * s, y + 0.55 * s)], fill=tint(color, k), color=color, width=width, layer=layer)


def head(c, x, y, k, color=INK):
    """A number in a circle, for the steps and the places of a picture."""
    c.circle((x, y), 0.27, color=color, fill="white", width=1.2, layer=LABEL)
    words(c, x, y, str(k), color=color)


__all__ = ["AIR", "BACK", "BAD", "BIG", "BLACK", "BROWN", "CA", "CALCITE", "CLAY", "CO", "FILL", "FINE", "FULL", "GAS", "GREEN", "GREY", "HCO", "INK", "KH", "LABEL", "LEAF", "MARK", "MASS", "MELT", "METAL", "NAMES", "OLD", "PALE", "Plot",
           "RED", "RIVER", "ROCK", "SEA", "SO", "SOIL", "SULFUR", "W", "WATER", "ball", "blob", "bold", "calcium", "card", "cloud", "cross", "crystal", "curtain", "drop", "figure", "full", "gas", "head", "icicle", "joints", "lines", "math",
           "mixture", "np", "number", "page", "rain", "rect", "ring", "short_index", "signed", "smooth", "speciate", "spring", "stay", "ten", "tint", "tree", "waves", "way", "words"]
