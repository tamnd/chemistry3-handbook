"""Shared by the figures of E1, Chapter 4: light of three kinds, a film of cream, and skin with its hills.

UVB is crimson, UVA is violet and blue light is blue, and each has its name beside it. Cream is a pale yellow with an
amber edge. Skin is a pale brown. Lengths are centimetres on the page.
"""

import math

from _e1 import page, polar, tint
from _e1_05 import lines, quad, say
from _e1_11 import cross, photon, rgb, tick
from _e1_12 import person, rod

from chb.figlib import BACK, FILL, MAIN

UVC, UVB, UVA, VIS = "#475569", "#BE123C", "#6D28D9", "#1D4ED8"
CREAM, CREAMFILL, SKIN, SKINLINE = "#B45309", "#FBE7B5", "#EFCDB2", "#9A6A4B"
GREY, TEAL, AMBER, GREEN, BLUE = "#6B7280", "#0F6868", "#B45309", "#15803D", "#1D4ED8"
SUN, SUNLINE = "#FCD34D", "#B45309"
AVO, OCR, OMC = "#6D28D9", "#0F766E", "#C2410C"                 # avobenzone, octocrylene, octinoxate
ENERGY = 119626.6                                               # kJ/mol nm: N_A h c, for one mole of photons


def energy(wave):
    """The energy of one mole of photons in kJ/mol, for a wavelength in nm."""
    return ENERGY / wave


def redness(w):
    """How strongly light of the wavelength w (nm) reddens skin, with 1 for the strongest (Federal Register 76, 35620)."""
    return 1.0 if w <= 298 else 10 ** (0.094 * (298 - w)) if w <= 328 else 10 ** (0.015 * (140 - w))


def height_of_sun(hour, lat=45.0, dec=23.44):
    """The sine of the height of the sun, at the hour of sun time, for a latitude and a day (dec 23.44: 21 June)."""
    a, b = math.radians(lat), math.radians(dec)
    return math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(math.radians(15 * (hour - 12)))


def index(hour, ozone=300.0, **kw):
    """The UV index under a clear sky by the formula of Madronich 2007."""
    return 12.5 * max(height_of_sun(hour, **kw), 0.0) ** 2.42 * (ozone / 300) ** -1.23


def dose(a, b, n=400):
    """The sum of the index over the hours from a to b."""
    return sum(index(a + (b - a) * (k + 0.5) / n) for k in range(n)) * (b - a) / n


def number(label, parts):
    """The number of a film that is not even. parts are (share of the skin, thickness against the right one)."""
    return 1 / sum(s * label ** -t for s, t in parts)


def sun(c, p, r=0.4, rays=12):
    for k in range(rays):
        a = 360 * k / rays
        c.segment(polar(p, a, 1.25 * r), polar(p, a, 1.65 * r), color=SUNLINE, width=1.1)
    c.circle(p, r, color=SUNLINE, width=1.0, fill=SUN)


def hills(x0, x1, y, high=0.35, wave=1.6, n=120):
    """The points of the surface of skin from x0 to x1: hills with narrow valleys between them."""
    out = []
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        s = abs(math.cos(math.pi * (x - x0) / wave))
        out.append((x, y + high * (1 - (1 - s) ** 1.0 * 1.0) ** 0.45))
    return out


def ground(c, top, floor, fill=SKIN):
    """Skin under the points `top`, down to the height floor."""
    c.path([(top[0][0], floor), *top, (top[-1][0], floor)], closed=True, color=None, fill=fill, layer=BACK)
    c.path(top, color=SKINLINE, width=1.1)


def film(c, x0, x1, y0, y1, fill=CREAMFILL):
    """An even film of cream on a flat floor."""
    quad(c, x0, y0, x1, y1, fill=fill, colour=CREAM, width=0.8)


def covered(c, o, s, cloth="#1D4ED8", legs="#475569"):
    """A person with a shirt with long sleeves and with long trousers: only the head, the hands and the feet are bare."""
    person(c, o, s)

    def t(pts):
        return [(o[0] + s * x, o[1] + s * y) for x, y in pts]
    for m in (1, -1):
        c.path(t(rod((m * 0.45, 3.3), 270 + m * 2, 2.72, 0.42)), closed=True, color="muted", width=0.7, fill=tint(legs, 0.6), layer=FILL)
        c.path(t(rod((m * 1.0, 5.78), 270 + m * 11, 2.35, 0.3)), closed=True, color="muted", width=0.7, fill=tint(cloth, 0.75), layer=FILL)
    c.path(t([(-0.95, 6.08), (-0.35, 6.08), (0, 5.8), (0.35, 6.08), (0.95, 6.08), (1.2, 5.75), (0.95, 4.7), (1.02, 2.75), (-1.02, 2.75), (-0.95, 4.7), (-1.2, 5.75)]),
           closed=True, color="muted", width=0.7, fill=tint(cloth, 0.75), layer=FILL)


def spoon(c, p, s=0.5, fill=CREAMFILL):
    """A teaspoon from above, with cream in it; its bowl at p, its handle to the right."""
    bowl = [(p[0] + 0.72 * s * math.cos(t), p[1] + 0.46 * s * math.sin(t)) for t in (2 * math.pi * k / 40 for k in range(40))]
    c.path([(p[0] + 0.68 * s, p[1]), (p[0] + 2.1 * s, p[1])], color=GREY, width=2.0)
    c.path(bowl, closed=True, color=GREY, width=1.0, fill=fill, layer=MAIN)


__all__ = ["AMBER", "AVO", "BACK", "BLUE", "CREAM", "CREAMFILL", "ENERGY", "FILL", "GREEN", "GREY", "OCR", "OMC", "SKIN", "SKINLINE", "SUN", "SUNLINE", "TEAL", "UVA", "UVB",
           "UVC", "VIS", "covered", "cross", "dose", "energy", "film", "ground", "height_of_sun", "hills", "index", "lines", "number", "page", "photon", "polar", "quad", "redness",
           "rgb", "say", "spoon", "sun", "tick", "tint"]
