"""Shared by the figures of A3, Chapter 4: the directions behind a grating, the box of cardboard with its scale, a line as
a picture of the slit, a band through a slit, stray light, and the colour of a wavelength on paper.

Each computed curve asserts the numbers that the text prints. Light has its own colour here, because colour is the subject.
"""

import itertools
import math
import pathlib

import numpy as np
from _a3 import (
    ANALYTE,
    BLANK,
    DISTURB,
    GREY,
    PART,
    RIGHT,
    STRUT,
    WRONG,
    cross,
    five,
    hatch,
    hook,
    model,
    page,
    tint,
)
from _a3_numbers import MERCURY, per_mm, place, wavelength
from _a3_plot import FINE, INK, Plot, card, rect, words
from chb.figlib import BACK, FILL, FULL, figure

ROOT = pathlib.Path(__file__).resolve().parents[2]
NARROW = 4.77                             # nine tenths of the page, for width=0.9
LAMP = "#FEF9C3"                          # the white light of a covered lamp, on white paper
CARD, INSIDE = "#A98B62", "#1F2937"       # cardboard, and the dark inside of the box

STOPS = ((380, (0.45, 0, 0.75)), (440, (0.2, 0.1, 0.95)), (490, (0, 0.55, 0.8)), (530, (0, 0.62, 0.15)), (580, (0.8, 0.72, 0)),
         (610, (0.92, 0.42, 0)), (645, (0.82, 0.05, 0.05)), (780, (0.55, 0, 0)))


def visible(nm):
    """About the colour of a wavelength, darkened so that it can be seen on white paper."""
    for (a, first), (b, last) in itertools.pairwise(STOPS):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(255 * (p + t * (q - p))):02X}" for p, q in zip(first, last, strict=True))
    raise ValueError(f"{nm} nm has no colour")


def angle(nm, order=1, spacing=2000.0):
    """The direction of a wavelength in degrees, for light that falls straight on the grating."""
    return math.degrees(math.asin(order * nm / spacing))


def way(p, degrees, r):
    """The point at the distance r from p in this direction."""
    return p[0] + r * math.cos(math.radians(degrees)), p[1] + r * math.sin(math.radians(degrees))


def rainbow(c, x0, x1, y0, y1, a, b, nm=None, strips=60, share=None, layer=FILL):
    """Colours from a to b nm between x0 and x1. nm gives the wavelength at a place from 0 to 1, and share how bright it is
    from 0 to 1. The ground is black, so that a dark place is dark."""
    w = (x1 - x0) / strips
    for k in range(strips):
        t = (k + 0.5) / strips
        v = nm(t) if nm else a + t * (b - a)
        s = 1.0 if share is None else share(v)
        code = visible(v)
        dim = "#" + "".join(f"{round(int(code[i:i + 2], 16) * s):02X}" for i in (1, 3, 5))
        rect(c, x0 + k * w, y0, x0 + (k + 1) * w + 0.01, y1, dim, layer=layer)


def film(c, x, y0, y1, width=3.0):
    """The film from the side: a violet line with short marks."""
    c.segment((x, y0), (x, y1), color=PART["selector"], width=width)


def camera(c, x, y, h=1.5, w=0.32):
    """A phone from its edge, with its lens towards the left."""
    c.rounded_rect(x, y - h / 2, x + w, y + h / 2, 0.08, color=PART["detector"], width=1.0, fill=tint(PART["detector"], 0.75))
    rect(c, x - 0.07, y - 0.16, x, y + 0.16, PART["detector"])


def lamp(c, x, y, r=0.32):
    """A room lamp, and its paper stands beside it as a separate thing."""
    c.circle((x, y), r, fill=LAMP, color=PART["source"], width=1.2)
    for k in range(8):
        a = way((x, y), 45 * k, r + 0.07)
        c.segment(a, way((x, y), 45 * k, r + 0.2), color=PART["source"], width=0.9)


def line_of(slit, nm, at, spacing=2000.0, length=300.0):
    """The light in one step at the wavelengths nm, for one line at the place at: a picture of the slit, with straight sides."""
    w = slit * per_mm(at, length, spacing)
    return np.where(np.abs(np.asarray(nm, float) - at) < w / 2, 1.0, 0.0)


def box_line(lines, slit, at):
    """The corners of the sum of equal lines through one slit, as x and y without slanting sides. at is the place for the scale."""
    w = slit * per_mm(at)
    edges = sorted({v + s * w / 2 for v in lines for s in (-1, 1)})
    xs, ys = [edges[0]], [0.0]
    for a, b in itertools.pairwise(edges):
        h = sum(1.0 for v in lines if abs((a + b) / 2 - v) < w / 2)
        xs += [a, b]
        ys += [h, h]
    return [*xs, edges[-1]], [*ys, 0.0]


def shown(true, share):
    """The absorbance that an instrument with this share of stray light shows."""
    return -np.log10((1 - share) * 10 ** -np.asarray(true, float) + share)


def band(nm, middle, width, top=1.0):
    """A band with this width at half of its height."""
    return top * np.exp(-4 * math.log(2) * ((np.asarray(nm, float) - middle) / width) ** 2)


def through(nm, middle, width, bandwidth, top=1.0, n=801):
    """The absorbance of a band through a slit whose light is a triangle with this width at half of its height."""
    x = np.linspace(-bandwidth, bandwidth, n)
    w = 1 - np.abs(x) / bandwidth
    return np.array([-math.log10(float((w * 10 ** -band(v + x, middle, width, top)).sum() / w.sum())) for v in np.atleast_1d(nm)])


assert [round(angle(450, m), 1) for m in (1, 2, 3, 4)] == [13.0, 26.7, 42.5, 64.2]
assert [round(angle(650, m), 1) for m in (1, 2, 3)] == [19.0, 40.5, 77.2]
assert [round(float(through(500, 500, 20, w)[0]), 3) for w in (1, 5, 20)] == [0.999, 0.971, 0.614]
assert [round(float(shown(a, 0.01)), 3) for a in (0.5, 1, 1.5, 2)] == [0.491, 0.963, 1.384, 1.701]

__all__ = [
    "ANALYTE",
    "BACK",
    "BLANK",
    "CARD",
    "DISTURB",
    "FILL",
    "FINE",
    "FULL",
    "GREY",
    "INK",
    "INSIDE",
    "LAMP",
    "MERCURY",
    "NARROW",
    "PART",
    "RIGHT",
    "ROOT",
    "STRUT",
    "WRONG",
    "Plot",
    "angle",
    "band",
    "box_line",
    "camera",
    "card",
    "cross",
    "figure",
    "film",
    "five",
    "hatch",
    "hook",
    "lamp",
    "line_of",
    "math",
    "model",
    "np",
    "page",
    "per_mm",
    "place",
    "rainbow",
    "rect",
    "shown",
    "through",
    "tint",
    "visible",
    "wavelength",
    "way",
    "words",
]
