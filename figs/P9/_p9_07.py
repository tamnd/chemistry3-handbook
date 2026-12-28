"""Shared by the figures of Chapter 7 of P9: the two dyes, a string of DNA to scale, the ruler formula, the measured spectra of the proteins.

A straight arrow is light, a wavy arrow is no light, a dashed arrow to the side turns a spin. The giver is blue and the taker ochre, and each is
named or has its own shape: the giver is a disc, the taker is a disc with a ring. A filled dot is measured, an open ring is invented.
"""

import csv
from pathlib import Path

from _p9_05 import BACK, FILL, FULL, GREY, INK, MARK, REACT, WRONG, Plot, W, bold, card, cross, figure, grid, heat, lines, math, np, page, ray, tint, words

GIVER, TAKER, LAMP, SPIN = "#1D4ED8", "#A16207", "#6D28D9", "#B45309"
DATA = Path(__file__).resolve().parents[2] / "data" / "P9"
RISE = 0.34                              # nm for one base pair
EPS_TAKER, YIELD_GIVER = 104_000, 0.93   # mVenus and mTurquoise2
R0 = 5.85                                # nm, the pair of the chapter in water


def table(folder, name):
    with open(DATA / folder / "extract" / name, encoding="utf-8") as f:
        return list(csv.DictReader(r for r in f if not r.startswith("#")))


def spectrum(protein, side):
    """The measured curve as {wavelength in nm: height}."""
    return {round(float(r["wavelength_nm"])): float(r["height"]) for r in table("glowing-spectra", "curves.csv") if r["protein"] == protein and r["side"] == side}


def overlap(glow, band, eps, shift=0, step=1):
    """J of eq:rul-overlap in L nm^4/(mol cm), with the band moved to the red by `shift` nm."""
    w = [k for k in glow if k % step == 0]
    return eps * sum(glow[k] * band.get(k - shift, 0.0) * k**4 for k in w) / sum(glow[k] for k in w)


def reach(j, phi, n=1.33, k2=2 / 3):
    """The Förster distance in nm of eq:rul-r0."""
    return 0.02108 * (k2 * phi * n**-4 * j) ** (1 / 6)


def share(r, r0):
    return 1 / (1 + (np.asarray(r, float) / r0) ** 6)


def distance(s, r0):
    return r0 * (1 / s - 1) ** (1 / 6)


def giver(c, x, y, r=0.2, lit=True, name=""):
    """The giver: a blue disc."""
    c.circle((x, y), r, fill=GIVER if lit else tint(GIVER, 0.75), color=GIVER, width=1.2, layer=MARK)
    if name:
        words(c, x, y, name, color="white" if lit else GIVER)


def taker(c, x, y, r=0.2, lit=True, name=""):
    """The taker: an ochre disc with a ring."""
    c.circle((x, y), r, fill=TAKER if lit else tint(TAKER, 0.75), color=TAKER, width=1.2, layer=MARK)
    c.circle((x, y), r + 0.08, color=TAKER, width=1.0, layer=MARK)
    if name:
        words(c, x, y, name, color="white" if lit else TAKER)


def dna(c, x, y, pairs, s, before=4, after=4, radius=1.0, turn=0.0, color=GREY):
    """A string with two strands from the side. x is the place of the first dye, s the centimetres for one nm. Drawn to look at: 10.5 pairs for a turn."""
    k = np.linspace(-before, pairs + after, 12 * (before + pairs + after) + 1)
    a = math.tau * k / 10.5 + turn
    for sign in (1, -1):
        c.path([(x + s * RISE * u, y + sign * s * radius * math.cos(v)) for u, v in zip(k, a, strict=True)], color=color, width=1.4)
    for i in range(-before, pairs + after + 1):
        h = s * radius * math.cos(math.tau * i / 10.5 + turn)
        inside = 0 <= i <= pairs
        if abs(h) > 0.03:
            c.segment((x + s * RISE * i, y - h), (x + s * RISE * i, y + h), color=INK if inside else "#C4C9D1", width=1.0 if inside else 0.7, layer=FILL)


def measure(c, p, q, text, dy=0.25, color=INK, **kw):
    """A line with two ends and a length over its middle."""
    d = math.dist(p, q)
    n = (-(q[1] - p[1]) / d * 0.1, (q[0] - p[0]) / d * 0.1)
    c.segment(p, q, color=color, width=0.9)
    for e in (p, q):
        c.segment((e[0] - n[0], e[1] - n[1]), (e[0] + n[0], e[1] + n[1]), color=color, width=0.9)
    if text:
        words(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, text, color=color, **kw)


def shade(c, f, xs, ys, color, k=0.8):
    """The area under a curve in the plot f."""
    base = f.frame[1]
    top = [f.at(u, v) for u, v in zip(xs, ys, strict=True)]
    c.polygon([(top[0][0], base), *top, (top[-1][0], base)], fill=tint(color, k), color=None, layer=BACK)


def arrow(c, p, q, color=INK, width=1.6, **more):
    c.path([p, q], color=color, width=width, arrow="->", **more)


def level(c, x0, x1, y, color=INK, width=2.2):
    c.segment((x0, y), (x1, y), color=color, width=width)


def electron(c, x, y, up=True, color=INK, high=0.55):
    """An electron as an arrow for its spin, standing on its level."""
    p, q = (x, y - high / 2), (x, y + high / 2)
    c.path([p, q] if up else [q, p], color=color, width=1.7, arrow="->", layer=MARK)


__all__ = [
    "BACK", "DATA", "EPS_TAKER", "FILL", "FULL", "GIVER", "GREY", "INK", "LAMP", "MARK", "R0", "REACT", "RISE", "SPIN", "TAKER", "WRONG", "YIELD_GIVER", "Plot", "W", "arrow", "bold", "card", "cross",
    "distance", "dna", "electron", "figure", "giver", "grid", "heat", "level", "lines", "math", "measure", "np", "overlap", "page", "ray", "reach", "shade", "share", "spectrum", "table", "taker", "tint", "words",
]
