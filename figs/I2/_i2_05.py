"""Shared by the figures of I2, Chapter 5: from a spectrum to the colour that is left.

    colour(10 ** -bite(500))                       # the colour on a page of white light after a band at 500 nm
    a = stone("ruby")                              # measured absorbance on the wavelengths W, with the smallest value taken away
    s = Strip(c, 1.0, 12.0)                        # wavelengths from 400 to 700 nm between two places on the page
    s.rainbow(1.0, 1.5)                            # all colours; with a transmittance the missing light is dark

The eye is the fit of Wyman, Sloan and Shirley (2013) to the table of the CIE for a field of view of 2 degrees, in steps of 2 nm. White is a
light with the same energy at every wavelength, and it is made white on the page. A colour outside what a page can show is cut at the border.
Run the file to check it.
"""

import csv
import itertools
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from _i2 import (
    AIMS,
    BETWEEN,
    DISC,
    INSIDE,
    METAL,
    RIGHT,
    WRONG,
    cross,
    hook,
    page,
    shelves,
    tint,
)
from _i2_04 import GREY, digits, formula, light, panel
from _i2_complex import HUE as LIGAND

W = np.arange(380, 781, 2.0)
DATA = Path(__file__).resolve().parents[2] / "data" / "I2"
M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
TITANIUM = 4500                                    # cm^-1: our assumption for the width of a band at half its height


def _g(m, a, b):
    return np.exp(-0.5 * ((W - m) / np.where(W < m, a, b)) ** 2)


EYE = (1.056 * _g(599.8, 37.9, 31.0) + 0.362 * _g(442.0, 16.0, 26.7) - 0.065 * _g(501.1, 20.4, 26.2),
       0.821 * _g(568.8, 46.9, 40.5) + 0.286 * _g(530.9, 16.3, 31.1),
       1.217 * _g(437.0, 11.8, 36.0) + 0.681 * _g(459.0, 26.0, 13.8))


def _linear(t):
    return M @ np.array([(e * t).sum() for e in EYE])


WHITE = _linear(np.ones_like(W))


def colour(t, dim=1.0):
    """The colour on a page of white light with the part t left at each wavelength of W."""
    s = np.clip(dim * _linear(np.asarray(t, float)) / WHITE, 0, 1)
    s = np.where(s <= 0.0031308, 12.92 * s, 1.055 * s ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * v):02X}" for v in s)


def bright(t):
    """How bright the light is for the eye, as a part of the white light."""
    return float((EYE[1] * t).sum() / EYE[1].sum())


def bite(nm, width=80.0, high=1.0):
    """Absorbance of one band on the wavelengths W: its middle in nm and its width at half the height in nm."""
    return high * np.exp(-4 * math.log(2) * ((W - nm) / width) ** 2)


def band(per_cm, width=TITANIUM, high=1.0, w=W):
    """The same with the middle and the width in cm^-1."""
    return high * np.exp(-4 * math.log(2) * ((1e7 / np.asarray(w, float) - per_cm) / width) ** 2)


@lru_cache
def raw(name):
    with open(DATA / "chromium-stones" / "extract" / "spectra.csv", encoding="utf-8") as f:
        rows = [(float(r["wavelength_nm"]), float(r["absorbance"])) for r in csv.DictReader(f) if r["stone"] == name]
    return np.array(rows).T


@lru_cache
def stone(name):
    """The measured absorbance of a slice on the wavelengths W, with the smallest value taken away (the loss at the two faces)."""
    a = np.interp(W, *raw(name))
    return a - a.min()


def top(name, a, b):
    """The wavelength in nm of the largest absorbance between a and b."""
    x, y = raw(name)
    k = (x >= a) & (x <= b)
    return float(x[k][np.argmax(y[k])])


def low(name, a, b):
    x, y = raw(name)
    k = (x >= a) & (x <= b)
    return float(x[k][np.argmin(y[k])])


@lru_cache
def solution(name):
    """Wavelengths and strength in L/(mol cm) of one of the three solutions of the circular of 1955."""
    folder = DATA / "spectra-1955" / "extract"
    with open(folder / "solutions.csv", encoding="utf-8") as f:
        row = next(r for r in csv.DictReader(f) if r["solution"] == name)
    size = float(row["mol_per_litre"]) * float(row["thickness_cm"])
    with open(folder / "absorbance.csv", encoding="utf-8") as f:
        best = {}
        for r in csv.DictReader(f):
            if r["solution"] == name:
                best[float(r["wavelength_nm"])] = float(r["absorbance"]) / size
    return np.array(sorted(best.items())).T


def moved(gap):
    """The ruby curve with its first band moved to gap (cm^-1) and the second band by 0.8 of this way, on W: between the two bands the
    scale is stretched, outside it is only moved. This is a model and no measurement."""
    one, two = 1e7 / top("ruby", 520, 620), 1e7 / top("ruby", 390, 450)
    here = (gap, two + 0.8 * (gap - one))
    v = 1e7 / W
    back = np.where(v < here[0], v - here[0] + one, np.where(v > here[1], v - here[1] + two, one + (v - here[0]) * (two - one) / (here[1] - here[0])))
    x, y = raw("ruby")
    a = np.interp(1e7 / back, x, y)
    return a - y.min()


class Strip:
    """The visible light on the page: x0 is 400 nm and x1 is 700 nm."""

    def __init__(self, c, x0, x1, a=400.0, b=700.0):
        self.c, self.x0, self.x1, self.a, self.b = c, x0, x1, a, b

    def x(self, nm):
        return self.x0 + (self.x1 - self.x0) * (nm - self.a) / (self.b - self.a)

    def rainbow(self, y0, y1, t=None, step=4.0, dark="#101418"):
        """All colours between y0 and y1. t is the part of the light that is left on W: what is missing is dark."""
        n = round((self.b - self.a) / step)
        for k in range(n):
            u, v = self.a + k * step, self.a + (k + 1) * step
            hue = light((u + v) / 2)
            if t is not None:
                hue = mix(dark, hue, float(np.interp((u + v) / 2, W, t)) ** 0.6)
            self.c.polygon([(self.x(u), y0), (self.x(v) + 0.012, y0), (self.x(v) + 0.012, y1), (self.x(u), y1)], fill=hue, color=None, width=0)

    def ticks(self, y, marks=(400, 500, 600, 700), names=True, unit="nm"):
        for v in marks:
            self.c.segment((self.x(v), y), (self.x(v), y - 0.1), width=0.9)
            if names:
                self.c.text((self.x(v), y - 0.33), str(v) + (" " + unit if v == marks[-1] and unit else ""), gap=0)

    def frame(self, y0, y1, names=True, marks=(400, 500, 600, 700), unit="nm"):
        """The axes of a small spectrum whose height goes from y0 to y1."""
        self.c.segment((self.x0, y0), (self.x1 + 0.1, y0), width=1.0)
        self.c.segment((self.x0, y0), (self.x0, y1 + 0.1), width=1.0)
        self.ticks(y0, marks, names, unit)

    def curve(self, y0, y1, a, high=1.0, color="ink", width=1.8, w=W, fill=None):
        """The absorbance a on the wavelengths w, with the value high at the height y1."""
        k = (w >= self.a) & (w <= self.b)
        pts = [(self.x(u), y0 + (y1 - y0) * float(v) / high) for u, v in zip(w[k], a[k], strict=True)]
        if fill:
            self.c.polygon([(pts[0][0], y0), *pts, (pts[-1][0], y0)], fill=fill, color=None, width=0)
        for p, q in itertools.pairwise(pts):
            self.c.segment(p, q, color=color, width=width)
        return pts


def mix(a, b, f):
    """The colour between a (f = 0) and b (f = 1)."""
    u, v = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(p + min(1.0, max(0.0, f)) * (q - p)):02X}" for p, q in zip(u, v, strict=True))


def square(c, x, y, hue, w=0.7, h=None):
    """A flat piece of colour with its middle at (x, y)."""
    h = h or w
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=hue, color=GREY, width=0.8)


def glass(c, x, y, hue, w=1.1, h=1.7, full=0.75):
    """A glass with a coloured liquid. (x, y) is the middle of its bottom."""
    a = 0.86 * w / 2
    side = lambda u: a + (w / 2 - a) * u
    c.polygon([(x - side(0), y), (x + side(0), y), (x + side(full), y + full * h), (x - side(full), y + full * h)], fill=hue, color=None, width=0)
    c.segment((x - side(1), y + h), (x - side(0), y), color=METAL, width=1.6)
    c.segment((x + side(1), y + h), (x + side(0), y), color=METAL, width=1.6)
    c.segment((x - side(0), y), (x + side(0), y), color=METAL, width=1.6)
    c.segment((x - side(full), y + full * h), (x + side(full), y + full * h), color=METAL, width=0.8)


def ray(c, p, q, hues, gap=0.13, width=2.2):
    """Light from p to q as a bundle of arrows, one for each colour."""
    n = len(hues)
    for k, hue in enumerate(hues):
        dy = gap * ((n - 1) / 2 - k)
        c.arrow((p[0], p[1] + dy), (q[0], q[1] + dy), color=hue, width=width)


def check():
    flat = colour(np.full_like(W, 0.5))
    assert colour(np.ones_like(W)) == "#FFFFFF" and flat[1:3] == flat[3:5] == flat[5:] == "BC"
    a = bite(520)
    assert np.allclose((10 ** -a) ** 2, 10 ** (-2 * a))                              # a double way through is the square
    assert abs(bright(np.ones_like(W)) - 1) < 1e-12
    r, g, b = (int(colour(10 ** -bite(500))[i:i + 2], 16) for i in (1, 3, 5))
    assert r > b > g                                                                # light without blue-green is pink to purple
    r, g, b = (int(colour(10 ** -bite(450))[i:i + 2], 16) for i in (1, 3, 5))
    assert r > 230 and g > 200 and b < 180                                          # without blue it is yellow
    for name, a, b, nm in (("ruby", 390, 450, 414), ("ruby", 520, 620, 560), ("emerald-a", 390, 480, 434), ("emerald-a", 550, 660, 605)):
        assert abs(top(name, a, b) - nm) < 1, (name, top(name, a, b))
    assert abs(low("ruby", 440, 520) - 480) < 2 and abs(low("emerald-a", 460, 560) - 510) < 2
    assert np.allclose(moved(1e7 / top("ruby", 520, 620)), stone("ruby"), atol=0.02)
    assert round(solution("cobalt")[1].max(), 2) == 4.76 and round(solution("chromate")[1].max(), -2) == 4800
    print("Chapter 5 of I2: checked")


__all__ = [
    "AIMS",
    "BETWEEN",
    "DATA",
    "DISC",
    "EYE",
    "GREY",
    "INSIDE",
    "LIGAND",
    "METAL",
    "RIGHT",
    "TITANIUM",
    "WHITE",
    "WRONG",
    "Strip",
    "W",
    "band",
    "bite",
    "bright",
    "colour",
    "cross",
    "digits",
    "formula",
    "glass",
    "hook",
    "light",
    "low",
    "mix",
    "moved",
    "page",
    "panel",
    "raw",
    "ray",
    "shelves",
    "solution",
    "square",
    "stone",
    "tint",
    "top",
]

if __name__ == "__main__":
    check()
