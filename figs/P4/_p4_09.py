"""Shared by the figures of P4, Chapter 9: the opening of N2O5 against the pressure, the law of Lindemann, hot molecules, springs.

A cool molecule is blue and a hot one is red. The partner M is grey, and what forms is brown. The recommended curve is green, and the
law of Lindemann is a thin purple line. The numbers of the text are checked here and in the programs with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint
from _p4_01 import card, dots, frame, lines, rings
from _p4_05 import N2O5, area, bar, text

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
COOL, HOT, M, CURVE, SIMPLE, INK = USED, BACK, "#64748B", FORWARD, HIDDEN, "#334155"
R, KB, NA = 8.314462618, 1.380649e-23, 6.02214076e23
SMALL, ROOM = "footnotesize", 298.15
KBAR = r"k/k_\infty"


# ------------------------------------------------------------------------------------------------ the opening of N2O5 in nitrogen
def limits(t):
    """k0 in L/(mol s) and k_infinity in 1/s at the temperature t in K: the parameters of atkinson2004, page 1591."""
    return 1.3e-3 * (t / 300) ** -3.5 * math.exp(-11000 / t) * NA / 1000, 9.7e14 * (t / 300) ** 0.1 * math.exp(-11080 / t)


def amount(p, t=ROOM):
    """The amount per volume in mol/L at the pressure p in Pa."""
    return p / R / t / 1000


def broad(x, fc=0.35):
    """The factor of the recommended curve."""
    n = 0.75 - 1.27 * math.log10(fc)
    return 10 ** (math.log10(fc) / (1 + (math.log10(x) / n) ** 2))


def simple(x):
    """The share of the limit by the law of Lindemann."""
    return x / (1 + x)


def real(x, fc=0.35):
    """The share of the limit by the recommended form."""
    return simple(x) * broad(x, fc)


def ratio(p, t=ROOM):
    k0, k = limits(t)
    return k0 * amount(p, t) / k


K0, KINF = limits(ROOM)
CENTRE = KINF / K0 * R * ROOM * 1000                       # Pa
assert (f"{K0:.1f}", f"{KINF:.4f}", round(CENTRE)) == ("75.9", "0.0703", 2297)
assert [round(real(ratio(p)), 3) for p in (101325, 3e4, 1e4, 3e3, 1e3, 300, 100)] == [0.646, 0.502, 0.347, 0.200, 0.114, 0.056, 0.025]
assert [round(simple(ratio(p)), 3) for p in (101325, 3e4, 1e4, 3e3, 1e3, 300, 100)] == [0.978, 0.929, 0.813, 0.566, 0.303, 0.116, 0.042]


def halfway(share, f=real, lo=1e-2, hi=1e10):
    """The pressure (Pa) at 25 °C at which the function f of x has the value share."""
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(ratio(mid)) < share else (lo, mid)
    return lo


def order(p, t=ROOM, f=real):
    """The order of the opening at the pressure p, counted with all partners."""
    a, b = ratio(p, t) * 0.999, ratio(p, t) * 1.001
    return 1 + math.log(f(b) / f(a)) / math.log(b / a)


assert [round(order(p), 2) for p in (1e5, 1e4, 1e3, 100, 10)] == [1.16, 1.40, 1.54, 1.79, 1.93]


def air(km):
    """Temperature (K) and pressure (Pa) of the standard atmosphere at the height km, from 0 to 47 km."""
    base, t, p, g = 0.0, 288.15, 101325.0, 9.80665 * 0.0289644 / R
    for top, slope in ((11, -6.5), (20, 0.0), (32, 1.0), (47, 2.8)):
        d = min(km, top) - base
        now = t + slope * d
        p *= math.exp(-g * d * 1e3 / t) if slope == 0 else (now / t) ** (-g / (slope * 1e-3))
        t = now
        if km <= top:
            return t, p
        base = top
    raise ValueError(km)


assert [(round(t, 2), float(f"{p:.3g}")) for t, p in map(air, (0, 12, 30, 40))] == [(288.15, 101000.0), (216.65, 19300.0), (226.65, 1170.0), (251.05, 278.0)]


def opening(p, t=ROOM):
    """The constant (1/s) of the opening at the pressure p in Pa and the temperature t in K."""
    return limits(t)[1] * real(ratio(p, t))


def powers(a, b, step=1):
    """Ticks at powers of ten for an axis that counts log10, and their labels."""
    t = list(range(a, b + 1, step))
    return t, ["1" if i == 0 else f"10^{{{i}}}" for i in t]


def runs():
    """The six runs of 1921 of the text: temperature in °C, start pressure in kPa, constant in 1/s."""
    return ((65, 4.3, 5.75e-3), (65, 42.6, 4.83e-3), (65, 92.8, 4.88e-3), (45, 12.6, 4.88e-4), (45, 45.4, 5.15e-4), (45, 46.4, 4.90e-4))


# ------------------------------------------------------------------------------------------------ signs
def blob(c, x, y, r=0.24, hot=False, words="", k=0.55, turn=20.0):
    """A molecule of two parts with a spring between them: blue and still, or red with marks around it."""
    col = HOT if hot else COOL
    a = math.radians(turn)
    u, v = math.cos(a), math.sin(a)
    d = 1.08 * r if hot else 0.86 * r
    if hot:
        for i in range(8):
            b = a + math.pi * (i + 0.5) / 4
            p, q = 2.0 * r + 0.25 * r * abs(math.cos(b - a)), 2.45 * r + 0.25 * r * abs(math.cos(b - a))
            c.segment((x + p * math.cos(b), y + p * math.sin(b)), (x + q * math.cos(b), y + q * math.sin(b)), color=col, width=1.0)
    c.segment((x - d * u, y - d * v), (x + d * u, y + d * v), color=col, width=1.6)
    for s in (-1, 1):
        c.circle((x + s * d * u, y + s * d * v), 0.72 * r, n=50, color=col, fill=tint(col, k), width=1.0)
    if words:
        c.text((x, y), words, pos="center")


def halves(c, x, y, r=0.24, gap=0.75, turn=20.0):
    """The two products that fly away from each other."""
    a = math.radians(turn)
    u, v = math.cos(a), math.sin(a)
    for s in (-1, 1):
        p = (x + s * gap * u, y + s * gap * v)
        c.circle(p, 0.72 * r, n=50, color=FORMED, fill=tint(FORMED, 0.55), width=1.0)
        q = (p[0] + s * 0.85 * r * u, p[1] + s * 0.85 * r * v)
        c.arrow(q, (q[0] + s * 1.7 * r * u, q[1] + s * 1.7 * r * v), color=FORMED, width=1.3)


def partner(c, x, y, r=0.2, words="M", go=None, width=1.2, color=M):
    """A partner M, with an arrow of its flight go = (dx, dy), which starts at its edge."""
    c.circle((x, y), r, n=50, color=color, fill=tint(color, 0.7), width=0.9)
    if words:
        c.text((x, y), words, pos="center", size=SMALL)
    if go:
        n = math.hypot(*go)
        p = (x + 1.25 * r * go[0] / n, y + 1.25 * r * go[1] / n)
        c.arrow(p, (p[0] + go[0], p[1] + go[1]), color=color, width=width)


def boxed(c, x0, y0, x1, y1, *words, color=INK, k=0.92, step=0.42, size=SMALL):
    """Words on a card, in the middle of it."""
    card(c, x0, y0, x1, y1, color=color, fill=tint(color, k))
    y = (y0 + y1) / 2 + (len(words) - 1) * step / 2
    for i, w in enumerate(words):
        c.text(((x0 + x1) / 2, y - i * step), w, pos="center", size=size)


def clock(c, x, y, r=0.45, part=0.25, color=INK):
    """A clock with one hand; part of the round is over."""
    c.circle((x, y), r, n=80, color=color, fill="white", width=1.1)
    pts = [(x, y)] + [(x + 0.86 * r * math.sin(a), y + 0.86 * r * math.cos(a)) for a in np.linspace(0, 2 * math.pi * part, 40)]
    c.path(pts, closed=True, color=None, fill=tint(color, 0.7))
    for i in range(12):
        a = math.pi * i / 6
        c.segment((x + 0.86 * r * math.sin(a), y + 0.86 * r * math.cos(a)), (x + r * math.sin(a), y + r * math.cos(a)), color=color, width=0.6)
    a = 2 * math.pi * part
    c.segment((x, y), (x + 0.75 * r * math.sin(a), y + 0.75 * r * math.cos(a)), color=color, width=1.6)


# N2O5 from round lengths: 1.5 angstroms for the bridge and 1.2 for the other bonds, 112 degrees at the bridge, each end turned by 30 degrees.
# The same places are in interactive/springs-in-a-molecule. Atom 0 is the bridge, and the bond from 0 to 4 is the marked one.
ATOMS = (("O", 0, 0.869, 0), ("N", -1.244, 0.03, 0), ("O", -1.097, -1.025, 0.552), ("O", -2.167, 0.561, -0.552), ("N", 1.244, 0.03, 0), ("O", 2.167, 0.561, 0.552), ("O", 1.097, -1.025, -0.552))
BONDS = ((0, 1), (0, 4), (1, 2), (1, 3), (4, 5), (4, 6))


def ways(m, s):
    """The number of ways to put m equal portions into s springs."""
    return math.comb(m + s - 1, s - 1)


def share(m, n, s):
    """The share of the ways that have at least n of the m portions in one named spring of s."""
    return ways(m - n, s) / ways(m, s) if m >= n else 0.0


def throws(seed=1):
    """All ways equally likely: throws of 10 portions into 5 springs, one after the other. The same generator as in interactive/throw-the-portions:
    x -> 48271 x mod (2^31 - 1), and four walls among 14 places."""
    x = seed * 7919 + 1
    while True:
        walls = set()
        while len(walls) < 4:
            x = x * 48271 % 2147483647
            walls.add(int(x / 2147483647 * 14))
        w = [-1, *sorted(walls), 14]
        yield [b - a - 1 for a, b in zip(w, w[1:], strict=False)]


# ------------------------------------------------------------------------------------------------ one invented molecule
GIFT, OPEN, PER = 1 / 8, 1.0, 7e-5                          # the share of hits that make it hot, openings of a hot one per ns, hits per ns and Pa


def numbers(seed):
    """The generator of the moving figures: x -> 48271 x mod (2^31 - 1), as numbers between 0 and 1."""
    x = seed
    while True:
        x = x * 48271 % 2147483647
        yield x / 2147483647


def life(p, n):
    """One invented molecule, number n, at the pressure p in Pa: the hits as (time in ns, energy after it, 1 = the threshold), and the time of the end.
    The same steps as in interactive/follow-one-molecule."""
    u, hits, t, e = numbers(n * 104729 + 3), [], 0.0, 0.0
    for _ in range(50):
        next(u)
    while True:
        wait, last, gift = -math.log(next(u)) / (PER * p), -math.log(next(u)) / OPEN, next(u)
        if e >= 1 and last < wait:
            return hits, t + last
        t += wait
        e = -math.log(gift) / math.log(1 / GIFT)
        hits.append((t, e))


__all__ = ["ATOMS", "BONDS", "CENTRE", "COOL", "CURVE", "FILL", "FORMED", "FULL", "GREY", "HOT", "INK", "K0", "KB", "KBAR", "KINF", "GIFT", "M", "N2O5", "NA", "R", "ROOM", "ROOT", "SIMPLE",
           "SMALL", "UNDER", "WIDE", "air", "amount", "area", "bar", "blob", "boxed", "broad", "card", "clock", "csv", "dots", "frame", "halfway", "halves", "life", "limits", "lines",
           "math", "np", "numbers", "opening", "order", "page", "partner", "pl", "powers", "ratio", "real", "rings", "runs", "share", "simple", "text", "throws", "tint", "ways"]
