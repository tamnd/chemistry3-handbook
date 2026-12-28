"""Shared by the figures of M2, Chapter 8: gaps with their sources, bands as ladders with some rungs filled, the strip of visible light.

The gaps are those of the text, in eV near 300 K, from the table of Strehlow and Cook (strehlow1973), and for zinc blende from
wikipediazincsulfide2026. For cadmium sulfide and cadmium selenide the table has two numbers, one for each way in which the light swings; we take
the middle. The edges of the cells are from wikipedialatticeconstant2026.

    rungs(c, 2.0, 1.5, 1.0, 3.0, 0.5)        a band 1.5 cm wide from 1.0 to 3.0, the lower half of its rungs filled
    rainbow(c, f, 0, 1)                      the strip of visible light on a frame f with the wavelength in nm
    net(c, 2.0, 2.0, 1.5, STONE, STONE)      the cell with the net of diamond, 1.5 cm wide
"""

import csv
import math
import os

import numpy as np
from _m2_bands import (
    ANTI,
    ATOM,
    BACK,
    BAND,
    BOND,
    COPPER,
    EMPTY,
    FILL,
    FULL,
    FULLC,
    MAIN,
    MARK,
    MINUS,
    PLUS,
    SECOND,
    card,
    figure,
    note,
    page,
    pl,
    say,
    tint,
)

K = 8.617333e-5                                                        # Boltzmann's constant in eV/K
GAP = {"C": 5.47, "ZnS": 3.54, "GaP": 2.22, "Si": 1.12, "Ge": 0.665, "Sn": 0.08, "GaAs": 1.42, "GaN": 3.39, "CdS": 2.42, "CdSe": 1.72,
       "NaCl": 8.97, "ZnO": 3.35, "ZnSe": 2.67, "ZnTe": 2.25, "InP": 1.34, "InAs": 0.356, "CdTe": 1.517, "InSb": 0.17}
CELL = {"C": 3.567, "Si": 5.431, "Ge": 5.658, "GaP": 5.4505, "GaAs": 5.653, "InP": 5.869, "InAs": 6.0583, "ZnS": 5.420, "CdTe": 6.482, "InSb": 6.479}
LOOK = {"C": "#F3F6F8", "ZnS": "#FFFFFF", "GaP": "#E8923A", "Si": "#8A93A0"}      # drawn colours, no measurement
ELECTRON, HOLE = "#1D4ED8", "#BE123C"
MINUS_SIGN = "\N{MINUS SIGN}"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")


def edge(gap):
    """Wavelength in nm of a photon with the energy gap in eV."""
    return 1240 / gap


def factor(gap, t):
    """exp(-gap / 2kT)."""
    return math.exp(-gap / (2 * K * t))


assert [round(edge(GAP[s])) for s in ("C", "ZnS", "GaP", "Si", "CdS", "CdSe")] == [227, 350, 559, 1107, 512, 721]
assert [round(factor(GAP[s], 310) / factor(GAP[s], 300), 1) for s in ("Si", "Ge", "C")] == [2.0, 1.5, 30.3]


def visible(nm):
    """About the colour of a visible wavelength on a screen, as in figs/P5/_p5.py."""
    for a, b, first, last in ((380, 440, (0.45, 0, 0.75), (0.2, 0.1, 0.95)), (440, 490, (0.2, 0.1, 0.95), (0, 0.55, 0.8)),
                              (490, 530, (0, 0.55, 0.8), (0, 0.62, 0.15)), (530, 580, (0, 0.62, 0.15), (0.8, 0.72, 0)),
                              (580, 620, (0.8, 0.72, 0), (0.9, 0.38, 0)), (620, 780, (0.9, 0.38, 0), (0.62, 0, 0))):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(255 * (p + t * (q - p))):02X}" for p, q in zip(first, last, strict=True))
    raise ValueError(f"{nm} nm is not visible")


WAVES = np.arange(380, 781, 2.0)                                        # nm


def _bell(m, a, b):
    return np.exp(-0.5 * ((WAVES - m) / np.where(WAVES < m, a, b)) ** 2)


# The eye: the fit of Wyman, Sloan and Shirley (2013) to the table of the CIE for 2 degrees, as in figs/P5/_p5_09.py
EYE = np.array([1.056 * _bell(599.8, 37.9, 31.0) + 0.362 * _bell(442.0, 16.0, 26.7) - 0.065 * _bell(501.1, 20.4, 26.2),
                0.821 * _bell(568.8, 46.9, 40.5) + 0.286 * _bell(530.9, 16.3, 31.1),
                1.217 * _bell(437.0, 11.8, 36.0) + 0.681 * _bell(459.0, 26.0, 13.8)])
SCREEN = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])


def passes(nm, soft=6.0):
    """The share of the light that a solid with its edge at nm lets pass, on WAVES: a step, a little soft."""
    return 1 / (1 + np.exp(-(WAVES - nm) / soft))


def look(share):
    """The computed colour of a light with these shares on a screen. White is a light with the same energy at every wavelength."""
    v = SCREEN @ ((EYE * share).sum(axis=1) / EYE.sum(axis=1))
    v = np.clip(v / (SCREEN @ np.ones(3)), 0, 1)
    v = np.where(v <= 0.0031308, 12.92 * v, 1.055 * np.power(v, 1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * x):02X}" for x in v)


def rainbow(c, f, y0, y1, a=400, b=700, step=5, pale=0.0):
    """The strip of visible light between the wavelengths a and b on the frame f."""
    for nm in range(a, b, step):
        ink = visible(nm + step / 2)
        p, q = f(nm, 0)[0], f(nm + step, 0)[0]
        c.polygon([(p, y0), (q + 0.01, y0), (q + 0.01, y1), (p, y1)], color=None, fill=tint(ink, pale) if pale else ink, layer=BACK)


def rungs(c, x, w, lo, hi, share, n=14, ink=FULLC, empty=EMPTY, width=2.0):
    """A band as a ladder with n rungs between the heights lo and hi. The lowest part, share, is filled."""
    for i in range(n):
        y = lo + (hi - lo) * (i + 0.5) / n
        full = i < round(share * n)
        c.segment((x - w / 2, y), (x + w / 2, y), color=ink if full else empty, width=width if full else 0.7, layer=MAIN)
    c.rounded_rect(x - w / 2 - 0.06, lo, x + w / 2 + 0.06, hi, 0.05, color="muted", fill=None, width=0.6, layer=BACK)


def axis(c, x, y0, y1, words="energy"):
    c.path([(x, y0), (x, y1)], color="ink", width=0.9, arrow="->")
    c.text((x, y1), r"\strut " + words, pos="above", gap=1)


def dot(c, x, y, ink=ELECTRON, r=0.13):
    """An electron, a full disc; with ink HOLE an empty place, a ring."""
    c.circle((x, y), r, color=ink, width=1.3, fill=ink if ink != HOLE else "white", layer=MARK)


CORNER = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
FACE = [(0.5, 0.5, z) for z in (0, 1)] + [(0.5, y, 0.5) for y in (0, 1)] + [(x, 0.5, 0.5) for x in (0, 1)]
INSIDE = [(0.25, 0.25, 0.25), (0.75, 0.75, 0.25), (0.75, 0.25, 0.75), (0.25, 0.75, 0.75)]


def flat(p, turn=0.27, tilt=0.26):
    """A place in the cell seen from the front, a little from the right and from above: (right, up, depth)."""
    x, y, z = (v - 0.5 for v in p)
    a, b = x * math.cos(turn) + y * math.sin(turn), -x * math.sin(turn) + y * math.cos(turn)
    return a, z * math.cos(tilt) + b * math.sin(tilt), b * math.cos(tilt) - z * math.sin(tilt)


def net(c, x, y, size, outer, inner, r=0.09, change=None):
    """The cell of diamond or zinc blende around (x, y). change is {place: colour} for one other atom."""
    def at(p):
        a, b, _ = flat(p)
        return (x + size * a, y + size * b)

    for p in CORNER:
        for d in range(3):
            q = tuple(1 if i == d else v for i, v in enumerate(p))
            if q != p:
                c.segment(at(p), at(q), color="muted", width=0.6, layer=BACK)
    for p in INSIDE:
        for q in CORNER + FACE:
            if abs(math.dist(p, q) - math.sqrt(3) / 4) < 1e-6:
                c.segment(at(p), at(q), color=ATOM, width=1.6, layer=BACK)
    for p in sorted(CORNER + FACE + INSIDE, key=lambda q: -flat(q)[2]):
        ink = (change or {}).get(p, inner if p in INSIDE else outer)
        c.circle(at(p), r * size, color=ATOM, width=0.7, fill=ink, layer=FILL)
    return at


def stone(c, x, y, size, ink, pale=False):
    """A cut stone seen from the side, with a light and a dark half."""
    s = size
    top = [(-0.5, 0.18), (-0.3, 0.42), (0.3, 0.42), (0.5, 0.18)]
    faces = [([(-0.5, 0.18), (-0.3, 0.42), (-0.16, 0.18)], 0.25), ([(-0.3, 0.42), (0.3, 0.42), (0.16, 0.18), (-0.16, 0.18)], 0.5),
             ([(0.3, 0.42), (0.5, 0.18), (0.16, 0.18)], 0.1), ([(-0.5, 0.18), (-0.16, 0.18), (0, -0.5)], 0.0),
             ([(-0.16, 0.18), (0.16, 0.18), (0, -0.5)], 0.35), ([(0.16, 0.18), (0.5, 0.18), (0, -0.5)], 0.12)]
    assert len(top) == 4
    for f, t in faces:
        c.polygon([(x + s * a, y + s * b) for a, b in f], color=ATOM, width=0.7, fill=tint(ink, t) if ink != "#FFFFFF" else "white", layer=FILL)


def lump(c, x, y, size, ink):
    """A broken piece of a grey solid."""
    out = [(-0.5, -0.2), (-0.38, 0.22), (-0.05, 0.4), (0.34, 0.3), (0.5, -0.05), (0.3, -0.34), (-0.2, -0.38)]
    mid = (0.05, 0.04)
    for i, (p, q) in enumerate(zip(out, out[1:] + out[:1], strict=True)):
        c.polygon([(x + size * a, y + size * b) for a, b in (p, q, mid)], color=ATOM, width=0.7, fill=tint(ink, (0.15, 0.45, 0.6, 0.3, 0.0, 0.08, 0.2)[i]), layer=FILL)


def table(name, file):
    with open(os.path.join(DATA, name, "extract", file), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


__all__ = [
    "ANTI",
    "ATOM",
    "BACK",
    "BAND",
    "BOND",
    "CELL",
    "COPPER",
    "ELECTRON",
    "EMPTY",
    "FILL",
    "FULL",
    "FULLC",
    "GAP",
    "HOLE",
    "LOOK",
    "MAIN",
    "MARK",
    "MINUS",
    "MINUS_SIGN",
    "PLUS",
    "SECOND",
    "WAVES",
    "K",
    "axis",
    "card",
    "dot",
    "edge",
    "factor",
    "figure",
    "look",
    "lump",
    "math",
    "net",
    "note",
    "np",
    "page",
    "passes",
    "pl",
    "rainbow",
    "rungs",
    "say",
    "stone",
    "table",
    "tint",
    "visible",
]  # fmt: skip
