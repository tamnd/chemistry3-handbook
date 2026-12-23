"""Shared by the figures of P4, Chapter 10: the tables of 1907, the law with its brake, the balls of a step, the wheel.

The readings are those of data/P4/bodenstein-lind-1907. The lines come from the law, and an `assert` compares them with the
numbers of the text. A carrier has one more dot beside its ball: the electron without a partner.
"""

import math
import os

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, WIDE
from chb.figlib import elements
from chb.figlib import particles as pt
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
GAS = "#B4532A"                                        # the red-brown colour of bromine vapour

# ------------------------------------------------------------------------------- the tables (bodenstein1907)
_all = pl.read_table(os.path.join(ROOT, "data", "P4", "bodenstein-lind-1907", "extract", "series-301.csv"))
FIRST = pl.read_table(os.path.join(ROOT, "data", "P4", "bodenstein-lind-1907", "extract", "bromide-first.csv"))
SERIES = {}                                            # number: (a, b, times in min, x)
for _n in sorted({int(v) for v in _all["series"]}):
    _i = np.asarray(_all["series"]) == _n
    SERIES[_n] = (float(_all["a"][_i][0]), float(_all["b"][_i][0]), np.asarray(_all["t_min"])[_i], np.asarray(_all["x"])[_i])
assert len(SERIES) == 8 and SERIES[1][:2] == (0.5637, 0.2947) and SERIES[1][3][-1] == 0.2619
K = 0.0856 / 5                                         # the constant at 301.3 °C, our counting


def free(a, b, x):
    """dx/dt without the brake, in the units of the table and minutes."""
    return K * (a - x) * math.sqrt(max(b - x, 0))


def law(a, b, ten=10.0, end=150.0, h=0.05):
    """The times and x from the law, from x = 0. ten is the constant of the brake; None leaves the brake out."""
    f = lambda x: free(a, b, x) / (1 + (2 * x / (ten * max(b - x, 1e-9)) if ten else 0))
    ts, xs = [0.0], [0.0]
    for i in range(round(end / h)):
        x = xs[-1]
        k1 = f(x)
        k2 = f(x + h * k1 / 2)
        k3 = f(x + h * k2 / 2)
        ts.append((i + 1) * h)
        xs.append(x + h * (k1 + 2 * k2 + 2 * k3 + f(x + h * k3)) / 6)
    return np.array(ts), np.array(xs)


def at(run, t):
    return float(np.interp(t, *run))


_with, _without = law(*SERIES[1][:2]), law(*SERIES[1][:2], ten=None)
assert [round(at(_with, t), 4) for t in SERIES[1][2]] == [0.0654, 0.1004, 0.1292, 0.1635, 0.2098, 0.2299, 0.2475, 0.2595]
assert [round(at(_without, t), 4) for t in SERIES[1][2]] == [0.0670, 0.1043, 0.1360, 0.1749, 0.2302, 0.2551, 0.2764, 0.2890]

STARTS = sorted((b - x[0] / 2, 1000 * x[0] / t[0] / (a - x[0] / 2)) for a, b, t, x in SERIES.values())
assert np.allclose([b for b, _ in STARTS], [0.136, 0.222, 0.246, 0.261, 0.417, 0.482, 0.614, 0.764], rtol=0, atol=6e-4)
assert [round(r, 2) for _, r in STARTS] == [6.07, 7.91, 8.69, 8.70, 10.72, 11.48, 13.34, 14.29]
ROOTED = sum(math.sqrt(b) * r for b, r in STARTS) / sum(b for b, _ in STARTS)                     # the slope against the root
assert round(ROOTED, 1) == 16.7


# ------------------------------------------------------------------------------- plots and words
def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def rings(c, f, xs, ys, color=USED, r=1.7):
    """Invented readings: open rings."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, hollow=True, r=r)


def dots(c, f, xs, ys, color=USED, r=1.7):
    """Measured readings: filled dots."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, r=r)


def lines(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


# ------------------------------------------------------------------------------- balls and carriers
def electron(c, x, y, s=0.0):
    """The electron without a partner, at the upper right of a ball of radius s."""
    c.circle((x + 0.71 * (s + 0.13), y + 0.71 * (s + 0.13)), 0.062, n=16, color=HIDDEN, fill=HIDDEN, width=0.4)


def gas(c, x, y, species, r=0.3, turn=0.0):
    """A molecule or an atom of the reaction of 1907 with its letters. The balls of a molecule touch and hide no letter. A
    single atom is a carrier and gets its dot."""
    atoms = {"H2": ("H", "H"), "Br2": ("Br", "Br"), "HBr": ("H", "Br")}.get(species, (species,))
    size = {"H": 0.72 * r, "Br": r}
    far = 0.93 * sum(size[s] for s in atoms) if len(atoms) == 2 else 0.0
    left = (size[atoms[0]] - size[atoms[-1]] - far) / 2 if far else 0.0
    ux, uy = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for i, s in enumerate(atoms):
        d = left + i * far
        elements.atom(c, (x + d * ux, y + d * uy), s, r=size[s], show="symbol")
    if len(atoms) == 1:
        electron(c, x, y, size[species])


def ball(c, x, y, letter, color=GREY, r=0.3, dot=False):
    """One ball of an invented substance with its letter."""
    c.circle((x, y), r, width=0.8, color=color, fill=tint(color, 0.8), layer=FILL)
    c.label((x, y), "\\mathrm{" + letter + "}", pos="center", size="footnotesize", tick=True)
    if dot:
        electron(c, x, y, r)


def pair(c, x, y, one, two, colours=(GREY, GREY), r=0.3):
    """Two balls that hold together, with the middle at (x, y)."""
    for s, letter, colour in ((-1, one, colours[0]), (1, two, colours[1])):
        ball(c, x + s * 0.8 * r, y, letter, colour, r)


def ring(c, p, r, a0, a1, color=FORWARD, width=2.0, n=60):
    """An arc from a0 to a1 degrees with an arrow at its end; a1 < a0 goes round like a clock."""
    c.path([(p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)],
           color=color, width=width, arrow="->")


def way(c, *pts, color="muted", width=0.9, **kw):
    """A thin arrow through the points."""
    c.path(list(pts), color=color, width=width, arrow="->", **kw)


def pill(c, x, y, words, color=FORWARD, w=1.5, h=0.34, math=False, fill=None):
    """Words in a rounded box with its middle at (x, y). w and h are half of the sizes."""
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.12, color=color, width=0.9, fill=fill or tint(color, 0.88), layer=UNDER)
    (c.label if math else c.text)((x, y), words, pos="center")


__all__ = [
    "BACK",
    "FILL",
    "FIRST",
    "FORMED",
    "FORWARD",
    "FULL",
    "GAS",
    "GREY",
    "HIDDEN",
    "ROOT",
    "ROOTED",
    "SERIES",
    "STARTS",
    "UNDER",
    "USED",
    "WIDE",
    "K",
    "at",
    "ball",
    "card",
    "dots",
    "electron",
    "frame",
    "free",
    "gas",
    "law",
    "lines",
    "math",
    "np",
    "page",
    "pair",
    "pill",
    "pl",
    "pt",
    "ring",
    "rings",
    "tint",
    "way",
]
