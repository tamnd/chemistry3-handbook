"""Shared by the figures of Chapter 3 of P9: the measured curves of the three proteins, invented bands made of rungs, levels with rungs, arrows.

A straight arrow is light, a wavy arrow is no light. A thin curve is the light that goes in, a thick curve is the light that comes out. A filled
dot is measured, an open ring is computed or folded. Curves of proteins are measured (data/P9/glowing-spectra), all others say "invented" or "sketch".
"""

import csv
import os

from _p9_mea import (
    BACK,
    BAD,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    STAR,
    K,
    Plot,
    ball,
    card,
    figure,
    hue,
    lines,
    math,
    np,
    page,
    star,
    tint,
    wavy,
    words,
)

FINE = "footnotesize"
LIGHT = "#6D28D9"                        # the photon that goes in
BLUE, GREEN, YELLOW = "#1D4ED8", "#15803D", "#9A6B00"
PROTEINS = {"mTurquoise2": ("blue", BLUE, 21510.0), "EGFP": ("green", GREEN, 19972.0), "mVenus": ("yellow", YELLOW, 19180.0)}  # word, colour, crossing in 1/cm
CURVES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P9", "glowing-spectra", "extract", "curves.csv")


def _read():
    out = {}
    with open(CURVES, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(x for x in f if not x.startswith("#")):
            out.setdefault((r["protein"], r["side"]), []).append((float(r["wavelength_nm"]), float(r["height"])))
    return {k: (np.array([a for a, _ in v]), np.array([b for _, b in v])) for k, v in out.items()}


SPECTRA = _read()


def height(name, side, wave):
    """The height of a measured curve at a wavenumber in 1/cm."""
    nm, h = SPECTRA[name, side]
    return np.interp(1e7 / np.asarray(wave, float), nm, h, left=0, right=0)


def points(name, side):
    """The curve as wavenumbers and heights, from the red end to the blue end."""
    nm, h = SPECTRA[name, side]
    return 1e7 / nm[::-1], h[::-1]


for _n, (_, _, _e) in PROTEINS.items():
    assert abs(height(_n, "in", _e) - height(_n, "out", _e)) < 0.03, _n


def shares(mean, n=7):
    """The shares of the lines for two equal springs: the light climbs `mean` steps on average."""
    return [math.exp(-mean) * mean**k / math.factorial(k) for k in range(n)]


def band(wave, zero, step, mean, side=1, wide=330.0, n=7):
    """An invented band: lines at zero + side*k*step with the shares above, each one as wide as `wide` (standard deviation). The top is not set to 1."""
    x = np.asarray(wave, float)
    return sum(s * np.exp(-((x - zero - side * k * step) ** 2) / (2 * wide**2)) for k, s in enumerate(shares(mean, n)))


def one(y):
    return np.asarray(y) / np.max(y)


def bold(text):
    return "\\textbf{" + text + "}"


def thousands(v):
    return f"{v:,.0f}"


def state(c, x0, x1, y, name="", color=INK, rungs=(), side="left", width=2.4):
    """An electronic state: a thick line with its name, and thin lines above it for more shaking."""
    c.segment((x0, y), (x1, y), color=color, width=width)
    for d in rungs:
        c.segment((x0, y + d), (x1, y + d), color=color, width=0.6)
    if name:
        words(c, x0 - 0.15 if side == "left" else x1 + 0.15, y, name, pos="left" if side == "left" else "right", color=color)


def light(c, p, q, color=GLOW, width=2.0):
    c.arrow(p, q, color=color, width=width)


def heat(c, p, q, turns=4, amp=0.09, width=1.3, color=HEAT):
    wavy(c, p, q, color=color, width=width, amp=amp, turns=turns)


def stream(c, x0, y0, x1, y1, w, color, k=0.62, tip=True):
    """A stream of the width w from the middle (x0, y0) to the middle (x1, y1), with a head."""
    x = np.linspace(x0, x1, 60)
    t = (x - x0) / (x1 - x0)
    y = y0 + (y1 - y0) * t * t * (3 - 2 * t)
    c.polygon([*zip(x, y + w / 2, strict=True), *zip(x[::-1], y[::-1] - w / 2, strict=True)], fill=tint(color, k), color=None, layer=FILL)
    for s in (1, -1):
        c.path(list(zip(x, y + s * w / 2, strict=True)), color=color, width=0.8, layer=FILL)
    if tip:
        r = w / 2 + 0.14
        c.polygon([(x1, y1 - r), (x1 + 0.42, y1), (x1, y1 + r)], fill=tint(color, k), color=color, width=0.8, layer=FILL)


def shade(c, f, xs, ys, color, k=0.8):
    """The area under a curve in the plot f."""
    top = [f.at(u, v) for u, v in zip(xs, ys, strict=True)]
    c.polygon([f.at(xs[0], f.ys[0]), *top, f.at(xs[-1], f.ys[0])], fill=tint(color, k), color=None, layer=BACK)


__all__ = [
    "BACK", "BAD", "BLUE", "DONE", "FILL", "FINE", "FULL", "GLOW", "GREEN", "GREY", "HEAT", "INK", "LIGHT", "PALE", "PROTEINS", "SPECTRA", "STAR", "YELLOW", "K", "Plot", "ball", "band", "bold",
    "card", "figure", "heat", "height", "hue", "light", "lines", "math", "np", "one", "page", "points", "shade", "shares", "star", "state", "stream", "thousands", "tint", "wavy", "words",
]
