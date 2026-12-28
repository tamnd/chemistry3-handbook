"""Shared by the figures of E4 Chapter 9: the page in centimetres, words, axes and marks, the colours of the minerals, grains and water, and the numbers of the chapter.

    page(c, FULL, 3.0)
    at = plot(c, (1.4, 1.2, 9.0, 6.4), (0, 12), (0, 20), (0, 4, 8, 12), (0, 10, 20), "hours", "thickness")
    rate("albite", pH=5.6, T=298.15)   mol/(m2 s), from data/E4/rates-of-dissolving
    life("albite", 1e-3)               years that a round grain of this diameter (in m) lasts at that rate
    WATER["short"]["Na"]               micromoles in a litre, from data/E4/granite-springs

A measured point is a filled dot, an invented one an open ring, a computed one a small square. A mineral has its letters beside its colour. The words
of a figure go through TeX, so a percent sign has a backslash before it, in a raw string.
"""

import csv
import math
import os

from chb.figlib import BACK, FILL, FULL, LABEL, MAIN, MARK, figure, tint  # noqa: F401

# the minerals: colour of the volume, always with a name or letters
PLAG, KFS, QUARTZ, BIO, MUSC = "#5B8DB8", "#C97B84", "#9CA3AF", "#6B4423", "#A3A380"
CALC, CLAY, RUST, OLIV = "#0F766E", "#B08968", "#B45309", "#5F8A2E"
BLUE, AIR, METAL = "#2563EB", "#7C8DA6", "#4B5563"
PULL = "#1D4ED8"
GREY, LINE = "#6B7280", "#374151"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "                                       # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "model", "drawn", "our", "simulated", "not")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",;:") not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    """A pale card with round corners, and its title at the top."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def soft(pts, closed=False, times=3):
    """The same line with its corners cut off, for shores and streams."""
    for _ in range(times):
        out = [] if closed else [pts[0]]
        for i in range(len(pts) if closed else len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out if closed else [*out, pts[-1]]
    return pts


def cross(c, x, y, r=0.16, colour=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)



# ------------------------------------------------------------------------------------------ axes, curves, areas
def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.8):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        if grid:
            c.segment(p, (p[0], y1), color="light", width=0.6, layer=BACK)
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


def curve(c, at, f, u0, u1, colour=METAL, width=1.8, dash="solid", n=120, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def under(c, at, f, u0, u1, colour, share=0.72, n=80):
    """The area between the curve of f and the axis at zero."""
    pts = [at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)]
    c.path([at(u0, 0), *pts, at(u1, 0)], closed=True, color=None, width=0, fill=tint(colour, share), layer=FILL)


def block(c, at, u0, u1, v, colour, share=0.72, width=1.2):
    """A rectangle from the axis up to v."""
    (x0, y0), (x1, y1) = at(u0, 0), at(u1, v)
    rect(c, x0, y0, x1, y1, colour=colour, width=width, fill=tint(colour, share), layer=FILL)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point: a small full square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


def ring(c, x, y, colour="ink", r=0.09):
    """An invented point: an open ring."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.2, layer=MARK)


def dot(c, x, y, colour="ink", r=0.09):
    """A measured point: a filled dot."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.6, layer=MARK)


def powers(c, box, xs, ys, xpowers, ypowers, xlabel="", ylabel="", minor=True, drop=0.8):
    """Axes with powers of ten on both sides. xs and ys are ranges as numbers, xpowers and ypowers the whole powers that get a word."""
    x0, y0, x1, y1 = box
    lx, ly = [math.log10(v) for v in xs], [math.log10(v) for v in ys]

    def at(u, v):
        return x0 + (x1 - x0) * (math.log10(u) - lx[0]) / (lx[1] - lx[0]), y0 + (y1 - y0) * (math.log10(v) - ly[0]) / (ly[1] - ly[0])

    for p, word in xpowers:
        x = at(10**p, ys[0])[0]
        c.segment((x, y0), (x, y1), color="light", width=0.7, layer=BACK)
        words(c, x, y0 - 0.32, word)
    for p, word in ypowers:
        y = at(xs[0], 10**p)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, y, word, pos="left", gap=1.5)
    if minor:
        for p in range(math.floor(lx[0]), math.ceil(lx[1])):
            for k in range(1, 10):
                if xs[0] <= k * 10**p <= xs[1]:
                    x = at(k * 10**p, ys[0])[0]
                    c.segment((x, y0 - (0.1 if k == 1 else 0.05)), (x, y0), width=0.6)
        for p in range(math.floor(ly[0]), math.ceil(ly[1])):
            for k in range(1, 10):
                if ys[0] <= k * 10**p <= ys[1]:
                    y = at(xs[0], k * 10**p)[1]
                    c.segment((x0 - (0.1 if k == 1 else 0.05), y), (x0, y), width=0.6)
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


def line(c, at, pts, colour=METAL, width=1.8, dash="solid", layer=MAIN):
    """A line through given pairs of numbers, as the readings of a test."""
    c.path([at(u, v) for u, v in pts], color=colour, width=width, dash=dash, layer=layer)


def arrow(c, x0, y0, x1, y1, colour=PULL, width=2.2, layer=MARK):
    c.path([(x0, y0), (x1, y1)], arrow="->", color=colour, width=width, layer=layer)


# ------------------------------------------------------------------------------------------ the numbers of the chapter
W = 2.54 * FULL                                        # the width of the page in cm
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "E4")
R, YEAR, ROOM = 8.314462618e-3, 3.15576e7, 298.15      # kJ/(mol K), seconds in a year, 25 degrees Celsius
RAIN = 5.6                                             # the pH of clean rain in this chapter


def table(name, folder):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def _number(t):
    return None if t == "-" else float(t)


ROCK = {r["mineral"]: {k: _number(v) for k, v in r.items() if k != "mineral"} for r in table("minerals.csv", "rates-of-dissolving")}


def rate(m, pH=RAIN, T=ROOM):
    """The rate of dissolving in mol/(m2 s): the acid part and the neutral part."""
    r = ROCK[m]
    warm = lambda e: math.exp(-e / R * (1 / T - 1 / ROOM))  # noqa: E731
    k = 10 ** r["log_neutral"] * warm(r["E_neutral"])
    if r["log_acid"] is not None:
        k += 10 ** r["log_acid"] * warm(r["E_acid"]) * 10 ** (-pH * r["n"])
    return k


def life(m, d=1e-3, **kw):
    """The years that a round grain of the diameter d (in m) lasts."""
    return d / (2 * rate(m, **kw) * ROCK[m]["volume_cm3_mol"] * 1e-6) / YEAR


def left(m, t, d=1e-3):
    """The share of the volume of a round grain that is left after t years."""
    return max(0.0, 1 - t / life(m, d)) ** 3


def faster(energy, warm, cold):
    """How many times as fast at the temperature warm as at cold (degrees Celsius), for an activation energy in kJ/mol."""
    return math.exp(energy / R * (1 / (cold + 273.15) - 1 / (warm + 273.15)))


MASS = {"SiO2": 60.084, "Ca": 40.078, "Mg": 24.305, "Na": 22.990, "K": 39.098, "HCO3": 61.017, "SO4": 96.06, "Cl": 35.45}
CHARGE = {"Ca": 2, "Mg": 2, "Na": 1, "K": 1, "HCO3": -1, "SO4": -2, "Cl": -1}
_NAMES = {"snow": "snow", "short": "short_lived", "long": "long_lived"}
WATER = {k: {r["substance"]: 1000 * float(r[v]) / MASS[r["substance"]] for r in table("waters.csv", "granite-springs") if r["substance"] in MASS}
         for k, v in _NAMES.items()}
GAIN = {k: {s: WATER[k][s] - WATER["snow"][s] for s in MASS} for k in ("short", "long")}


def minerals_of(g):
    """Micromoles of plagioclase, its share of anorthite, biotite and potassium feldspar behind a gain, with all of the calcium from plagioclase."""
    bio = g["Mg"] / 3
    plag = g["Na"] + g["Ca"]
    return plag, g["Ca"] / plag, bio, g["K"] - bio


assert [round(life(m), 3) for m in ("calcite",)] == [0.153] and round(life("anorthite")) == 206
assert round(life("albite"), -4) == 340000 and round(life("K-feldspar"), -3) == 276000 and round(life("biotite"), -4) == 230000
assert round(life("quartz-fast") / 1e6, 1) == 15.3 and round(life("quartz-slow") / 1e6, 1) == 68.2
assert [round(v, 1) for v in minerals_of(GAIN["short"])] == [179.4, 0.4, 7.3, 12.4]
assert round(faster(57.4, 25, 15), 2) == 2.23


# ------------------------------------------------------------------------------------------ things that several figures draw
def grain(c, x, y, r, colour, turn=0.0, share=0.45, layer=FILL, width=1.0, name=None):
    """A grain with rounded corners around (x, y)."""
    pts = [(1.0, 0.1), (0.62, 0.82), (-0.2, 0.98), (-0.92, 0.5), (-0.95, -0.35), (-0.3, -0.95), (0.6, -0.8)]
    cs, sn = math.cos(turn), math.sin(turn)
    c.path(soft([(x + r * (u * cs - v * sn), y + r * (u * sn + v * cs)) for u, v in pts], closed=True), closed=True, color=colour, width=width,
           fill=tint(colour, share), layer=layer)
    if name:
        words(c, x, y, name, gap=0)


def drop(c, x, y, s=0.22, colour=BLUE, layer=MAIN):
    """A drop of water with its middle at (x, y)."""
    pts = [(x, y + 1.6 * s)]
    for k in range(37):
        a = math.radians(40 - 260 * k / 36)
        pts.append((x + s * math.cos(a), y + s * math.sin(a)))
    c.path(pts, closed=True, color=colour, width=1.0, fill=tint(colour, 0.7), layer=layer)


def cloud(c, x, y, s=1.0, colour=AIR, layer=FILL):
    for u, v, r in ((-0.75, 0, 0.42), (-0.2, 0.22, 0.55), (0.45, 0.12, 0.48), (0.9, -0.05, 0.33)):
        c.circle((x + s * u, y + s * v), s * r, fill=tint(colour, 0.7), color=None, width=0, layer=layer)
    rect(c, x - 0.8 * s, y - 0.4 * s, x + 0.95 * s, y + 0.05 * s, colour=None, width=0, fill=tint(colour, 0.7), layer=layer)


def card(c, x0, y0, x1, y1, lines, colour=GREY, share=0.85, line=0.4):
    """A round card with words in its middle."""
    c.rounded_rect(x0, y0, x1, y1, 0.14, color=colour, width=1.1, fill=tint(colour, share), layer=FILL)
    words(c, (x0 + x1) / 2, (y0 + y1) / 2, lines, line=line)


def grid(c, x0, y1, widths, rows, height=0.62, head=GREY, left=(0,), bold=True, fills=None):
    """A table with ruled lines from the upper left corner (x0, y1). The first row is the head. left: the columns that begin at the left."""
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    hs = height if isinstance(height, (list, tuple)) else [height] * len(rows)
    y = y1
    for i, (row, h) in enumerate(zip(rows, hs)):
        for j, t in enumerate(row):
            fill = tint(head, 0.82) if i == 0 else (fills or {}).get((i, j))
            if fill:
                rect(c, xs[j], y - h, xs[j + 1], y, colour=None, width=0, fill=fill, layer=BACK)
            if t is None:
                continue
            many = [t] if isinstance(t, str) else list(t)
            if i == 0 and bold:
                many = [r"\textbf{" + v + "}" for v in many]
            if j in left:
                words(c, xs[j] + 0.12, y - h / 2, many, pos="right", gap=0)
            else:
                words(c, (xs[j] + xs[j + 1]) / 2, y - h / 2, many)
        y -= h
    b = y1
    for h in [0, *hs]:
        b -= h
        c.segment((xs[0], b), (xs[-1], b), color=LINE, width=0.8)
    for x in xs:
        c.segment((x, y), (x, y1), color=LINE, width=0.8)
    return y
