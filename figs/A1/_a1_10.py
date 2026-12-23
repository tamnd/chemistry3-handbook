"""Shared by the figures of A1, Chapter 10: the colour of a liquid from its absorbance in red, green and blue light, a glass
from the side and from above, the colour of a wavelength, and the measured coefficients of methylene blue.

The colours of the tea are computed from three invented coefficients that look like tea. They are near to real ones, not measured.
"""

import csv
import math

import numpy as np
from _a1 import ANALYTE, GREY, PRODUCT, STRUT, TITRANT, WRONG, page, tint

W = 13.46                                        # the width of a page across the text, in centimetres
EDGE = "#5B6472"                                 # the wall of a glass
TEA = (0.0040, 0.0110, 0.0280)                   # absorbance of strong tea for each millimetre, in red, green and blue light
BLUE = (0.0300, 0.0070, 0.0016)                  # the same for the blue dye of the moving figure, a solution of 10 mg/L
TARTRAZINE, BRILLIANT = 0.053, 0.163             # L/(mg cm) at the top of the band, from the purity rules of the European Union
YELLOW_INK, BLUE_INK = "#B7860B", "#1D4ED8"


def srgb(light):
    """The hex colour of a light, given as three parts from 0 to 1 in red, green and blue."""
    out = "#"
    for v in light:
        v = min(1.0, max(0.0, v))
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        out += f"{round(255 * v):02X}"
    return out


def seen(per_mm, mm, share=1.0):
    """The colour of white light after `mm` millimetres of a liquid with the share `share` of its full strength."""
    return srgb(10 ** (-a * mm * share) for a in per_mm)


def glass(c, x, y, w, h, fill, colour, wall=0.07):
    """A glass from the side with its floor's middle at (x, y): w and h inside, filled to the height `fill`."""
    a, b = x - w / 2, x + w / 2
    c.polygon([(a - wall, y - 1.6 * wall), (b + wall, y - 1.6 * wall), (b + wall, y + h), (b, y + h), (b, y), (a, y), (a, y + h), (a - wall, y + h)],
              fill="#EEF2F6", color=EDGE, width=0.8)
    c.polygon([(a, y), (b, y), (b, y + fill), (a, y + fill)], fill=colour, color=None)
    c.segment((a, y + fill), (b, y + fill), color=EDGE, width=0.6)


def above(c, x, y, r, colour, ring=0.09):
    """A glass from above."""
    c.circle((x, y), r + ring, fill="#EEF2F6", color=EDGE, width=0.8)
    c.circle((x, y), r, fill=colour, color=EDGE, width=0.5)


def cell(c, x0, y0, w, h, colour, level=0.82):
    """A cuvette from the side with its lower left corner at (x0, y0)."""
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill="#F4F7FA", color=EDGE, width=1.0)
    c.polygon([(x0 + 0.05, y0 + 0.05), (x0 + w - 0.05, y0 + 0.05), (x0 + w - 0.05, y0 + level * h), (x0 + 0.05, y0 + level * h)], fill=colour, color=None)


def beam(c, x0, x1, y, high0, high1=None, colour="#F2B705"):
    """A beam of light from left to right. Its height at each end shows how much light there is."""
    high1 = high0 if high1 is None else high1
    c.polygon([(x0, y - high0 / 2), (x1, y - high1 / 2), (x1, y + high1 / 2), (x0, y + high0 / 2)], fill=tint(colour, 0.35), color=None)


def wave(nm):
    """A colour near to the one of a wavelength in nanometres, dark at both ends of what an eye sees."""
    stops = ((380, (0.20, 0, 0.30)), (420, (0.32, 0.05, 0.85)), (450, (0.10, 0.12, 1.0)), (490, (0, 0.65, 0.90)), (510, (0, 0.75, 0.25)),
             (550, (0.35, 0.80, 0)), (580, (0.95, 0.80, 0)), (600, (1.0, 0.45, 0)), (640, (0.95, 0.05, 0)), (700, (0.45, 0, 0)), (760, (0.14, 0, 0)))
    nm = min(max(nm, 380), 760)
    for (a, p), (b, q) in zip(stops, stops[1:], strict=False):
        if a <= nm <= b:
            k = (nm - a) / (b - a)
            return "#" + "".join(f"{round(255 * (u + k * (v - u))):02X}" for u, v in zip(p, q, strict=True))
    raise ValueError(nm)


def rainbow(c, f, y0, y1, a, b, step=5):
    """A band of the colours of the wavelengths from a to b under a graph."""
    for nm in range(int(a), int(b), step):
        p, q = f(nm, 0)[0], f(min(nm + step, b), 0)[0]
        c.polygon([(p, y0), (q + 0.01, y0), (q + 0.01, y1), (p, y1)], fill=wave(nm + step / 2), color=None)


def methylene_blue():
    """Wavelengths in nm and coefficients in L/(mol cm), from data/A1/methylene-blue."""
    with open("data/A1/methylene-blue/extract/coefficients.csv") as t:
        rows = [(float(r["wavelength_nm"]), float(r["epsilon_L_per_mol_cm"])) for r in csv.DictReader(t)]
    return np.array(rows).T


NM, EPS = methylene_blue()


def eps(nm):
    """The coefficient of methylene blue, with straight lines between the points."""
    return np.interp(nm, NM, EPS)


def through_band(middle, wide, true):
    """What an instrument reads with a band `wide` nm wide, with light of equal strength in it, when the absorbance at the
    middle of the band is `true`."""
    nm = np.linspace(middle - wide / 2, middle + wide / 2, 401)
    light = 10 ** (-np.outer(np.atleast_1d(true), eps(nm) / eps(middle)))
    mean = (light[:, 1:] + light[:, :-1]).sum(axis=1) / 2 / (len(nm) - 1)
    return -np.log10(mean)


def stray(true, s):
    """What an instrument with the share s of stray light reads."""
    return -np.log10((1 - s) * 10 ** (-np.asarray(true, float)) + s)


def price(a, dt=0.005):
    """The relative error of the concentration in percent, for a light that is wrong by dt."""
    return 100 * dt / (math.log(10) * a * 10 ** (-a))


def share_acid(c, ka=1.0e-5):
    """The share of the form HA in a solution with c mol/L of the acid in pure water."""
    x = (-ka + math.sqrt(ka * ka + 4 * ka * c)) / 2
    return 1 - x / c


def hump(nm, top, wide):
    """A band with the shape of a bell, 1 at its top and 1/2 at top +- wide."""
    return 2.0 ** (-(((np.asarray(nm, float) - top) / wide) ** 2))


def halves(c, x, y, r, left, right, line=False):
    """The round field of a colorimeter: the left half in one colour, the right half in the other."""
    for a, b, colour in ((90, 270, left), (-90, 90, right)):
        pts = [(x + r * math.cos(math.radians(a + (b - a) * k / 40)), y + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)]
        c.polygon(pts, fill=colour, color=None)
    c.circle((x, y), r, color=EDGE, width=0.9)
    if line:
        c.segment((x, y - r), (x, y + r), color=EDGE, width=0.6)


def yaxis(c, words, y, x=0.15):
    c.text((x, y), STRUT + words, pos="right", color="mutedtext")


__all__ = ["ANALYTE", "BLUE", "BLUE_INK", "BRILLIANT", "EDGE", "EPS", "GREY", "NM", "PRODUCT", "STRUT", "TARTRAZINE", "TEA", "TITRANT", "W", "WRONG",
           "YELLOW_INK", "above", "beam", "cell", "eps", "glass", "halves", "hump", "methylene_blue", "page", "price", "rainbow", "seen", "share_acid", "srgb",
           "stray", "through_band", "tint", "wave", "yaxis"]
