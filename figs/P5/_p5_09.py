"""Shared by the figures of P5, Chapter 9: three dyes of the leaf, the colour that is left, the strength of a band, the
energies of chains, and light without a dye.

    t = 10 ** -leaf(2)                             # what two layers of the model leaf let pass on the wavelengths W
    colour(t)                                      # its computed colour on a white page
    strip(c, x0, x1, y0, y1, t)                    # the light of a lamp from 400 to 700 nm behind it

The eye is the fit of Wyman, Sloan and Shirley (2013) to the table of the CIE for a field of 2 degrees. White is a light with
the same energy at every wavelength. Run the file by itself: it prints the numbers of the chapter and compares them.
"""

import csv
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from _p5 import GLASS, GREY, JUMP, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, cross, hook, page, photon, says, tint, visible
from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                    # the width of the page in centimetres
CAROTENE, GREEN_A, GREEN_B = "#C2410C", "#0F766E", "#7A8B12"
DATA = Path(__file__).resolve().parents[2] / "data" / "P5" / "carrot-and-leaf" / "extract" / "coefficients.csv"
WAVES = np.arange(380, 701, 2.0)                   # nm
M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
F_AREA = 4.319e-9                                  # f = F_AREA * area, with the area in L/(mol cm) times 1/cm
F_DIPOLE = 4.702e-7                                # f = F_DIPOLE * wavenumber * dipole^2, in 1/cm and debye
SHADOW = 2.302585e3 / 6.02214e23                   # cm^2 for each L/(mol cm)
ELECTRON_PM = 4.80320e-2                           # debye for one charge and one picometre
EV_NM, PER_CM = 1239.842, 8065.544                 # eV nm, 1/cm for one eV
BOX = 0.3760301                                    # h^2/8m in eV nm^2
SHARES = {"chlorophyll_a": 3, "chlorophyll_b": 1, "beta_carotene": 1}    # our model leaf


def say(c, x, y, words, pos="right", color="ink", size="small", gap=0):
    """Words on the page that do not jump up or down with their letters."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=color, size=size, gap=gap)


def num(x):
    """A number with a comma between the thousands, from 10,000 on."""
    return f"{round(x):,}" if abs(x) >= 9999.5 else str(round(x))


# ---------------------------------------------------------------------------------------------- the dyes
@lru_cache
def _table():
    with open(DATA, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def dye(name):
    """The coefficients of beta_carotene, chlorophyll_a or chlorophyll_b on WAVES."""
    return _table()[name]


def leaf(layers=1.0):
    """The absorbance of the model leaf: shares 3 : 1 : 1, and a top of 1.5 for one layer."""
    a = sum(s * dye(k) for k, s in SHARES.items())
    return layers * 1.5 * a / a.max()


# ---------------------------------------------------------------------------------------------- the eye
def _g(m, a, b):
    return np.exp(-0.5 * ((WAVES - m) / np.where(WAVES < m, a, b)) ** 2)


EYE = np.array([1.056 * _g(599.8, 37.9, 31.0) + 0.362 * _g(442.0, 16.0, 26.7) - 0.065 * _g(501.1, 20.4, 26.2),
                0.821 * _g(568.8, 46.9, 40.5) + 0.286 * _g(530.9, 16.3, 31.1),
                1.217 * _g(437.0, 11.8, 36.0) + 0.681 * _g(459.0, 26.0, 13.8)])


def answers(t):
    """The three answers of the eye to the part t of the white light, each 1 for white."""
    return EYE @ np.asarray(t, float) / EYE.sum(axis=1)


def colour(t, full=False):
    """The colour on a white page. With full it is made as bright as the page can show it."""
    s = M @ (EYE @ np.asarray(t, float)) / (M @ EYE.sum(axis=1))
    s = s / s.max() if full else s
    s = np.clip(s, 0, 1)
    s = np.where(s <= 0.0031308, 12.92 * s, 1.055 * s ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * v):02X}" for v in s)


def bright(t):
    """How bright the light is for the eye, as a part of the white light."""
    return float(answers(t)[1])


def bell(nm, width, high=1.0):
    """A band on WAVES with its middle and its width at half height in nm."""
    return high * np.exp(-4 * math.log(2) * ((WAVES - nm) / width) ** 2)


def two_yellows():
    """Two lights with one colour: a single band at 578 nm, and a band in the green with one in the red."""
    one = bell(578, 20)
    a, b = bell(545, 14), bell(650, 14)
    goal = EYE @ one
    mix, *_ = np.linalg.lstsq(np.column_stack([EYE[:2] @ a, EYE[:2] @ b]), goal[:2], rcond=None)
    return one, mix[0] * a + mix[1] * b


def dark(hue, part):
    """A colour with only a part of its light, on a screen."""
    v = [int(hue[k : k + 2], 16) / 255 for k in (1, 3, 5)]
    p = max(0.0, min(1.0, float(part))) ** (1 / 2.2)
    return "#" + "".join(f"{round(255 * x * p):02X}" for x in v)


def strip(c, x0, x1, y0, y1, t=None, n=120, low=400.0, high=700.0):
    """The light of a lamp from low to high nm, short waves on the left. t is the part that passes, on WAVES."""
    for k in range(n):
        nm = low + (high - low) * (k + 0.5) / n
        part = 1.0 if t is None else np.interp(nm, WAVES, t)
        a, b = x0 + (x1 - x0) * k / n, x0 + (x1 - x0) * (k + 1) / n + 0.012
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], color=None, width=0, fill=dark(visible(nm), part))


# ---------------------------------------------------------------------------------------------- strength
def area(name, low, high):
    """The area of a band against the wavenumber, in L/(mol cm) times 1/cm, by trapezes."""
    k = (WAVES >= low) & (WAVES <= high)
    x, y = 1e7 / WAVES[k][::-1], dye(name)[k][::-1]
    return float(np.sum((x[1:] - x[:-1]) * (y[1:] + y[:-1]) / 2))


def middle(name, low, high):
    """The wavenumber at which the band has its balance."""
    k = (WAVES >= low) & (WAVES <= high)
    x, y = 1e7 / WAVES[k], dye(name)[k]
    return float(np.trapezoid(x * y, x) / np.trapezoid(y, x))


def dipole(f, wavenumber):
    """The transition dipole in debye."""
    return math.sqrt(f / F_DIPOLE / wavenumber)


# ---------------------------------------------------------------------------------------------- chains
POLYENES = {2: 217.0, 3: 260.0, 4: 302.0, 5: 346.0, 6: 369.0, 11: 451.0, 12: 475.0, 15: 504.0}      # Kuhn 1949, Table I
CYANINES = {6: 423.0, 8: 557.0, 10: 650.0, 12: 758.0}


def free_box(electrons, bonds, bond=0.123):
    """The first jump of a free box in eV, with its length in bonds of nm."""
    return BOX * (electrons + 1) / (bonds * bond) ** 2


def line_of_chains():
    """The straight line of the photon energy against 1/q for the chains with three double bonds and more."""
    q = np.array([k for k in POLYENES if k >= 3], float)
    e = np.array([EV_NM / POLYENES[int(k)] for k in q])
    b, a = np.polyfit(1 / q, e, 1)
    return float(a), float(b)


# ---------------------------------------------------------------------------------------------- without a dye
OXYGEN = {330: 35.1, 404: 14.8, 532: 4.55, 660: 1.95, 710: 1.41}      # 1e-27 cm^2, He and others 2021, Table 2, measured


def film(nm, thick, angle=0.0, n=1.33):
    """The part of the light that the two faces of a film send back together, 1 at its brightest. One of the two turns its swing over."""
    way = 2 * thick * math.sqrt(n * n - math.sin(math.radians(angle)) ** 2)
    return np.sin(math.pi * way / np.asarray(nm, float)) ** 2


def axes(c, f, xs=(), ys=(), x="", y="", xn=num, yn=str, left=True, size="footnotesize"):
    """Two plain axes at the edges of the frame, with their numbers. x stands under the right end, y over the left one."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.segment(f(x0, y0), f(x1, y0), width=0.9)
    if left:
        c.segment(f(x0, y0), f(x0, y1), width=0.9)
    for t in xs:
        p = f(t, y0)
        c.segment(p, (p[0], p[1] - 0.1), width=0.8)
        say(c, p[0], p[1] - 0.32, xn(t), pos="center", size=size)
    for t in ys:
        p = f(x0, t)
        c.segment(p, (p[0] - 0.1, p[1]), width=0.8)
        say(c, p[0] - 0.18, p[1], yn(t), pos="left", size=size)
    if x:
        p = f(x1, y0)
        say(c, p[0], p[1] - 0.72, x, pos="left", color="mutedtext")
    if y:
        p = f(x0, y1)
        say(c, p[0] - 0.05, p[1] + 0.27, y, color="mutedtext")


def curve(c, f, xs, ys, colour, width=1.2, dash="solid"):
    c.path([f(x, y) for x, y in zip(xs, ys, strict=True)], color=colour, width=width, dash=dash)


def hill(c, f, xs, ys, colour, light=0.75, width=1.1, base=0.0, line=True):
    """A curve with its area."""
    pts = [f(x, y) for x, y in zip(xs, ys, strict=True)]
    c.path([f(xs[0], base), *pts, f(xs[-1], base)], closed=True, color=None, width=0, fill=tint(colour, light), layer=BACK)
    if line:
        c.path(pts, color=colour, width=width)


def square(c, x, y, fill, size=0.8, words="", below=True):
    """A square of colour with its middle at (x, y)."""
    h = size / 2
    c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], color="ink", width=0.7, fill=fill)
    if words:
        say(c, x, y - h - 0.25 if below else y + h + 0.25, words, pos="center")


__all__ = [
    "BACK", "BOX", "CAROTENE", "CYANINES", "ELECTRON_PM", "EV_NM", "EYE", "FULL", "GLASS", "GREEN_A", "GREEN_B", "GREY", "JUMP", "LOST", "MARK",
    "OXYGEN", "PER_CM", "POLYENES", "RIGHT", "SHADOW", "SHAKE", "TURN", "W", "WAVES", "WRONG", "Frame", "answers", "area", "axes", "bell",
    "bright", "colour", "cross", "curve", "dark", "dipole", "dye", "figure", "film", "free_box", "hill", "hook", "leaf", "line_of_chains", "math",
    "middle", "np", "num", "page", "photon", "say", "says", "square", "strip", "tint", "two_yellows", "visible",
]
