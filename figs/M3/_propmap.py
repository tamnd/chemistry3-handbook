"""Property maps, poles and small tables for the figures of M3, in centimetres. The solids come from data/M3/map-of-solids.

    page(c, FULL, 3.2)
    at = paper(c, (1.6, 1.3, 12.6, 7.4), (0.1, 20), (0.5, 2000), "density in g/cm³", "modulus in GPa")
    field(c, at, ("St", "Al", "Ti"), METAL)            the pale area of a family round its solids
    solids(c, at, ("St", "Al"), {"Al": "left"})        a dot for each solid with its letters; the second one stands at the left
    guide(c, at, 2, through=(7.86, 200))               a line with the slope 2 on paper with powers of ten
    pole(c, 1.0, 9.0, 3.0, sag=0.5, thick=0.2)         a pole on two supports with a load in the middle

Metals are grey, ceramics and glasses warm, polymers green, composites striped, woods blue, foams light green, and the letters of the solid
stand beside its dot. A dot is a measured solid, an open ring is an invented one, a line is a model.
"""

import csv
import math
import pathlib

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint

METAL, CERAMIC, POLYMER, COMPOSITE, WOOD, FOAM = "#4B5563", "#B45309", "#15803D", "#7C3AED", "#0369A1", "#4D7C0F"
INKS = {"metal": METAL, "ceramic": CERAMIC, "polymer": POLYMER, "composite": COMPOSITE, "wood": WOOD, "foam": FOAM}
RIGHT, WRONG, LOAD, LINE = "#0F6868", "#BE123C", "#1D4ED8", "#BE123C"
STRUT = r"\strut "
TABLE = pathlib.Path(__file__).resolve().parents[2] / "data" / "M3" / "map-of-solids" / "extract" / "solids.csv"


# ---------------------------------------------------------------------------------------------- the solids
def read():
    """Each solid by its letters: the middle of density in g/cm3, of modulus in GPa and of strength in MPa (None when it was not found)."""
    out = {}
    with open(TABLE, encoding="utf-8") as f:
        for r in csv.DictReader(x for x in f if x[0] != "#"):
            mid = {q: (float(r[q + "_low"]) * float(r[q + "_high"])) ** 0.5 if r[q + "_low"] else None for q in ("density", "modulus", "strength")}
            out[r["letters"]] = {"name": r["solid"], "family": r["family"], "ink": INKS[r["family"]], "rho": mid["density"], "E": mid["modulus"], "strength": mid["strength"]}
    return out


SOLID = read()


def index(k, root=1, what="E"):
    """Modulus (or strength) to the power 1/root over the density, in GPa (or MPa) and g/cm3. root = 1.5 gives the index of a strong pole."""
    return SOLID[k][what] ** (1 / root) / SOLID[k]["rho"]


def rod(k, load=100.0, sag=0.010, length=0.5, wall=1.0):
    """A pole of the solid k on two supports: diameter in mm, mass in g and stress in MPa, so that the load in N bends it by sag in m.
    wall is the thickness of the wall as a share of the radius, 1 for a full rod."""
    area = load * length**3 / (48 * sag * SOLID[k]["E"] * 1e9)
    full = 1 - (1 - wall) ** 4
    r = (4 * area / (math.pi * full)) ** 0.25
    mass = SOLID[k]["rho"] * 1e3 * math.pi * r * r * (1 - (1 - wall) ** 2) * length
    return 2e3 * r, 1e3 * mass, load * length * r / (4 * area) / 1e6


def strong_rod(k, load=100.0, length=0.5):
    """The full rod that just does not give way under the load: diameter in mm and mass in g."""
    r = (load * length / (math.pi * SOLID[k]["strength"] * 1e6)) ** (1 / 3)
    return 2e3 * r, 1e6 * SOLID[k]["rho"] * math.pi * r * r * length


assert [round(rod(k)[1]) for k in ("St", "Al", "Ti", "Mg", "Pi", "CF")] == [159, 94, 121, 76, 43, 34]
assert round(strong_rod("St")[1]) == 198 and round(rod("Al", wall=0.1)[1]) == 30


# ---------------------------------------------------------------------------------------------- words and marks
def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def say(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other, the first one with its middle at y."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), STRUT + w, pos=pos, gap=gap, **kw)


def note(c, x, y, words="model", pos="left"):
    """What the numbers of a figure are. Its right end is at (x, y)."""
    c.text((x, y), STRUT + words, pos=pos, color="mutedtext", gap=0)


def arrow(c, a, b, colour="ink", width=1.4, both=False):
    c.path([a, b], color=colour, width=width, arrow="<->" if both else "->", layer=MARK)


def cross(c, x, y, r=0.15):
    c.segment((x - r, y - r), (x + r, y + r), color=WRONG, width=1.8)
    c.segment((x - r, y + r), (x + r, y - r), color=WRONG, width=1.8)


def hook(c, x, y, r=0.18):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=RIGHT, width=1.9)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=BACK)


def table(c, x, y, widths, rows, line=0.6, inks=None, lefts=(0,)):
    """A table with its upper left corner at (x, y). "+" is the mark of a right thing and "-" that of a wrong one."""
    for j, row in enumerate(rows):
        v, a = y - (j + 0.5) * line, x
        for k, (w, wide) in enumerate(zip(row, widths, strict=True)):
            ink = "mutedtext" if j == 0 else (inks or {}).get((j, k), "ink")
            if w in ("+", "-"):
                (hook if w == "+" else cross)(c, a + wide / 2, v)
            elif w and k in lefts:
                say(c, a + 0.1, v, w, pos="right", color=ink)
            elif w:
                say(c, a + wide / 2, v, w, color=ink)
            a += wide
        c.segment((x, y - (j + 1) * line), (x + sum(widths), y - (j + 1) * line), color="ink" if j == 0 else "light", width=0.9 if j == 0 else 0.6)


# ---------------------------------------------------------------------------------------------- paper with powers of ten
def plain(v):
    return f"{v:g}" if v < 9999 else f"{v:,.0f}"


def paper(c, box, xs, ys, x="", y="", fine=True, words=True):
    """Axes with powers of ten on both sides. xs and ys are the ends of the ranges. Gives the function from two numbers to the page."""
    x0, y0, x1, y1 = box
    lx, ly = [math.log10(v) for v in xs], [math.log10(v) for v in ys]

    def at(u, v):
        return x0 + (x1 - x0) * (math.log10(u) - lx[0]) / (lx[1] - lx[0]), y0 + (y1 - y0) * (math.log10(v) - ly[0]) / (ly[1] - ly[0])

    for side, (a, b), ends in ((0, lx, xs), (1, ly, ys)):
        for p in range(math.floor(a), math.ceil(b) + 1):
            for k in range(1, 10):
                v = k * 10.0**p
                if not ends[0] * 0.9999 <= v <= ends[1] * 1.0001 or (k > 1 and not fine):
                    continue
                q = at(v, ys[0]) if side == 0 else at(xs[0], v)
                c.segment(q, (q[0], y1) if side == 0 else (x1, q[1]), color="light", width=0.8 if k == 1 else 0.25, layer=BACK)
                if k == 1 and words:
                    say(c, *((q[0], y0 - 0.3) if side == 0 else (x0 - 0.12, q[1])), plain(v), pos="center" if side == 0 else "left")
    c.path([(x0, y0), (x1 + 0.3, y0)], color="ink", width=0.9, arrow="->", layer=BACK)
    c.path([(x0, y0), (x0, y1 + 0.3)], color="ink", width=0.9, arrow="->", layer=BACK)
    if x:
        say(c, (x0 + x1) / 2, y0 - 0.78, x)
    if y:
        say(c, x0 - 0.3, y1 + 0.55, y, pos="right")
    at.box, at.xs, at.ys = box, xs, ys
    return at


def pl_axis(c, x0, x1, y, lo, hi, words, step=1):
    """One line of numbers from lo to hi at the height y. Gives the function from a number to its place."""

    def x(v):
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)

    c.path([(x0, y), (x1 + 0.3, y)], color="ink", width=0.9, arrow="->")
    for k in range(int((hi - lo) / step) + 1):
        v = lo + k * step
        c.segment((x(v), y), (x(v), y - 0.1), color="ink", width=0.8)
        say(c, x(v), y - 0.32, plain(v))
    say(c, (x0 + x1) / 2, y - 0.75, words)
    return x


def hull(pts):
    """The corners of the smallest hull without a dent round the points, against the clock."""
    pts = sorted(set(pts))

    def half(row):
        out = []
        for p in row:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]

    return half(pts) + half(pts[::-1])


def field(c, at, keys, ink, pad=0.38, name=None, where=(0, 0), striped=False):
    """The pale area of a family: everything nearer than pad to a line between two of its solids. where is the place of the name."""
    round_ = [(x + pad * math.cos(a), y + pad * math.sin(a)) for x, y in (at(SOLID[k]["rho"], SOLID[k]["E"]) for k in keys) for a in [k * math.pi / 18 for k in range(36)]]
    edge = hull([(round(x, 5), round(y, 5)) for x, y in round_])
    c.polygon(edge, color=tint(ink, 0.45), width=0.8, fill=tint(ink, 0.88), layer=BACK)
    if striped:
        stripes(c, edge, ink)
    if name:
        say(c, *where, name, color=ink)


def stripes(c, edge, ink, step=0.22):
    """Slanting lines inside a hull without a dent."""
    lo, hi = min(x + y for x, y in edge), max(x + y for x, y in edge)
    s = lo + step
    while s < hi:
        cut = []
        for (x0, y0), (x1, y1) in zip(edge, edge[1:] + edge[:1], strict=True):
            a, b = x0 + y0 - s, x1 + y1 - s
            if a * b < 0:
                t = a / (a - b)
                cut.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
        if len(cut) == 2:
            c.segment(*cut, color=tint(ink, 0.65), width=0.6, layer=BACK)
        s += step


def solids(c, at, keys, sides=None, r=0.09, what="E", names=True):
    """A dot for each solid with its letters. sides gives the side of the letters: above, below, left or right."""
    for k in keys:
        s = SOLID[k]
        p = at(s["rho"], s[what])
        c.circle(p, r, color="white", width=0.5, fill=s["ink"], layer=MARK)
        if names:
            c.text(p, STRUT + k, pos=(sides or {}).get(k, "right"), gap=4, color=s["ink"])


def guide(c, at, slope, through, colour=LINE, width=1.6, dash="solid", words="", end="upper"):
    """A line with a slope on paper with powers of ten, cut at the edges of the paper. words stand at its upper or lower end."""
    (x, y), (xa, xb), (ya, yb) = through, at.xs, at.ys
    y_at = lambda u: y * (u / x) ** slope
    x_at = lambda v: x * (v / y) ** (1 / slope)
    a, b = max(xa, x_at(ya)), min(xb, x_at(yb))
    if a >= b:
        return
    p, q = at(a, y_at(a)), at(b, y_at(b))
    c.path([p, q], color=colour, width=width, dash=dash)
    if words:
        e = q if end == "upper" else p
        say(c, e[0], e[1] + (0.25 if end == "upper" else -0.25), words, color=colour)


# ---------------------------------------------------------------------------------------------- parts
def pole(c, x0, x1, y, sag=0.0, thick=0.2, ink=METAL, load=True, supports=True, word="", push=0.9):
    """A pole on two supports, bent by sag in the middle, in the form that a load in the middle gives it."""
    n = 40

    def dip(t):
        t = min(t, 1 - t)
        return sag * (3 * t - 4 * t**3)

    top = [(x0 + (x1 - x0) * i / n, y - dip(i / n) + thick / 2) for i in range(n + 1)]
    low = [(x0 + (x1 - x0) * i / n, y - dip(i / n) - thick / 2) for i in range(n + 1)]
    c.polygon([*top, *low[::-1]], color=ink, width=0.9, fill=tint(ink, 0.55), layer=MAIN)
    if supports:
        for x in (x0 + 0.15, x1 - 0.15):
            t = y - dip(0.15 / (x1 - x0)) - thick / 2
            c.polygon([(x, t), (x - 0.25, t - 0.45), (x + 0.25, t - 0.45)], color="ink", width=0.8, fill="white", layer=MAIN)
    if load:
        m = ((x0 + x1) / 2, y - sag + thick / 2)
        c.path([(m[0], m[1] + push), m], color=LOAD, width=2.0, arrow="->", layer=MARK)
        if word:
            say(c, m[0] + 0.15, m[1] + 0.8 * push, word, pos="right", color=LOAD)


__all__ = [
    "BACK", "CERAMIC", "COMPOSITE", "FILL", "FOAM", "FULL", "LINE", "LOAD", "MAIN", "MARK", "METAL", "POLYMER", "RIGHT", "SOLID", "STRUT", "WOOD",
    "WRONG", "arrow", "card", "cross", "field", "figure", "guide", "hook", "index", "math", "note", "page", "paper", "pl_axis", "plain", "pole", "rod", "say",
    "solids", "stripes", "strong_rod", "table", "tint",
]  # fmt: skip
