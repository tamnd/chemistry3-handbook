"""Shared by the figures of P5, Chapter 4: the two constants of hydrogen chloride and of carbon monoxide from their first two
lines, the rungs and the lines that follow, the curve of Morse, and two plain axes.

Run the file by itself: it compares the constants and the lines with the numbers of the text.
"""

import csv
import math
from pathlib import Path

from _p5 import (
    GREY,
    JUMP,
    LOST,
    RIGHT,
    SHAKE,
    STRUT,
    TURN,
    WRONG,
    atom,
    page,
    says,
    tint,
    visible,
)
from _p5_02 import say
from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                      # the width of the page in centimetres
SPRING = 130.2791                    # the wavenumber of 1 N/m and 1 u
KJ = 0.011962657                     # kJ/mol for 1/cm
MASS = {"HCl": 0.97959, "CO": 6.85621}
REST = {"HCl": 127.46, "CO": 112.83}       # the length at the lowest point, pm
ROOT = Path(__file__).resolve().parents[2]


def places(name):
    """The four lines of a gas for one to four steps from the lowest rung, from data/P5/overtones."""
    with open(ROOT / "data" / "P5" / "overtones" / "extract" / "overtones.csv", encoding="utf-8") as f:
        return [float(r["origin_cm"]) for r in csv.DictReader(f) if r["kind"] == "dipole" and r["molecule"] == name]


def areas(name):
    with open(ROOT / "data" / "P5" / "overtones" / "extract" / "overtones.csv", encoding="utf-8") as f:
        return [float(r["area_cm"]) for r in csv.DictReader(f) if r["kind"] == "dipole" and r["molecule"] == name]


def two_lines(one, two):
    """Both constants from the lines for one and for two steps."""
    x = one - two / 2
    return one + 2 * x, x


def line(w, x, n):
    """The line for n steps from the lowest rung."""
    return n * w - n * (n + 1) * x


def rung(w, x, v):
    """The height of a rung above the bottom of the valley."""
    return w * (v + 0.5) - x * (v + 0.5) ** 2


class Valley:
    """The curve of Morse from two constants (1/cm), a reduced mass (u) and a length (pm). Heights are in 1/cm."""

    def __init__(self, w, x, mass, rest):
        self.w, self.x, self.mass, self.rest = w, x, mass, rest
        self.depth = w * w / (4 * x)
        self.stiff = mass * (w / SPRING) ** 2
        self.a = math.sqrt(self.stiff / (2 * self.depth * 1.986445857e-23)) * 1e-12     # in 1/pm

    def __call__(self, r):
        return self.depth * (1 - math.exp(-self.a * (r - self.rest))) ** 2

    def parabola(self, r):
        return self.depth * (self.a * (r - self.rest)) ** 2

    def walls(self, height):
        """The two lengths at which the curve has this height."""
        s = math.sqrt(height / self.depth)
        return self.rest - math.log(1 + s) / self.a, self.rest - math.log(1 - s) / self.a

    def top(self):
        """The highest rung."""
        return math.ceil(self.w / (2 * self.x) - 1) if self.w / (2 * self.x) - 1 > 0 else 0


def valley(name):
    one, two = places(name)[:2]
    return Valley(*two_lines(one, two), MASS[name], REST[name])


def across(c, f, ticks, words="", y=None, form="{:g}", gap=0.27, size="small", line=True, left=None):
    """The lower axis of a frame with its ticks, and what it shows under its right end."""
    y = f.yr[0] if y is None else y
    if line:
        c.segment(f(f.xr[0], y), f(f.xr[1], y), width=0.9)
    for t in ticks:
        c.tick(f(t, y), (0, 1))
        say(c, *(f(t, y) - (0, gap)), form.format(t), pos="center", size=size)
    if words:
        p = f(f.xr[1], y) if left is None else f(left, y)
        say(c, p[0], p[1] - gap - 0.42, words, pos="left", color="mutedtext")


def upright(c, f, ticks, words="", form="{:g}", size="small", grid=False, lift=0.3):
    """The left axis of a frame with its ticks, and what it shows above its upper end."""
    x = f.xr[0]
    c.segment(f(x, f.yr[0]), f(x, f.yr[1]), width=0.9)
    for t in ticks:
        if grid:
            c.segment(f(x, t), f(f.xr[1], t), color="light", width=0.6, layer=BACK)
        c.tick(f(x, t), (1, 0))
        p = f(x, t)
        say(c, p[0] - 0.12, p[1], form.format(t), pos="left", size=size)
    if words:
        p = f(x, f.yr[1])
        say(c, p[0] - 0.4, p[1] + lift, words, color="mutedtext")


def check():
    h, k = valley("HCl"), valley("CO")
    assert (round(h.w, 1), round(h.x, 1), round(k.w, 1), round(k.x, 2)) == (2989.9, 52.0, 2169.8, 13.24)
    assert (round(h.stiff), round(k.stiff)) == (516, 1902)
    assert (round(h.a, 5), round(k.a, 5)) == (0.01738, 0.02321), (h.a, k.a)
    assert (round(line(h.w, h.x, 3)), round(line(h.w, h.x, 4))) == (8346, 10920)
    assert (h.top(), k.top()) == (28, 81), (h.top(), k.top())
    assert round((h.depth - rung(h.w, h.x, 0)) * KJ) == 497 and round((k.depth - rung(k.w, k.x, 0)) * KJ) in (1050, 1051)


if __name__ == "__main__":
    check()

__all__ = [
    "BACK",
    "FULL",
    "GREY",
    "JUMP",
    "KJ",
    "LOST",
    "MARK",
    "MASS",
    "REST",
    "RIGHT",
    "ROOT",
    "SHAKE",
    "SPRING",
    "STRUT",
    "TURN",
    "WRONG",
    "Frame",
    "Valley",
    "W",
    "across",
    "areas",
    "atom",
    "csv",
    "figure",
    "line",
    "math",
    "page",
    "places",
    "rung",
    "say",
    "says",
    "tint",
    "two_lines",
    "upright",
    "valley",
    "visible",
]
