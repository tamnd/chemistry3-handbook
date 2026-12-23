"""Shared by the figures of A1, Chapter 8: the potential in the flask, a graph with its two names, an electron and an empty place
for one, the bottle with a stopper, the flask, and the colours that one sees.

A full dot is an electron and a dashed ring is a place for one, so the figures read in grey too.
"""

import math
import os

import numpy as np
from _a1 import ANALYTE, INDICATOR, MATRIX, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, cross, hook, page, tint
from _a1_numbers import FORMAL, POTENTIAL

from chb.figlib import particles, style
from chb.figlib import physics as ph

W = 13.46                                 # the width of a page across the text, in centimetres
STEP = 0.05916                            # V for a factor of ten, one electron, 25 °C
FE, CE = FORMAL["iron"], FORMAL["cerium"]
GOLD, GOLD_EDGE = "#F2A33A", "#7C3E05"    # an electron
# what one sees: the brown of iodine, straw, starch with iodine, water, the white and the brown solid
IODINE, STRAW, BLUE, WATER, CREAM, RUST = "#A65A1E", "#F0DE8A", "#1F2A5C", "#E4F0F5", "#F1E9D3", "#6E4322"
GLASS = "#374151"


def volts(v, end, low, high):
    """The potential in V when v mL of a titrant with the pair `high` have gone onto a substance with the pair `low`. The end is at
    `end` mL, and each side moves one electron. Found by halving, from: electrons given are electrons taken."""
    a, b, x = low - 1.5, high + 1.5, v / end
    for _ in range(70):
        m = (a + b) / 2
        gave = 1 / (1 + 10 ** ((low - m) / STEP))
        took = x / (1 + 10 ** ((m - high) / STEP))
        a, b = (m, b) if gave < took else (a, m)
    return (a + b) / 2


assert [round(volts(v, 50, FE, CE), 3) for v in (10, 25, 49.9, 50.1, 100)] == [0.731, 0.767, 0.927, 1.540, 1.700]
assert abs(volts(50, 50, FE, CE) - (FE + CE) / 2) < 1e-6


def curve(end, low, high, last, first=0.05):
    """The points of the curve from `first` to `last` mL, dense at the cliff."""
    near = [end + s * end * 10 ** p for p in np.linspace(-5.5, -1, 40) for s in (-1, 1)]
    xs = sorted({*np.linspace(first, last, 160).tolist(), end, *near})
    xs = [x for x in xs if first <= x <= last]
    return xs, [volts(x, end, low, high) for x in xs]


def graph(c, xr, yr, box, xname, yname, xticks, yticks, ylabels=None, xlabels=None, grid=True):
    """A graph in the box (left, bottom, right, top), with the name of x below its axis and the name of y above the other one."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, xticklabels=xlabels, yticklabels=ylabels, grid=grid)
    c.text(((box[0] + box[2]) / 2, box[1] - 0.82), STRUT + xname)
    c.text((box[0] - 0.75, box[3] + 0.5), STRUT + yname, pos="right")
    return f


def oxygen():
    """The table of data/A1/oxygen-in-water: temperature in °C, and the oxygen in mg/L at 700 and at 760 mmHg."""
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    with open(os.path.join(root, "data/A1/oxygen-in-water/extract/oxygen.csv"), encoding="utf-8") as h:
        return [tuple(float(x) for x in line.split(",")) for line in list(h)[1:]]


def smooth(points, at):
    """A smooth line through the points of the table: the logarithm as a polynomial of the fourth degree in the temperature."""
    t, y = np.array(points).T
    p = np.polyfit(t, np.log(y), 4)
    assert np.max(np.abs(np.exp(np.polyval(p, t)) - y)) < 0.02
    return np.exp(np.polyval(p, at))


PAIRS = {"P": 0.36, "Q": 0.77, "R": 1.15, "S": 1.70}      # V, partly invented, for the two curves of a problem


def two_curves(c, marks=False):
    """The two curves of the problem, with the marks of the answer if wanted."""
    f = graph(c, (0, 82), (0.2, 1.8), (1.2, 1.15, 12.9, 5.7), "volume from the burette, mL", "potential, V", range(0, 81, 10), [0.2 * k for k in range(1, 10)],
              ylabels=[f"{0.2 * k:.1f}" for k in range(1, 10)])
    for name, end, low, high, colour, at in (("1", 20, "Q", "S", ANALYTE, (56, 1.70)), ("2", 35, "P", "Q", TITRANT, (56, 0.755))):
        f.curve(curve(end, PAIRS[low], PAIRS[high], 81, 0.15), color=colour, width=2.2, dash="solid" if name == "1" else "dashdotted")
        if not marks:
            c.text(f(*at), STRUT + "curve " + name, pos="below", color=colour, gap=4)
            continue
        for v, pair in ((end / 2, low), (2 * end, high)):
            e = volts(v, end, PAIRS[low], PAIRS[high])
            assert abs(e - PAIRS[pair]) < 2e-3
            c.path([f(v, e), f(v, 0.2)], color=colour, width=0.8, dash="dashed")
            c.circle(f(v, e), 0.1, n=24, fill=colour, color="white", width=0.7)
            c.text(f(v, e) if pair != "P" else f(18.4, 0.275), STRUT + f"{pair}, {PAIRS[pair]:.2f} V", pos="above" if pair != "P" else "right", color=colour, gap=5)
        mid = volts(end, end, PAIRS[low], PAIRS[high])
        side = 1 if end == 20 else -1
        c.text(f(end + 0.8 * side, mid), STRUT + f"end {end}.0 mL", pos="right" if side > 0 else "left", color=colour)


def electron(c, x, y, r=0.12, full=True, layer=None):
    """An electron, or with full=False an empty place for one."""
    more = {} if layer is None else {"layer": layer}
    if full:
        c.circle((x, y), r, n=24, fill=GOLD, color=GOLD_EDGE, width=0.8, **more)
    else:
        c.circle((x, y), r, n=24, fill="white", color=GOLD_EDGE, width=0.8, dash="dashed", **more)


def row(c, x, y, n, step=0.3, r=0.12, full=True):
    """n electrons in a row with its middle at (x, y)."""
    for k in range(n):
        electron(c, x + (k - (n - 1) / 2) * step, y, r, full)


def ce(species, n=1):
    """A formula as TeX, with a number before it."""
    return "$" + (f"{n}\\," if n > 1 else "") + particles.tex(species) + "$"


def equation(left, right):
    """A balanced equation as TeX. Atoms and charges are counted first, and a wrong one is an error."""
    return "$" + particles.equation(left, right, arrow="\\rightarrow") + "$"


def lines(c, x, y, words, pos="center", step=0.45, **kw):
    """Lines of words with their middle at the height y."""
    for k, t in enumerate(words):
        c.text((x, y + step * ((len(words) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, **kw)


def table(c, xs, y, heads, rows, high=0.8, head=0.55):
    """The rules and the heads of a table with the edges xs, from y downward. Gives the middles of the columns and of the rows."""
    mid = [(a + b) / 2 for a, b in zip(xs, xs[1:], strict=False)]
    for x, t in zip(mid, heads, strict=True):
        c.text((x, y - head / 2), STRUT + t, color="mutedtext")
    for k in range(rows + 1):
        c.segment((xs[0], y - head - k * high), (xs[-1], y - head - k * high), color="muted", width=0.9 if k in (0, rows) else 0.45)
    return mid, [y - head - (k + 0.5) * high for k in range(rows)]


def empty(c, x, y, w=1.3, h=0.5):
    """A field that the reader fills."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, fill="white", color="muted", width=0.8, dash="dashed")


def frame(c, x0, y0, x1, y1, head="", foot=""):
    """A thin frame with words over it and under it."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="light", width=style.AXIS, closed=True, layer=0)
    if head:
        c.text(((x0 + x1) / 2, y1 + 0.33), STRUT + head)
    if foot:
        c.text(((x0 + x1) / 2, y0 - 0.36), STRUT + foot, color="mutedtext")


def iodine(c, x, y, r=0.15, turn=0.0, layer=None):
    """A molecule of iodine: two brown balls that touch."""
    more = {} if layer is None else {"layer": layer}
    for s in (-1, 1):
        c.circle((x + s * 0.92 * r * math.cos(turn), y + s * 0.92 * r * math.sin(turn)), r, n=24, fill=IODINE, color="#5B2C0A", width=0.6, **more)


def iodide(c, x, y, r=0.15, layer=None):
    """An iodide ion: one pale ball with a minus."""
    more = {} if layer is None else {"layer": layer}
    c.circle((x, y), r, n=24, fill="#EADFF0", color="#6B4A7E", width=0.7, **more)
    c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color="#6B4A7E", width=0.9)


def thio(c, x, y, r=0.17, layer=None):
    """A thiosulfate ion, drawn as a triangle in the colour of the titrant."""
    more = {} if layer is None else {"layer": layer}
    c.polygon([(x + r * math.cos(t), y + r * math.sin(t)) for t in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)], fill=tint(TITRANT, 0.55), color=TITRANT, width=0.8, **more)


def spread(n, x0, y0, x1, y1, apart, seed=1):
    """n places in a field that are at least `apart` from each other, by a fixed start of chance."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(60000):
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= apart for q in out):
            out.append(p)
            if len(out) == n:
                return out
    raise ValueError(f"only {len(out)} of {n} places fit")


# ------------------------------------------------------------------------------------------------------------- glass
def _between(outline, z):
    return float(np.interp(z, [p[1] for p in outline], [p[0] for p in outline]))


BOTTLE = [(0.50, 0.0), (0.56, 0.05), (0.56, 1.05), (0.50, 1.22), (0.24, 1.42), (0.21, 1.50), (0.21, 1.72)]
FLASK = [(0.62, 0.0), (0.70, 0.06), (0.68, 0.16), (0.24, 1.10), (0.22, 1.18), (0.22, 1.50)]


def vessel(c, outline, x, y, s, top, colour, front=True):
    """A vessel with its foot at y, filled up to the share-height `top` of the outline, s times the size."""
    pts = [p for p in outline if p[1] < top] + [(_between(outline, top), top)]
    if top > 0:
        c.polygon([(x - s * r, y + s * z) for r, z in pts] + [(x + s * r, y + s * z) for r, z in reversed(pts)], fill=colour, color=None)
        r = _between(outline, top)
        c.segment((x - s * r, y + s * top), (x + s * r, y + s * top), color=GLASS, width=0.6)
    if front:
        c.path([(x - s * r, y + s * z) for r, z in reversed(outline)] + [(x + s * r, y + s * z) for r, z in outline], color=GLASS, width=1.1)


def flask(c, x, y, s=1.0, top=0.62, colour=WATER):
    vessel(c, FLASK, x, y, s, top, colour)
    for side in (-1, 1):
        c.segment((x + side * 0.22 * s, y + 1.5 * s), (x + side * 0.28 * s, y + 1.52 * s), color=GLASS, width=1.1)


def stopper(c, x, y, s=1.0):
    c.polygon([(x - 0.18 * s, y + 1.52 * s), (x + 0.18 * s, y + 1.52 * s), (x + 0.22 * s, y + 1.78 * s), (x - 0.22 * s, y + 1.78 * s)],
              fill="#DCE5EA", color=GLASS, width=0.9)
    c.rounded_rect(x - 0.3 * s, y + 1.78 * s, x + 0.3 * s, y + 1.92 * s, 0.04 * s, fill="#DCE5EA", color=GLASS, width=0.9)


def flakes(c, x, y, s, colour, edge, n=60, low=0.06, high=0.95, seed=3, size=0.05, sunk=0.55):
    """Flakes in a bottle: most of them lie near the ground, by a fixed start of chance."""
    rng = np.random.default_rng(seed)
    for _ in range(n):
        z = low + (high - low) * rng.random() ** (1 + 4 * sunk)
        r = _between(BOTTLE, z) - 1.6 * size
        u, a, b = rng.uniform(-r, r), size * rng.uniform(0.7, 1.4), size * rng.uniform(0.5, 0.9)
        t = rng.uniform(0, math.pi)
        way = [(a * math.cos(w) * math.cos(t) - b * math.sin(w) * math.sin(t), a * math.cos(w) * math.sin(t) + b * math.sin(w) * math.cos(t))
               for w in np.linspace(0, 2 * math.pi, 9)[:-1]]
        c.polygon([(x + s * (u + p), y + s * (z + q)) for p, q in way], fill=colour, color=edge, width=0.35)


def bottle(c, x, y, s=1.0, colour=WATER, top=1.51, closed=True):
    """The bottle of Winkler: a narrow neck and a ground stopper. top is the height of the liquid."""
    vessel(c, BOTTLE, x, y, s, top, colour)
    if closed:
        stopper(c, x, y, s)


def sheet(c, x0, y0, x1, y1, fill="#FBFAF4"):
    """A page of a notebook."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="muted", width=0.8)


__all__ = ["ANALYTE", "BLUE", "BOTTLE", "CE", "CREAM", "FE", "FLASK", "GLASS", "GOLD", "GOLD_EDGE", "INDICATOR", "IODINE", "MATRIX", "POTENTIAL",
           "PRODUCT", "RIGHT", "RUST", "STEP", "STRAW", "STRUT", "TITRANT", "W", "WATER", "WRONG", "bottle", "ce", "cross", "curve", "electron",
           "empty", "equation", "flakes", "flask", "frame", "graph", "hook", "iodide", "iodine", "lines", "oxygen", "page", "row", "sheet", "smooth",
           "spread", "stopper", "table", "thio", "tint", "two_curves", "vessel", "volts"]
