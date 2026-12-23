"""Shared by the figures of A1, Chapter 4: the forms of an acid as dots with the number of protons that are gone, crowds of them,
the bar of the shares, and the solver for the line of the chapter.

A form is darker, the more protons it has lost, and the digit in the dot says how many. So the figures read in grey too.
"""

import math

import numpy as np
from _a1 import ANALYTE, GREY, PRODUCT, STRUT, TITRANT, WRONG, page, tint
from _a1_numbers import PKA, mean_charge, shares

W = 13.46                                                    # the width of a page across the text, in centimetres
FILL = ("#E6EEFD", "#A9C4F8", "#3F74E3", "#12307A")          # the dot of the form that has lost 0, 1, 2, 3 protons
INK = ("ink", "ink", "white", "white")                       # the digit in it
LINE = ("#7A9FEF", "#3F74E3", "#1D4ED8", "#12307A")          # the curve of this form
RIM = "#12307A"
CITRIC, PHOSPHORIC = PKA["citric acid"], PKA["phosphoric acid"]
CIT = (r"$\mathrm{H_3Cit}$", r"$\mathrm{H_2Cit^-}$", r"$\mathrm{HCit^{2-}}$", r"$\mathrm{Cit^{3-}}$")
PHOS = (r"$\mathrm{H_3PO_4}$", r"$\mathrm{H_2PO_4^-}$", r"$\mathrm{HPO_4^{2-}}$", r"$\mathrm{PO_4^{3-}}$")
SODIUM, OXONIUM, HYDROXIDE = "#C9CDD4", "#F6B98A", "#CFE8E6"
KW = 1e-14


def form(c, x, y, k, r=0.17, digit=True, colour=None):
    """One particle of the acid that has lost k protons."""
    c.circle((x, y), r, n=24, fill=FILL[k], color=RIM, width=0.6)
    if digit:
        c.text((x, y), str(k), color=INK[k], size="small")


def places(n, box, apart, seed, tries=400000, inside=None):
    """n points in the box (x0, y0, x1, y1), each at least `apart` from the others."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(tries):
        x, y = rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3])
        if (inside is None or inside(x, y)) and all((x - a) ** 2 + (y - b) ** 2 >= apart ** 2 for a, b in out):
            out.append((x, y))
            if len(out) == n:
                return out
    raise ValueError(f"only {len(out)} of {n} particles found a place")


def counts(pka, ph, n=100):
    """n molecules shared out over the forms at a pH, in whole numbers with the largest rests rounded up."""
    a = [n * s for s in shares(pka, ph)]
    out = [math.floor(v) for v in a]
    for k in sorted(range(len(a)), key=lambda k: out[k] - a[k])[:n - sum(out)]:
        out[k] += 1
    return out


def crowd(c, box, numbers, seed, apart=0.4, r=0.17, digit=True):
    """A crowd of forms in a box. numbers has how many of each form."""
    kinds = [k for k, n in enumerate(numbers) for _ in range(n)]
    np.random.default_rng(seed + 1).shuffle(kinds)
    for (x, y), k in zip(places(len(kinds), box, apart, seed), kinds, strict=True):
        form(c, x, y, k, r, digit)


def grid_crowd(c, x0, y0, numbers, cols=10, step=0.42, r=0.17, seed=1):
    """A crowd in rows and columns, from the lower left corner up, in a mixed order."""
    kinds = [k for k, n in enumerate(numbers) for _ in range(n)]
    np.random.default_rng(seed).shuffle(kinds)
    for i, k in enumerate(kinds):
        form(c, x0 + step * (i % cols), y0 + step * (i // cols), k, r)


def bar(c, x0, x1, y, h, parts):
    """A bar from x0 to x1 that is cut in the shares of the forms."""
    x = x0
    for k, a in enumerate(parts):
        w = (x1 - x0) * a
        if w > 0.01:
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=FILL[k], color=RIM, width=0.6)
        x += w


def frame(c, x0, y0, x1, y1, head="", foot=""):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="light", width=0.8, closed=True, layer=0)
    if head:
        c.text(((x0 + x1) / 2, y1 + 0.33), STRUT + head)
    if foot:
        c.text(((x0 + x1) / 2, y0 - 0.33), STRUT + foot, color="mutedtext")


def surplus(ph, acids, plus=0.0, minus=0.0):
    """Plus charge minus minus charge in mol/L. acids has (constants, concentration, charge of the full form)."""
    h = 10 ** -ph
    return plus - minus + h - KW / h + sum(ct * (z0 - mean_charge(pka, ph)) for pka, ct, z0 in acids)


def solve(acids, plus=0.0, minus=0.0):
    """The pH where the surplus is zero, by halving."""
    lo, hi = -2.0, 16.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if surplus(mid, acids, plus, minus) > 0 else (lo, mid)
    return (lo + hi) / 2


def error_map(c, box):
    """The map of the short formula of a weak acid with one proton: to the right the solution is thinner, up the acid is weaker.
    In the green field c > 20 Ka and Ka c > 4 Kw, and there the short pH is within 0.05 of the whole line. Gives back the frame."""
    from chb.figlib import physics as ph

    def wrong(pka, x):
        return solve([((pka,), 10.0 ** -x, 0)]) - (pka + x) / 2

    lean, last = math.log10(20), 14 - math.log10(4)
    tip = (last - lean) / 2
    for k in range(int(10 * tip) + 1):
        x = k / 10
        assert all(abs(wrong(x + lean + (last - lean - 2 * x) * j / 20, x)) < 0.05 for j in range(21))
    assert wrong(2 + lean - 0.1, 2) > 0.05 and wrong(last - 5 + 0.1, 5) < -0.045
    f = ph.Frame(c, (0, 9), (0, 14), box=box)
    c.polygon([f(0, lean), f(tip, tip + lean), f(0, last)], fill="#D5EBE8", color=PRODUCT, width=1.4)
    f.axes("", "", "", "", xticks=range(0, 9, 2), xticklabels=("1", *(f"$10^{{-{k}}}$" for k in (2, 4, 6, 8))), yticks=range(0, 15, 2), grid=True)
    c.text((box[0] - 0.75, box[3] + 0.5), STRUT + r"$\mathrm{p}K_\mathrm{a}$", pos="right", color="mutedtext")
    c.text(((box[0] + box[2]) / 2, box[1] - 0.9), STRUT + "acid, mol/L", color="mutedtext")
    return f


assert [round(100 * s, 1) for s in shares(CITRIC, 5)] == [0.5, 35.5, 61.6, 2.5]
assert round(solve([(CITRIC, 0.050, 0)]), 2) == 2.24 and round(solve([(CITRIC, 0.050, 0)], 0.020), 2) == 2.97

__all__ = ["ANALYTE", "CIT", "CITRIC", "FILL", "GREY", "HYDROXIDE", "INK", "KW", "LINE", "OXONIUM", "PHOS", "PHOSPHORIC", "PKA",
           "PRODUCT", "RIM", "SODIUM", "STRUT", "TITRANT", "W", "WRONG", "bar", "counts", "crowd", "error_map", "form", "frame", "grid_crowd",
           "mean_charge", "page", "places", "shares", "solve", "surplus", "tint"]
