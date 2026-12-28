"""Shared by the figures of T2, Chapter 2: a graph with its words, the gap between two plates with its arrows, a wall, the measured
viscosities of syrup, and the formulas for the film, the pipe and the grain.

Each number is computed here from the constants of _t2_numbers.py, and an `assert` compares it with the text.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import GREY, MOMENTUM, STILL, flux, hatch, page, words
from _t2_numbers import AIR, SYRUP, WATER

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, tint
from chb.figlib import physics as ph

ROOT = Path(__file__).resolve().parents[2]
G = 9.81
BLUE, AMBER, GREEN, ROSE = "#1F6FB8", "#B45309", "#4D7C0F", "#9D174D"   # water, syrup, oil, and a line that is pointed at
AMBER_SOFT, BLUE_SOFT = tint(AMBER, 0.72), tint(BLUE, 0.84)


# ---------------------------------------------------------------------------------------------- a graph
def graph(c, where, xr, yr, xt, yt, xname="", yname="", over=0.18, low=0.78, high=0.42, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = ph.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def ten(p):
    """The number of a tick on an axis that goes in powers of ten."""
    return {0: "1", 1: "10", 2: "100", 3: "1000", -1: "0.1", -2: "0.01"}.get(p, f"$10^{{{p}}}$")


def rect(c, x0, y0, x1, y1, colour="ink", fill=None, k=0.85, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(fill, k) if fill else None, color=colour, width=width, layer=layer)


def dot(c, x, y, r=0.09, colour="ink", hollow=False):
    c.circle((x, y), r, fill="white" if hollow else colour, color=colour, width=1.1 if hollow else 0.6, layer=MARK)


def person(c, x, y, h=0.8, colour="ink"):
    """Somebody who stands; (x, y) is the place of the feet and h the height."""
    kw = {"color": colour, "width": 1.3}
    c.circle((x, y + 0.88 * h), 0.12 * h, fill=colour, layer=MARK, **kw)
    c.segment((x, y + 0.76 * h), (x, y + 0.40 * h), **kw)
    for s in (1, -1):
        c.segment((x, y + 0.40 * h), (x + s * 0.16 * h, y), **kw)
        c.segment((x, y + 0.68 * h), (x + s * 0.20 * h, y + 0.45 * h), **kw)


# ---------------------------------------------------------------------------------------------- a gap with its speeds
def gap(c, x, y, w, h, speed, scale=1.0, n=5, start=0.18, liquid=AMBER, low=True, high=True, plate=0.32, colour="ink"):
    """A liquid between two plates. `speed` gives the speed at the height from 0 to 1, and `scale` turns it into cm on the page. The
    arrows of the speed start on one upright line, and the curve joins their heads."""
    rect(c, x, y, x + w, y + h, colour=None, fill=liquid, k=0.86, width=0, layer=BACK)
    if low:
        hatch(c, x, y - plate, x + w, y)
    if high:
        hatch(c, x, y + h, x + w, y + h + plate)
    u = x + start * w
    c.segment((u, y), (u, y + h), color=GREY, width=0.6, dash="dashed")
    c.path([(u + scale * speed(k / 60), y + h * k / 60) for k in range(61)], color=colour, width=1.6)
    for k in range(1, n + 1):
        s = k / (n + 1)
        if abs(scale * speed(s)) > 0.18:
            c.arrow((u, y + h * s), (u + scale * speed(s), y + h * s), color=colour, width=0.8)
    return u


# ---------------------------------------------------------------------------------------------- measured numbers
SYRUP_T = (0, 5, 10, 15, 20, 25, 30, 35, 40)                        # °C, NBS Circular 440, mPa s
SYRUP_60 = (237.4, 160.2, 111.7, 80.09, 58.93, 44.36, 34.07, 26.65, 21.19)
SYRUP_50 = (45.05, 33.41, 25.39, 19.67, 15.54, 12.49, 10.18, 8.416, 7.040)


def water_table():
    """(°C, mPa s) from 0 to 100 °C, from data/T2/water-viscosity."""
    with open(ROOT / "data/T2/water-viscosity/extract/water.csv", encoding="utf-8") as f:
        return [(float(r["t_C"]), float(r["viscosity_mPa_s"])) for r in csv.DictReader(f)]


# ---------------------------------------------------------------------------------------------- film, pipe and grain
def drain(z, t, of=SYRUP):
    """The thickness in m of a film that drains, at the depth z in m after t seconds."""
    return math.sqrt(of["eta"] * z / of["rho"] / G / t)


def face(d, of=SYRUP):
    """The speed in m/s at the free face of a film."""
    return of["rho"] * G * d * d / 2 / of["eta"]


def sink(d, rho_p, rho, eta):
    """The settling velocity in m/s by the law of Stokes. It is negative for a ball that rises."""
    return (rho_p - rho) * G * d * d / 18 / eta


def schiller(re):
    return 1 + 0.15 * re**0.687


assert [round(2e6 / 3 * drain(0.10, t)) for t in (30, 60, 120, 240, 480)] == [83, 59, 41, 29, 21]
assert round(2e6 / 3 * drain(0.10, 60, WATER)) == 9 and round(face(1e-3), 3) == 0.108
assert round(1000 * sink(5e-5, 2650, 998, 1e-3), 1) == 2.3 and round(1000 * sink(1e-5, 998, 1.2, 1.82e-5), 1) == 3.0
assert round(-8.64e6 * sink(3e-6, 920, 1030, 1.5e-3), 1) == 3.1
assert [round(schiller(r), 2) for r in (0.1, 1, 100)] == [1.03, 1.15, 4.55]

__all__ = ["AIR", "AMBER", "AMBER_SOFT", "BACK", "BLUE", "BLUE_SOFT", "FILL", "FULL", "G", "GREEN", "GREY", "MAIN", "MARK", "MOMENTUM", "ROSE", "STILL",
           "SYRUP", "SYRUP_50", "SYRUP_60", "SYRUP_T", "WATER", "dot", "drain", "face", "flux", "gap", "graph", "hatch", "math", "page",
           "person", "random", "rect", "schiller", "sink", "ten", "tint", "water_table", "words"]
