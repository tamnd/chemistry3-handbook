"""Shared by the figures of P7, Chapter 8: the wall with its doors, the signs of the ions, the equations of Donnan, Goldman and the
constant field, the numbers of the squid, the invented course of one signal, and a table."""

import csv
import math
import os
import random

from _p7 import ANION, CATION, GREY, STRUT, WATER, tint
from _p7_01 import ROOT, names
from _p7_numbers import E_CHARGE, F, N_A, heat

from chb.figlib import BACK, MARK

K, NA, CL, H = r"$\mathrm{K^+}$", r"$\mathrm{Na^+}$", r"$\mathrm{Cl^-}$", r"$\mathrm{H^+}$"
FAT = "#A98246"                                    # the fatty wall, and the threads of a gel
GOOD, BAD = "#0F6B5C", "#B3123B"                   # right and wrong, always with a mark beside the colour


# ------------------------------------------------------------------------------------------ equations
def balance(outside, inside, celsius=37.0, sign=1):
    """The voltage in mV, inside minus outside, at which one ion with one charge stops."""
    return sign * 1000 * heat(celsius) * math.log(outside / inside)


def donnan(fixed, salt, celsius=25.0):
    """(mV, plus ions, minus ions) in a gel with the fixed charge `fixed` (mol/L, with its sign) in `salt` mol/L of a salt."""
    u = math.asinh(fixed / (2 * salt))
    return 1000 * heat(celsius) * u, salt * math.exp(-u), salt * math.exp(u)


assert [round(v, 3) for v in donnan(-0.1, 0.1)] == [-12.364, 0.162, 0.062]
assert round(donnan(-0.1, 0.01)[0], 1) == -59.4

CELL_IN, CELL_OUT = {"K": 100.0, "Na": 12.0, "Cl": 0.0}, {"K": 4.0, "Na": 145.0, "Cl": 0.0}


def goldman(ease, outside=None, inside=None, celsius=37.0):
    """The voltage in mV for the permeabilities ease = (K, Na, Cl) and the concentrations of the two sides."""
    o, i = outside or CELL_OUT, inside or CELL_IN
    k, na, cl = ease
    return 1000 * heat(celsius) * math.log((k * o["K"] + na * o["Na"] + cl * i["Cl"]) / (k * i["K"] + na * i["Na"] + cl * o["Cl"]))


assert [round(goldman((1, p, 0)), 1) for p in (0, 0.01, 1, 20)] == [-86.0, -77.8, 7.6, 57.3]


def flux(ease, inside, outside, mv, celsius=37.0):
    """The outward flux of a plus ion in a wall with a constant field, in units of the ease times 1 mmol/L."""
    u = mv / (1000 * heat(celsius))
    if abs(u) < 1e-9:
        return ease * (inside - outside)
    return ease * u * (inside - outside * math.exp(-u)) / (1 - math.exp(-u))


assert round(flux(1, 100, 4, -60), 1) == 16.6 and round(flux(0.01, 12, 145, -60), 1) == -3.6


# ------------------------------------------------------------------------------------------ the squid of 1949, concentrations in mmol/L
FIBRE, SEA = {"K": 345.0, "Na": 72.0, "Cl": 61.0}, {"K": 10.0, "Na": 455.0, "Cl": 540.0}
MADE_SEA = {"K": 10.0, "Na": 455.0, "Cl": 587.0}   # the artificial sea water of the waters A, B and C
REST, TOP, LOW = (1, 0.04, 0.45), (1, 20, 0.45), (1.8, 0, 0.45)
WARM = 21.0
assert [round(goldman(e, SEA, FIBRE, WARM)) for e in (REST, TOP, LOW)] == [-60, 38, -75]


def table(name):
    with open(os.path.join(ROOT, "data", "P7", "squid-1949", "extract", name + ".csv"), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _ramp(t, a, b):
    """0 before a, 1 after b, and a smooth way between."""
    return 0.0 if t <= a else 1.0 if t >= b else (1 - math.cos(math.pi * (t - a) / (b - a))) / 2


def eases(t):
    """(K, Na) at the time t in ms: an invented course between the ratios of the paper. The value 0 of the paper is drawn as 0.001."""
    up, down, back = _ramp(t, 0.5, 0.8), _ramp(t, 0.85, 1.9), _ramp(t, 2.0, 4.2)
    a, b, z = math.log10(0.04), math.log10(20), -3.0
    lg = a + (b - a) * up if t < 0.82 else b + (z - b) * down if t < 1.95 else z + (a - z) * back
    return 1 + 0.8 * _ramp(t, 0.9, 1.8) - 0.8 * back, 10**lg


def signal(t):
    """The voltage in mV that the equation of Goldman gives for these eases, in sea water at 21 degrees Celsius."""
    k, na = eases(t)
    return goldman((k, na, 0.45), SEA, FIBRE, WARM)


assert round(signal(0)) == -60 and round(signal(0.82)) == 38 and round(signal(1.95)) == -74

# ------------------------------------------------------------------------------------------ counting
PER_CM2 = {c: c * 1e-6 / E_CHARGE for c in (1.0, 1.5)}             # ions for one volt on one square centimetre
assert round(1.0e-6 * 0.09 / E_CHARGE / 1e11, 1) == 5.6


# ------------------------------------------------------------------------------------------ drawing
def wall(c, x0, y0, x1, y1, doors=(), gap=0.42, block=0.3, colour=FAT):
    """A wall that stands upright between two waters. doors holds the heights of the open doors; each has a grey block above and below."""
    at = y0
    for y in sorted(doors):
        c.path([(x0, at), (x1, at), (x1, y - gap / 2 - block), (x0, y - gap / 2 - block)], closed=True, color=None, fill=tint(colour, 0.45))
        for low in (y - gap / 2 - block, y + gap / 2):
            c.rounded_rect(x0 - 0.06, low, x1 + 0.06, low + block, 0.1, color=GREY, width=0.8, fill=tint(GREY, 0.55))
        at = y + gap / 2 + block
    c.path([(x0, at), (x1, at), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(colour, 0.45))


def water(c, x0, y0, x1, y1, k=0.88):
    """A piece of the solution, without a surface."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, k), layer=BACK)


def _sign(c, x, y, r, plus, pen):
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=pen, width=0.9, layer=MARK)
    if plus:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=pen, width=0.9, layer=MARK)


def potassium(c, x, y, r=0.16):
    """A filled red disc with a plus."""
    c.circle((x, y), r, color=CATION, width=0.8, fill=CATION, layer=MARK)
    _sign(c, x, y, r, True, "white")


def sodium(c, x, y, r=0.16):
    """A light ring with a plus, so that it differs from potassium in grey too."""
    c.circle((x, y), r, color=CATION, width=1.1, fill="white", layer=MARK)
    _sign(c, x, y, r, True, CATION)


def chloride(c, x, y, r=0.16):
    """A filled blue disc with a minus."""
    c.circle((x, y), r, color=ANION, width=0.8, fill=ANION, layer=MARK)
    _sign(c, x, y, r, False, "white")


def fixed(c, x, y, r=0.16, plus=False):
    """A charge that cannot leave: a square."""
    ink = CATION if plus else ANION
    c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color=ink, width=1.1, fill="white", layer=MARK)
    _sign(c, x, y, r, plus, ink)


def places(n, x0, y0, x1, y1, gap, seed, taken=()):
    """n places in a box, none nearer than gap to another one or to a place in taken. The same seed gives the same places."""
    rng, out = random.Random(seed), []
    for _ in range(200000):
        if len(out) == n:
            return out
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= gap for q in (*out, *taken)):
            out.append(p)
    raise ValueError("no room for so many ions")


def thread(c, pts, width=1.6):
    """A thread of a gel through the points."""
    c.path(pts, color=FAT, width=width, smooth=True, layer=BACK)


def tick(c, x, y, s=0.16, colour=GOOD):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + 1.1 * s, y + s)], color=colour, width=1.8)


def cross(c, x, y, s=0.15, colour=BAD):
    c.segment((x - s, y - s), (x + s, y + s), color=colour, width=1.8)
    c.segment((x - s, y + s), (x + s, y - s), color=colour, width=1.8)


def grid(c, x, y, widths, rows, h=0.72, head=True, left=1):
    """A table drawn from its upper left corner (x, y): widths are those of the columns, rows are lists of words. The first `left` columns
    stand at their left ends, the others in the middle. An empty string is a free place for the reader."""
    right, low = x + sum(widths), y - h * len(rows)
    for k in range(len(rows) + 1):
        strong = k in (0, len(rows)) or (head and k == 1)
        c.segment((x, y - h * k), (right, y - h * k), color="ink" if strong else "light", width=0.9 if strong else 0.5)
    for k, row in enumerate(rows):
        at = x
        for m, (w, words) in enumerate(zip(widths, row, strict=True)):
            if words:
                p = (at + (0.12 if m < left else w / 2), y - h * (k + 0.5))
                c.text(p, STRUT + (r"\textbf{" + words + "}" if head and k == 0 else words), pos="right" if m < left else "center", gap=0)
            at += w
    return low


__all__ = ["BACK", "BAD", "CELL_IN", "CELL_OUT", "CL", "E_CHARGE", "F", "FAT", "FIBRE", "GOOD", "H", "K", "LOW", "MADE_SEA", "MARK", "NA", "N_A",
           "PER_CM2", "REST", "SEA", "TOP", "WARM", "balance", "chloride", "cross", "donnan", "eases", "fixed", "flux", "goldman", "grid", "heat",
           "names", "places", "potassium", "signal", "sodium", "table", "thread", "tick", "wall", "water"]
