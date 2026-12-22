"""Shared by the figures of S13, Chapter 12: the half-lives, runs of chance, balls that decay, isotope signs and the times on a scale.

HALF has the half-lives from the Live Chart of Nuclides of the IAEA, read as single values on 2026-12-22 and 2026-12-23.
Each run of chance comes from a program with a fixed start number, so that the picture is the same each time, and the caption says that
a program made it.
"""

import math
import random

from chb.figlib import tint

from _s13 import ELECTRON, NEUTRON, PROTON, neutron, nucleus, proton

MIN, HOUR, DAY = 60.0, 3600.0, 86400.0
YEAR = 365.2422 * DAY
HALF = {                                # seconds
    "Og-294": 0.58e-3, "Lv-290": 8.3e-3, "Fl-286": 0.166, "Cn-282": 0.96e-3, "Rn-220": 55.6, "Fr-223": 22.00 * MIN, "F-18": 109.77 * MIN,
    "Rn-222": 3.8235 * DAY, "I-131": 8.0252 * DAY, "Po-210": 138.376 * DAY, "H-3": 12.32 * YEAR, "Ac-227": 21.772 * YEAR,
    "Cs-137": 30.08 * YEAR, "Ra-226": 1600 * YEAR, "C-14": 5700 * YEAR, "K-40": 1.248e9 * YEAR, "U-235": 7.04e8 * YEAR,
    "U-238": 4.468e9 * YEAR, "Th-232": 1.40e10 * YEAR,
}
ALPHA, BETA, GAMMA = "#B45309", ELECTRON, "#6D28D9"
LIVE, GONE = "#0D9488", "#9CA3AF"


def left(t, half):
    """The share that is left after the time t."""
    return 0.5 ** (t / half)


def run(n, times, half=1.0, seed=12):
    """One run of chance: each of n atoms gets the time of its decay. Gives, for each time, the list of the atoms still there."""
    dice = random.Random(seed)
    end = [-half * math.log2(1.0 - dice.random()) for _ in range(n)]
    return [[k for k in range(n) if end[k] > t] for t in times]


def atom(c, x, y, r=0.17, live=True):
    """An atom as one ball: full while it is there, an empty ring with a dot when it has decayed."""
    if live:
        c.circle((x, y), r, fill=LIVE, color=LIVE, width=0.6)
    else:
        c.circle((x, y), r, fill="white", color=GONE, width=0.9)
        c.circle((x, y), 0.22 * r, fill=GONE, color=GONE, width=0.3)


def alpha(c, x, y, r=0.17):
    """An alpha particle: two protons and two neutrons in a tight square."""
    d = 0.97 * r
    proton(c, x - d, y + d, r)
    neutron(c, x + d, y + d, r)
    neutron(c, x - d, y - d, r)
    proton(c, x + d, y - d, r)


def ray(c, p, q, colour=GAMMA, waves=6, width=1.1, amp=0.09):
    """A gamma ray as a small wave with a tip, from p to q."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u, v = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    pts = []
    for k in range(121):
        s = k / 120
        a = amp * math.sin(2 * math.pi * waves * s) * min(1, 8 * (1 - s))
        pts.append((p[0] + s * d * u - a * v, p[1] + s * d * v + a * u))
    c.path(pts, color=colour, width=width, arrow="->")


def nuclide(symbol, a, z=None):
    """The sign of a nucleus as math: the mass number up, the proton number down when it is wanted."""
    low = "" if z is None else f"_{{{z}}}"
    return rf"{{}}^{{{a}}}{low}\mathrm{{{symbol}}}"


def frame(c, x0, y0, x1, y1, colour="muted", fill=None, width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=fill)


assert abs(left(HOUR, HALF["Fr-223"]) - 0.151) < 0.0005 and abs(left(3 * HOUR, HALF["Fr-223"]) - 0.0034) < 0.0001

__all__ = ["ALPHA", "BETA", "DAY", "ELECTRON", "GAMMA", "GONE", "HALF", "HOUR", "LIVE", "MIN", "NEUTRON", "PROTON", "YEAR", "alpha", "atom", "frame",
           "left", "neutron", "nuclide", "nucleus", "proton", "ray", "run", "tint"]
