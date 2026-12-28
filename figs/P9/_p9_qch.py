"""Shared by the figures of Chapter 6 of P9: the numbers of quinine and salt, the fits of the open data, a partner, a glass, a lamp.

A partner (quencher) is a small square of the colour PART, a molecule is a grey disc, and an excited one has a star. A filled dot was measured, an
open ring is invented, and a curve that we computed has the word "model" or its formula beside it.
"""

from _p9_jab import (
    BACK,
    BAD,
    DONE,
    FILL,
    FINE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    SPIN,
    STAR,
    Plot,
    ball,
    bold,
    card,
    dot,
    figure,
    heat,
    light,
    math,
    np,
    page,
    ring,
    rows,
    star,
    state,
    tint,
    turn,
    wavy,
    words,
)

PART = "#BE185D"                         # the partner that puts out the light
WARM = "#C2410C"                         # the warmer one of two
WIDE = 2.54 * FULL                       # the width of a page in cm
KF, KNR, KQ = 2.83e7, 2.35e7, 5.2e9      # quinine: light and loss per second; chloride: L/(mol s)
T0 = 19.3                                # ns, quinine without salt
KSV = KQ * T0 * 1e-9                     # 100 L/mol
AVOGADRO = 6.02214076e23


def part(c, x, y, r=0.14, color=PART, width=0.9):
    """A partner: a small square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=tint(color, 0.45), color=color, width=width)


def glass(c, x, y, w, h, fill="#EAF3FB", top=0.8):
    """A glass with its lower left corner at (x, y), filled up to the share top of its height."""
    c.polygon([(x, y), (x + w, y), (x + w, y + top * h), (x, y + top * h)], fill=fill, color=None, layer=BACK)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=INK, width=1.6)
    c.segment((x, y + top * h), (x + w, y + top * h), color=GREY, width=0.7)


def acetone(nm):
    """The points of one colour from the open archive: helium in 1e18 per cm3, value, error. A series that stands there twice counts once."""
    seen, out = set(), []
    for r in rows("acetone-helium", "extract", "points.csv"):
        if float(r["wavelength_nm"]) != nm or r["remark"].startswith("error"):
            continue
        p = (float(r["helium_per_cm3"]) / 1e18, float(r["value"]), float(r["error"]))
        if p not in seen:
            seen.add(p)
            out.append(p)
    return tuple(np.array(v) for v in zip(*sorted(out), strict=True))


def fit(x, y, e):
    """The best line with votes 1/e**2: height at zero, slope, their doubts, chi squared for each freedom."""
    w = 1 / e**2
    s, sx, sy, sxx, sxy = w.sum(), (w * x).sum(), (w * y).sum(), (w * x * x).sum(), (w * x * y).sum()
    d = s * sxx - sx * sx
    b, a = (s * sxy - sx * sy) / d, (sxx * sy - sx * sxy) / d
    chi = (w * (y - a - b * x) ** 2).sum() / (len(x) - 2)
    return a, b, math.sqrt(sxx / d), math.sqrt(s / d), chi


__all__ = [
    "AVOGADRO", "BACK", "BAD", "DONE", "FILL", "FINE", "FULL", "GLOW", "GREY", "HEAT", "INK", "KF", "KNR", "KQ", "KSV", "LIGHT", "PALE", "PART", "SPIN", "STAR", "T0", "WARM", "WIDE", "Plot",
    "acetone", "ball", "bold", "card", "dot", "figure", "fit", "glass", "heat", "light", "math", "np", "page", "part", "ring", "rows", "star", "state", "tint", "turn", "wavy", "words",
]
