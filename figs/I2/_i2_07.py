"""Shared by the figures of I2, Chapter 7: the heat that a 2+ ion gives out in water, the pencil line, the humps above it, and what the
colours foretell.

    given("Ni")                # 2984.1 kJ/mol, on the scale where the ion of hydrogen has zero
    line(8)                    # what the two lines through d0, d5 and d10 give for eight d electrons
    hump("Ni")                 # 126: given() minus line()
    foretold("Ni")             # 122: the filling in gaps times the first band

The heats are those of the Technical Notes 270-3 to 270-6 of the National Bureau of Standards (1968 to 1971), in kcal/mol as printed; they are
the rows of data/I2/hydration-heats/extract/heats.csv. The gaps come from _i2_numbers.py. Run the file to check it.
"""

import math

import numpy as np
from _i2 import (
    AIMS,
    BETWEEN,
    INSIDE,
    METAL,
    RIGHT,
    WRONG,
    cross,
    fill,
    hook,
    page,
    shelves,
    tint,
)
from _i2_04 import seen
from _i2_complex import HUE as LIGAND
from _i2_numbers import FLUORIDES, GAP, KJ
from chb.figlib import boxes
from chb.figlib import physics as ph

GREY = "#64748B"
HUE = {"Ca": GREY, "Ti": "#7C3AED", "V": "#9333EA", "Cr": "#0F6868", "Mn": "#BE185D", "Fe": "#B45309", "Co": "#1D4ED8", "Ni": "#15803D", "Cu": "#0E7490", "Zn": GREY, "Mg": GREY}
SHAPE = {"Mn": 5, "Fe": 4, "Co": 3, "Ni": 0, "Cr": 6, "Cu": 0, "Ca": 0, "Zn": 0, "Mg": 4, "Ti": 4, "V": 3}      # corners of the mark, 0 for a circle
ROW = ("Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn")                                       # by the number of d electrons
EIGHT = ("Ca", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn")
FIVE = ("Cr", "Fe", "Co", "Ni", "Cu")
KCAL = 4.184
GAS = {"Mg": 561.299, "Ca": 460.29, "Ti": 585.7, "V": 619.13, "Cr": 634.2, "Mn": 602.1, "Fe": 657.8, "Co": 679.17, "Ni": 700.32, "Cu": 729.93, "Zn": 665.09}
WATER = {"Mg": -111.58, "Ca": -129.74, "Cr": -34.3, "Mn": -52.76, "Fe": -21.3, "Co": -13.9, "Ni": -12.9, "Cu": 15.48, "Zn": -36.78}
CHLORIDE = {"Ca": -190.2, "Ti": -122.8, "V": -108.0, "Cr": -94.5, "Mn": -115.03, "Fe": -81.69, "Co": -74.7, "Ni": -72.976, "Cu": -52.6, "Zn": -99.20}
CL_GAS = -58.8
RADIUS = {"Ca": 100, "Ti": 86, "V": 79, "Cr": 80, "Mn": 83, "Fe": 78, "Co": 74.5, "Ni": 69, "Cu": 73, "Zn": 74, "Mg": 72}      # pm, 2+ ions, six neighbours, high spin
SALT = {"Mn": (215.0, 219.3, 220.0), "Fe": (208.7, 213.5, 215.5), "Co": (206.4, 210.0, 210.4), "Ni": (204.0, 206.6, 206.7), "Cu": (196.6, 208.6, 220.0)}


def d(metal):
    """The number of d electrons of the 2+ ion, which is also the place in the row from calcium to zinc."""
    return ROW.index(metal)


def given(metal):
    """The heat in kJ/mol that one mole of M2+ gives out on the way from the gas into water, with zero for the ion of hydrogen."""
    return KCAL * (GAS[metal] - WATER[metal])


def lattice(metal):
    """The heat in kJ/mol that the gaseous ions give out when they make one mole of solid MCl2."""
    return KCAL * (GAS[metal] + 2 * CL_GAS - CHLORIDE[metal])


def line(n, of=given, one=False):
    """The value of the pencil line at n d electrons: two lines through Ca, Mn and Zn, or one from Ca to Zn."""
    (a, x), (b, y) = ((0, "Ca"), (10, "Zn")) if one else ((0, "Ca"), (5, "Mn")) if n <= 5 else ((5, "Mn"), (10, "Zn"))
    return of(x) + (of(y) - of(x)) * (n - a) / (b - a)


def hump(metal, of=given, one=False):
    return of(metal) - line(d(metal), of, one)


def gains(n, spin="high", shape="octahedron"):
    """How far the filling of d^n lies below five even seats, in gaps of the same shape."""
    low, high = (sum(map(len, shelf)) for shelf in fill(n, spin, shape))
    down, up = (0.4, 0.6) if shape == "octahedron" else (0.6, 0.4)
    return round(down * low - up * high, 10) + 0.0


def prefers(n):
    """What six neighbours give more than four, in gaps of the octahedron, with 4/9 for the tetrahedron."""
    return gains(n) - 4 / 9 * gains(n, "high", "tetrahedron")


def gap(metal):
    """The gap of M2+ with six water in cm^-1."""
    return GAP[f"[{metal}(H2O)6]2+"][0]


def foretold(metal):
    return gains(d(metal)) * gap(metal) * KJ if gains(d(metal)) else 0.0


# --- drawing

def say(c, x, y, words, pos="center", hue="ink", bold=False, small=False):
    """Words on the page, with a strut so that a row stays on its line."""
    c.text((x, y), r"\strut " + (rf"\textbf{{{words}}}" if bold else words), pos=pos, gap=0, color=hue, **({"size": "footnotesize"} if small else {}))


def panel(c, x0, y0, x1, y1, fill=None, hue="light", width=1.0):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=hue, width=width, fill=fill)


def frame(c, xr, yr, box):
    return ph.Frame(c, xr, yr, box=box)


def mark(c, p, metal, r=0.11, hollow=False, hue=None):
    """The mark of a metal: its colour, and its shape too, so that a figure reads in grey."""
    hue, n = hue or HUE[metal], SHAPE[metal]
    body = "white" if hollow else hue
    if n == 0:
        c.circle(p, r, fill=body, color=hue, width=1.2)
        return
    turn = math.pi / 4 if n == 4 else math.pi / 2
    r *= {3: 1.35, 4: 1.25, 5: 1.2, 6: 1.15}[n]
    c.polygon([(p[0] + r * math.cos(turn + 2 * math.pi * k / n), p[1] + r * math.sin(turn + 2 * math.pi * k / n)) for k in range(n)], fill=body, color=hue, width=1.2)


def row_axis(c, g, y, low, electrons=True, small=False):
    """The eleven metals under a graph whose lower edge stands at y, and the number of d electrons under them."""
    for n, metal in enumerate(ROW):
        x = g(n, low)[0]
        c.segment((x, y), (x, y - 0.1), width=0.9)
        say(c, x, y - 0.38, metal, small=small, hue="ink" if metal != "Sc" else "muted")
        if electrons:
            say(c, x, y - 0.8, str(n), small=True, hue="muted")


def points(c, g, of=given, metals=EIGHT, r=0.12):
    for metal in metals:
        mark(c, g(d(metal), of(metal)), metal, r)


def pencil(c, tip, way, long=2.2, w=0.17):
    """A pencil with its tip at a point, lying in the direction of the angle way in degrees."""
    a = math.radians(way)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(s, t):
        return tip[0] + s * u[0] + t * v[0], tip[1] + s * u[1] + t * v[1]
    c.polygon([at(0.42, -w), at(long, -w), at(long, w), at(0.42, w)], fill="#FCD34D", color="#92400E", width=0.9)
    c.segment(at(0.42, 0), at(long, 0), color="#92400E", width=0.6)
    c.polygon([at(0, 0), at(0.42, -w), at(0.42, w)], fill="#FDE9C8", color="#92400E", width=0.9)
    c.polygon([at(0, 0), at(0.16, -0.38 * w), at(0.16, 0.38 * w)], fill="#334155", color="#334155", width=0.6)
    c.polygon([at(long, -w), at(long + 0.28, -w), at(long + 0.28, w), at(long, w)], fill="#FDA4AF", color="#92400E", width=0.9)


def seats(c, x, y, held, w=0.62, gap=1.2):
    """Three low and two high places as open boxes with the electrons in them: held is what fill() gives."""
    for shelf, level, hue in ((held[0], y, BETWEEN), (held[1], y + gap, AIMS)):
        left = x - len(shelf) * w / 2
        for k, arrows in enumerate(shelf):
            c.rounded_rect(left + k * w, level, left + (k + 1) * w, level + w, 0.02, color=hue, width=1.2, fill="white")
            if arrows:
                boxes.spin(c, left + (k + 0.5) * w, level + w / 2, arrows, height=0.72 * w)


def bar(c, x0, x1, y0, y1, hue, light=0.0):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(hue, light) if light else hue, color=hue, width=1.0)


def table(c, xs, top, heads, rows, step=0.62, left=(0,), size=False, x1=13.35, bold=()):
    """A table with its head at the height top. A cell is a word or (word, colour). Gives the height of the last line."""
    for k, (x, words) in enumerate(zip(xs, heads, strict=True)):
        say(c, x, top, words, pos="right" if k in left else "center", hue="muted", small=size)
    y = top - 0.6 * step
    c.segment((0.1, y), (x1, y), width=1.1)
    for row in rows:
        for k, (x, cell) in enumerate(zip(xs, row, strict=True)):
            words, hue = cell if isinstance(cell, tuple) else (cell, "ink")
            if words:
                say(c, x, y - step / 2, words, pos="right" if k in left else "center", hue=hue, bold=k in bold, small=size)
        y -= step
        c.segment((0.1, y), (x1, y), color="light", width=0.7)
    return y


# --- crystals: places in pm, x to the right, y up and z to the reader before the turn

SPINEL = {"edge": 832.88, "u": 0.238715}                                       # MgCr2O4, COD 1543900, origin at the chromium


def _faces(p):
    return [tuple((a + b) % 1 for a, b in zip(p, s, strict=True)) for s in ((0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0))]


def spinel():
    """The places of one cell in parts of the edge: magnesium 8, chromium 16, oxygen 32, moved so that magnesium sits on a corner."""
    u = SPINEL["u"]
    mg = [p for q in ((0.375, 0.375, 0.375), (0.125, 0.625, 0.125)) for p in _faces(q)]
    cr = [p for q in ((0, 0, 0), (0.75, 0.25, 0.5), (0.25, 0.5, 0.75), (0.5, 0.75, 0.25)) for p in _faces(q)]
    ox = []
    for q in ((u, u, u), (0.75 - u, 0.25 - u, u + 0.5), (0.25 - u, u + 0.5, 0.75 - u), (u + 0.5, 0.75 - u, 0.25 - u)):
        ox += _faces(q) + _faces(tuple(-a for a in q))

    def move(p):
        return tuple(round((a - 0.375) % 1, 9) % 1 for a in p)
    return {"Mg": [move(p) for p in mg], "Cr": [move(p) for p in cr], "O": [move(p) for p in ox]}


def near(centre, kind, reach):
    """The neighbours of a place of the cell within reach pm, as places in parts of the edge."""
    out = []
    for p in spinel()[kind]:
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for k in (-1, 0, 1):
                    q = (p[0] + i, p[1] + j, p[2] + k)
                    if 0.1 < SPINEL["edge"] * math.dist(q, centre) < reach:
                        out.append(q)
    return out


def rutile(metal):
    return sorted(FLUORIDES[metal][0])


def check():
    near_ = lambda a, b, e: abs(a - b) <= e
    for metal, value in {"Mg": 2815.3, "Ca": 2468.7, "Cr": 2797.0, "Mn": 2739.9, "Fe": 2841.4, "Co": 2899.8, "Ni": 2984.1, "Cu": 2989.3, "Zn": 2936.6}.items():
        assert near_(given(metal), value, 0.06), (metal, given(metal))
    assert {m: round(hump(m)) for m in FIVE} == {"Cr": 111, "Fe": 62, "Co": 81, "Ni": 126, "Cu": 92}
    assert {m: round(hump(m, one=True)) for m in ("Cr", "Mn", "Fe", "Co", "Ni", "Cu")} == {"Cr": 141, "Mn": 37, "Fe": 92, "Co": 104, "Ni": 141, "Cu": 99}
    assert {m: round(foretold(m)) for m in FIVE} == {"Cr": 100, "Fe": 50, "Co": 89, "Ni": 122, "Cu": 89}
    assert {m: round(hump(m, lattice)) for m in ("Ti", "V", *FIVE)} == {"Ti": 131, "V": 153, "Cr": 104, "Fe": 54, "Co": 75, "Ni": 117, "Cu": 116}
    assert round(foretold("V")) == 181 and round(line(3) + foretold("V")) == 2812
    assert [gains(n) for n in range(11)] == [0, 0.4, 0.8, 1.2, 0.6, 0, 0.4, 0.8, 1.2, 0.6, 0]
    assert [gains(n, "low") for n in range(11)] == [0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 1.8, 1.2, 0.6, 0]
    assert [round(prefers(n), 3) for n in range(11)] == [0, 0.133, 0.267, 0.844, 0.422, 0, 0.133, 0.267, 0.844, 0.422, 0]
    cell = spinel()
    assert {k: (len(v), len(set(v))) for k, v in cell.items()} == {"Mg": (8, 8), "Cr": (16, 16), "O": (32, 32)}
    a = SPINEL["edge"]
    for kind, reach, count, far in (("Mg", 230, 4, 196.6), ("Cr", 230, 6, 199.3)):
        for p in cell[kind]:
            held = [a * math.dist(p, q) for q in near(p, "O", reach)]
            assert len(held) == count and all(near_(x, far, 0.06) for x in held), (kind, held)
    assert (0, 0, 0) in cell["Mg"]
    print("Chapter 7 of I2: checked")


__all__ = ["AIMS", "BETWEEN", "CHLORIDE", "EIGHT", "FIVE", "FLUORIDES", "GAP", "GAS", "GREY", "HUE", "INSIDE", "KCAL", "KJ", "LIGAND", "METAL", "RADIUS", "RIGHT", "ROW", "SALT", "SPINEL",
           "WATER", "WRONG", "bar", "boxes", "check", "cross", "d", "fill", "foretold", "frame", "gains", "gap", "given", "hook", "hump", "lattice", "line", "mark", "near", "np", "page", "panel",
           "pencil", "points", "prefers", "row_axis", "rutile", "say", "seats", "seen", "shelves", "spinel", "table", "tint"]

if __name__ == "__main__":
    check()
