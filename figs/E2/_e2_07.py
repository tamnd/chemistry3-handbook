"""Shared by the figures of E2, Chapter 7: the ions with their colours, columns of charge, the pH of clean rain and of a lake, a
scale in powers of ten for a plot, and small drawings of glasses, tables and fish.

Each ion keeps one colour in the chapter, and its name or its formula stands on it or beside it. The constants of `rain_ph` and
`lake_ph` are those of the text, for 25 degrees Celsius.
"""

from _e2_03 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    bubble,
    card,
    ch,
    cloud,
    drop,
    figure,
    flow,
    ground,
    house,
    leaf,
    lines,
    math,
    meadow,
    mix,
    np,
    page,
    person,
    plant,
    rows,
    sign,
    spread,
    sun,
    ten,
    tint,
    way,
    words,
)
from chb.figlib import molecules
from chb.figlib.tikz import Canvas

KH, KA = 0.0345, 4.45e-7                  # mol/(L atm) and the first constant of carbonic acid, both at 25 degrees Celsius
AIR_2025 = 425.6                          # ppm
STONE, CLAY = "#E7DFC9", "#C08457"        # limestone and the soil

# the ions: name, colour, molar mass in g/mol, number of charges
IONS = {
    "Ca": ("Ca²⁺", "#0F766E", 40.078, 2), "Mg": ("Mg²⁺", "#65A30D", 24.305, 2), "Na": ("Na⁺", "#D97706", 22.990, 1),
    "K": ("K⁺", "#A16207", 39.098, 1), "H": ("H⁺", STUFF, 1.008, 1), "NH4": ("NH₄⁺", "#9D174D", 18.039, 1),
    "HCO3": ("HCO₃⁻", "#2563EB", 61.017, 1), "SO4": ("SO₄²⁻", "#7C3AED", 96.06, 2), "Cl": ("Cl⁻", "#C2410C", 35.45, 1),
    "F": ("F⁻", GREY, 18.998, 1), "NO3": ("NO₃⁻", "#4B5563", 62.005, 1),
}
SPELL = {"Ca": "calcium", "Mg": "magnesium", "Na": "sodium", "K": "potassium", "H": "hydrogen ions", "HCO3": "hydrogencarbonate", "SO4": "sulfate",
         "Cl": "chloride", "F": "fluoride", "NO3": "nitrate"}
TEX = {"Ca": r"$\mathsf{Ca^{2+}}$", "Mg": r"$\mathsf{Mg^{2+}}$", "Na": r"$\mathsf{Na^+}$", "K": r"$\mathsf{K^+}$", "H": r"$\mathsf{H^+}$",
       "NH4": r"$\mathsf{NH_4^+}$", "HCO3": r"$\mathsf{HCO_3^-}$", "SO4": r"$\mathsf{SO_4^{2-}}$", "Cl": r"$\mathsf{Cl^-}$", "F": r"$\mathsf{F^-}$",
       "NO3": r"$\mathsf{NO_3^-}$"}

# milligrams in a litre, from Hem 1985, tables 2 and 3, as data/P2/rivers-hem-1985 and the text have them
MISSISSIPPI = {"Ca": 38, "Mg": 10, "Na": 20, "K": 2.9, "HCO3": 113, "SO4": 51, "Cl": 24, "F": 0.3, "NO3": 2.4}
AMAZON = {"Ca": 4.3, "Mg": 1.1, "Na": 1.8, "HCO3": 19, "SO4": 3.0, "Cl": 1.9, "F": 0.2, "NO3": 0.1}
SEA = {"Ca": 422, "Mg": 1316, "Na": 11049, "K": 409, "HCO3": 107, "SO4": 2780, "Cl": 19833}
PLUS, MINUS = ("Ca", "Mg", "Na", "K", "NH4", "H"), ("HCO3", "SO4", "Cl", "F", "NO3")


def charge(ion, mg):
    """Millimoles of charge in a litre for the milligrams of an ion."""
    return mg / IONS[ion][2] * IONS[ion][3]


def sides(water):
    """The two columns of a water that is given in mg/L: plus and minus, each a list of (ion, millimoles of charge)."""
    return [[(i, charge(i, water[i])) for i in side if i in water] for side in (PLUS, MINUS)]


def rain_ph(ppm):
    """The pH of water with nothing in it but carbon dioxide: eq:rvr-rain."""
    return -0.5 * np.log10(KA * KH * np.asarray(ppm, float) * 1e-6)


def lake_ph(buffer, ppm=AIR_2025):
    """The pH of a water with the buffer in micromoles in a litre that is open to the air."""
    a = np.asarray(buffer, float) * 1e-6
    k = 4 * KA * KH * ppm * 1e-6
    root = np.sqrt(a * a + k)
    return -np.log10(np.where(a > 0, k / 2 / (a + root), (root - a) / 2))


# ------------------------------------------------------------------------------------------------ columns of charge
def column(c, x, y0, w, parts, per, side="left", names=True, least=0.36, size=FINE):
    """A column of charge that stands on (x, y0) and is w wide. parts are (ion, charge) from the ground up, per the centimetres of one
    unit. A part that is too low for its name has it beside the column. Gives the height of its top."""
    y, used = y0, y0 - 1.0
    for ion, amount in parts:
        h = per * amount
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(IONS[ion][1], 0.55), color=IONS[ion][1], width=0.9, layer=FILL)
        if names:
            m = y + h / 2
            if h >= least:
                words(c, x + w / 2, m, TEX[ion], size=size)
            else:
                m = max(m, used + 0.36)
                used = m
                e = x if side == "left" else x + w
                s = -1 if side == "left" else 1
                c.segment((e, y + h / 2), (e + 0.16 * s, m), color="muted", width=0.5)
                words(c, e + 0.2 * s, m, TEX[ion], pos=side, size=size)
        y += h
    return y


def pair(c, x, y0, w, plus, minus, per, gap=0.12, **kw):
    """The two columns of a water beside each other, the plus ions left. x is the middle. Gives the heights of the two tops."""
    a = column(c, x - gap / 2 - w, y0, w, plus, per, "left", **kw)
    b = column(c, x + gap / 2, y0, w, minus, per, "right", **kw)
    words(c, x - gap / 2 - w / 2, y0 - 0.3, "plus", size=FINE)
    words(c, x + gap / 2 + w / 2, y0 - 0.3, "minus", size=FINE)
    return a, b


def missing(c, x0, x1, y0, y1, text=(), side="left", up=0.0):
    """A dashed empty place for the charge that lacks, with words beside it."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color=STUFF, width=1.2, dash="dashed")
    for k, t in enumerate(text):
        words(c, x0 - 0.12 if side == "left" else x1 + 0.12, (y0 + y1) / 2 + up - 0.4 * (k - (len(text) - 1) / 2), t, STUFF, pos=side, size=FINE)


# ------------------------------------------------------------------------------------------------ small drawings
def tumbler(c, x, y, w=1.6, h=2.4, level=0.8, water=BLUE, k=0.5):
    """A drinking glass that stands on (x, y), a little wider above. Gives the height of the water."""
    r = lambda t: w / 2 * (0.84 + 0.16 * t)
    top = y + 0.08 + level * (h - 0.08)
    t = (top - y) / h
    if level:
        c.polygon([(x - r(0), y + 0.08), (x + r(0), y + 0.08), (x + r(t), top), (x - r(t), top)], fill=tint(water, k), color=None, layer=FILL)
        c.segment((x - r(t), top), (x + r(t), top), color=WATER, width=1.1)
    c.path([(x - r(1), y + h), (x - r(0), y), (x + r(0), y), (x + r(1), y + h)], color=INK, width=1.5)
    return top


def heap(c, x, y, volume, color="#F3F4F6", seed=1):
    """A heap of white grains on (x, y). volume is in cubic centimetres of the page: a cone twice as wide as three heights."""
    h = (volume / (0.75 * math.pi)) ** (1 / 3)
    r = 1.5 * h
    rng = np.random.default_rng(seed)
    edge = [(x - r + 2 * r * t, y + h * (1 - abs(2 * t - 1)) ** 0.9 + (0.03 * h * rng.uniform(-1, 1) if 0 < t < 1 else 0)) for t in np.linspace(0, 1, 25)]
    c.polygon(edge, fill=color, color=INK, width=0.9)
    for _ in range(int(60 * h)):
        t = rng.uniform(-0.85, 0.85)
        c.point((x + r * t, y + 0.85 * h * (1 - abs(t)) * rng.uniform(0.08, 0.95)), color=GREY, r=0.4)
    return r, h


A, B = 0.78, 0.78 * 0.5                     # places of the balls in units of a heavy ball: a bond of two heavy atoms, and half of it
SHAPES = {"HCO3-": [("C", 0.0, 0.0), ("O", 0.0, A), ("O", -A * 0.866, -B), ("O", A * 0.866, -B), ("H", A * 0.866 + 0.67, -B + 0.02)]}


def gas(c, x, y, name="CO2", r=0.16, turn=0.0, show="none"):
    """A molecule or an ion of several atoms with its middle at (x, y). r is the radius of a heavy atom."""
    ch.molecule(c, (x, y), name, r=r, turn=turn, show=show, shapes=SHAPES)


def bead(c, x, y, ion, r=0.35, size=FINE):
    """An ion of one atom, as a ball in its colour with its formula."""
    c.circle((x, y), r, color=IONS[ion][1], fill=tint(IONS[ion][1], 0.6), width=1.0)
    words(c, x, y, TEX[ion], size=size)


def rain(c, x0, x1, y0, y1, n=14, color=WATER, seed=3, lean=0.12):
    """Falling rain in a frame."""
    for x, y in spread(n, x0, y0 + 0.35, x1, y1, seed, 0.4):
        c.segment((x, y), (x - lean, y - 0.35), color=color, width=1.2)


def fish(c, x, y, s=0.4, color="#0F766E"):
    """A fish that swims to the left, about 2.6 s long."""
    t = np.linspace(0, 1, 24)
    back = [(x - s + 2 * s * v, y + 0.48 * s * math.sin(math.pi * v) ** 0.8) for v in t]
    c.polygon([(x + 0.85 * s, y), (x + 1.5 * s, y + 0.5 * s), (x + 1.3 * s, y), (x + 1.5 * s, y - 0.5 * s)], fill=tint(color, 0.4), color=color, width=0.8)
    c.polygon(back + [(a, 2 * y - b) for a, b in reversed(back)], fill=tint(color, 0.55), color=color, width=0.9)
    c.point((x - 0.62 * s, y + 0.1 * s), color=INK, r=0.9)


def table(c, xs, top, step, lines_, head=None, right=(), size=None, stripes=True, x1=None):
    """Rows of words. xs are the places of the columns: the left edge of the words, or their right edge for the columns in `right`.
    x1 is the pair of the outer edges. Gives the heights of the rows."""
    kw = {"size": size} if size else {}
    out = []
    for k, line in enumerate(([head] if head else []) + list(lines_)):
        y = top - step * k
        if stripes and k % 2 == 1:
            c.polygon([(x1[0], y - step / 2), (x1[1], y - step / 2), (x1[1], y + step / 2), (x1[0], y + step / 2)], fill=tint(GREY, 0.9), color=None, layer=BACK)
        for q, cell in enumerate(line):
            cell, color = cell if isinstance(cell, tuple) else (cell, INK)
            if cell:
                words(c, xs[q], y, rf"\textbf{{{cell}}}" if head and k == 0 else cell, color, pos="left" if q in right else "right", **kw)
        if not (head and k == 0):
            out.append(y)
    if head:
        c.segment((x1[0], top - step / 2), (x1[1], top - step / 2), color=INK, width=0.8)
    return out


def acid(c, name, x, y, bond=0.78):
    """The Lewis structure of structures/<name>.yaml with its middle at (x, y)."""
    mol = molecules.structure(f"structures/{name}.yaml")
    b = molecules.lewis(Canvas(), mol, bond=bond).box
    return molecules.lewis(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), bond=bond)


def mosaic(c, places, side, color):
    """Many small squares of one colour with their middles at the places. Squares that touch in a row are drawn as one strip."""
    strips = []
    for x, y in sorted(places, key=lambda p: (round(p[1], 4), p[0])):
        if strips and abs(strips[-1][2] - y) < 1e-4 and abs(x - strips[-1][1] - side) < side / 4:
            strips[-1][1] = x
        else:
            strips.append([x, x, y])
    r = side / 2 + 0.002
    for x0, x1, y in strips:
        c.polygon([(x0 - r, y - r), (x1 + r, y - r), (x1 + r, y + r), (x0 - r, y + r)], fill=color, color=None, layer=FILL)


def squares(c, p, xs, ys):
    """Squared paper behind a plot: lines at the values xs and ys of the plot p."""
    for x in xs:
        c.segment(p.at(x, p.ys[0]), p.at(x, p.ys[1]), color="light", width=0.6, layer=BACK)
    for y in ys:
        c.segment(p.at(p.xs[0], y), p.at(p.xs[1], y), color="light", width=0.6, layer=BACK)


__all__ = ["AIR", "AIR_2025", "AMAZON", "BACK", "BLUE", "CLAY", "COMPUTED", "FILL", "FINE", "FULL", "GREY", "INK", "IONS", "LIFE", "MINUS", "MISSISSIPPI",
           "PLUS", "SEA", "SOIL", "SPELL", "STONE", "STUFF", "TEX", "WATER", "Ladder", "Plot", "acid", "bead", "bubble", "card", "ch", "charge", "cloud", "column", "drop",
           "figure", "fish", "flow", "gas", "ground", "heap", "house", "lake_ph", "leaf", "lines", "math", "meadow", "missing", "mix", "mosaic", "np", "page", "pair", "person",
           "plant", "rain", "rain_ph", "rows", "sides", "sign", "spread", "squares", "sun", "table", "ten", "tint", "tumbler", "way", "words"]
