"""Shared by the figures of T6, Chapter 11 "Packed, Fluid and Trickle Beds": the loss of pressure, the length of a bed, the point where grains
lift, the hill in a cooled tube, the columns of Cape Town, and the drawing of grains.

The grain is the model bead of Chapter 9 (k = 1.0 for each second, 1.0e-9 m2/s in its pores). The gas has 1.2 kg/m3 and 1.8e-5 Pa s, as air
in a room, and runs with 0.5 m/s through an empty share of 0.40. The hill belongs to a model tube with no substance in it.
"""

import bisect
import csv
import math
from pathlib import Path

from _t6 import FILL, MAIN, tint
from _t6_09 import CLAY, same, work

RHO, ETA, U0, GAP, G = 1.2, 1.8e-5, 0.5, 0.40, 9.81
GAS, LIQUID, FIRE = "#0E7490", "#1864AB", "#C2570C"
DATA = Path(__file__).resolve().parents[2] / "data/T6/packed-rock-columns/extract"


# ------------------------------------------------------------------------------------------ pressure and length
def terms(mm, u=U0, gap=GAP):
    """The two terms of the equation of Ergun in Pa for each metre, for grains of this width in millimetres."""
    d = mm * 1e-3
    return 150 * (1 - gap) ** 2 / gap ** 3 * ETA * u / d ** 2, 1.75 * (1 - gap) / gap ** 3 * RHO * u * u / d


def steep(mm, u=U0, gap=GAP):
    return sum(terms(mm, u, gap))


def length(mm, x=0.8, u=U0, gap=GAP):
    """The metres of bed for the conversion x."""
    return u * math.log(1 / (1 - x)) / (work(mm) * (1 - gap))


def loss(mm):
    """The loss of the whole bed for a conversion of 0.8, in kPa."""
    return length(mm) * steep(mm) / 1000


for _d, _s, _l, _p in ((1, 12516, 7.55, 94.4), (2, 4359, 14.6, 63.6), (3, 2484, 21.7, 53.8), (6, 1031, 42.9, 44.2)):
    same(steep(_d), _s, 0)
    same(length(_d), _l, 2 if _d == 1 else 1)
    same(loss(_d), _p, 1)
same(steep(1) / steep(3), 5.0, 1)
same(steep(1, 0.01) / steep(3, 0.01), 8.8, 1)
same(steep(3, 1.0) / steep(3), 3.3, 1)
same(steep(3, U0, 0.36) / steep(3), 1.5, 1)


# ------------------------------------------------------------------------------------------ the point where grains lift
SOLID, LOOSE = 1500.0, 0.42


def weight(gap=LOOSE, solid=SOLID):
    """What a metre of bed weighs in the gas, in Pa."""
    return (1 - gap) * (solid - RHO) * G


def lift(mm):
    """The speed at which the loss of pressure carries the grains, in m/s."""
    a, b = terms(mm, 1.0, LOOSE)[1], terms(mm, 1.0, LOOSE)[0]
    return (-b + math.sqrt(b * b + 4 * a * weight())) / (2 * a)


same(weight() / 1000, 8.5, 1)
for _d, _v, _n in ((0.06, 0.0025, 4), (0.1, 0.0069, 4), (0.3, 0.061, 3), (1, 0.44, 2), (3, 1.13, 2)):
    same(lift(_d), _v, _n)


# ------------------------------------------------------------------------------------------ the hill in a cooled tube
R = 8.314462618


def rate(t, barrier=80000.0):
    return 0.010 * math.exp(-barrier / R * (1 / t - 1 / 350))


def hill(wall, rise=150.0, barrier=80000.0, cool=0.12, end=100.0, feed=None, n=2000):
    """The way through the tube: rows of seconds, temperature and conversion."""
    t, x, h = wall if feed is None else feed, 0.0, end / n

    def f(t, x):
        r = rate(t, barrier) * (1 - x)
        return rise * r - cool * (t - wall), r

    out = [(0.0, t, x)]
    for i in range(n):
        a = f(t, x)
        b = f(t + h / 2 * a[0], x + h / 2 * a[1])
        c = f(t + h / 2 * b[0], x + h / 2 * b[1])
        d = f(t + h * c[0], x + h * c[1])
        t += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        x += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
        out.append(((i + 1) * h, t, x))
    return out


def top(wall, **kw):
    """The height of the hill above the wall, and the second at which it stands."""
    s, t, _ = max(hill(wall, **kw), key=lambda r: r[1])
    return t - wall, s


for _w, _h, _s in ((335, 4.7, 36), (340, 8.7, 34.5), (345, 22.8, 34.4), (346, 33.6, 33.8), (347, 56.0, 30.0), (348, 77.8, 24.7), (350, 100.6, 17.9)):
    _a, _b = top(_w)
    same(_a, _h, 1)
    assert abs(_b - _s) < 0.15, (_w, _b)
for _w, _x in ((335, 0.33), (340, 0.53), (345, 0.82), (350, 1.00)):
    same(hill(_w)[-1][2], _x, 2)
same(R * 345 ** 2 / 80000, 12.4, 1)


# ------------------------------------------------------------------------------------------ salt washed out of crushed rock
def _table(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def washed(run):
    """Hours after the switch, the share of the salt still to come, and the space time in hours."""
    r = next(x for x in _table("runs.csv") if x["run"] == run)
    rows = [x for x in _table("washing-out.csv") if x["run"] == run]
    c = [(float(x["volts"]) / float(r["k"])) ** (1 / float(r["beta"])) for x in rows]
    return [float(x["hours"]) for x in rows], [(v - c[-1]) / (c[0] - c[-1]) for v in c], float(r["water"]) / (float(r["flow"]) * float(r["area"]))


def area(t, y):
    return sum((t[i + 1] - t[i]) * (y[i] + y[i + 1]) / 2 for i in range(len(t) - 1))


def two(t, y):
    """The mean and the spread over the square of the mean."""
    m = area(t, y)
    return m, 2 * area(t, [a * b for a, b in zip(t, y)]) / m ** 2 - 1


def spread(pe):
    """The spread of a vessel with closed ends and this number of Peclet."""
    return 2 / pe - 2 * (1 - math.exp(-pe)) / pe ** 2


def peclet(s):
    a, b = 1e-3, 1e4
    for _ in range(200):
        m = math.sqrt(a * b)
        a, b = (m, b) if spread(m) > s else (a, m)
    return a


def at_time(t, y, x):
    i = min(max(bisect.bisect(t, x), 1), len(t) - 1)
    return y[i - 1] + (y[i] - y[i - 1]) * (x - t[i - 1]) / (t[i] - t[i - 1])


for _r, _tau, _m, _s, _p in (("P22-slow", 9.37, 8.64, 0.68, 1.28), ("P22-fast", 3.44, 2.53, 0.72, 1.08), ("P21-slow", 5.45, 5.50, 1.11, None), ("P21-fast", 2.05, 1.96, 0.85, 0.51)):
    _t, _y, _q = washed(_r)
    same(_q, _tau, 2)
    same(two(_t, _y)[0], _m, 2)
    same(two(_t, _y)[1], _s, 2)
    if _p:
        same(peclet(two(_t, _y)[1]), _p, 2)
same(0.89 / (0.0281 * 0.30 * 1000), 0.106, 3)
same(0.95 / 0.89, 1.07, 2)


# ------------------------------------------------------------------------------------------ grains
def grain(c, x, y, r, colour=CLAY, share=0.45, layer=MAIN, edge=1.0):
    """A round grain with a light spot."""
    c.circle((x, y), r, fill=tint(colour, share), color=colour, width=edge, layer=layer)
    if r > 0.1:
        c.circle((x - 0.32 * r, y + 0.34 * r), 0.2 * r, fill=tint(colour, 0.8), color=None, width=0, layer=layer)


def packed(x0, y0, x1, y1, r, seed=5, shake=0.0):
    """Places of grains that lie row on row between two walls, a little shaken."""
    out, s, k, y = [], seed, 0, y0 + r
    while y + r <= y1 + 1e-9:
        x = x0 + r + (r if k % 2 else 0)
        while x + r <= x1 + 1e-9:
            s = s * 48271 % 2147483647
            a = s / 2147483647
            s = s * 48271 % 2147483647
            b = s / 2147483647
            out.append((x + shake * r * (a - 0.5), y + shake * r * (b - 0.5)))
            x += 2.0 * r
        y += 1.74 * r
        k += 1
    return out


def bed(c, x0, y0, x1, y1, r, colour=CLAY, share=0.45, **kw):
    for x, y in packed(x0, y0, x1, y1, r, **kw):
        grain(c, x, y, r, colour, share)


def person(c, x, y, h, colour="#374151", layer=MAIN):
    """A person of the height h who stands on y."""
    c.circle((x, y + 0.92 * h), 0.08 * h, fill=colour, color=None, width=0, layer=layer)
    c.path([(x - 0.12 * h, y + 0.8 * h), (x + 0.12 * h, y + 0.8 * h), (x + 0.09 * h, y + 0.42 * h), (x + 0.07 * h, y), (x + 0.01 * h, y), (x, y + 0.38 * h), (x - 0.01 * h, y), (x - 0.07 * h, y), (x - 0.09 * h, y + 0.42 * h)],
           closed=True, color=None, width=0, fill=colour, layer=layer)


# ------------------------------------------------------------------------------------------ grains that drop into a tube
TALL = 4.6                                                          # the height of the pile, in widths of a grain


def pile(seed=7, tries=600):
    """The middles of round grains of the width 1 in a tube of the width 4. Each grain drops where it comes to rest lowest among random places."""
    s, out = seed, []

    def rest(x, y):
        return max([0.5] + [b[2] + math.sqrt(1 - d) for b in out if (d := (x - b[0]) ** 2 + (y - b[1]) ** 2) < 1])

    while True:
        best = None
        for _ in range(tries):
            s = s * 48271 % 2147483647
            q = 1.5 * math.sqrt(s / 2147483647)
            s = s * 48271 % 2147483647
            a = 2 * math.pi * s / 2147483647
            x, y = q * math.cos(a), q * math.sin(a)
            z = rest(x, y)
            if best is None or z < best[2]:
                best = (x, y, z)
        x, y, z = best
        step = 0.1
        while step > 1e-4:                                          # it rolls down to the next hollow
            near = [(x + step * math.cos(k * math.pi / 6), y + step * math.sin(k * math.pi / 6)) for k in range(12)]
            x1, y1 = min(((u, v) for u, v in near if math.hypot(u, v) <= 1.5), key=lambda p: rest(*p), default=(x, y))
            if rest(x1, y1) < z - 1e-9:
                x, y, z = x1, y1, rest(x1, y1)
            else:
                step /= 2
        if z > TALL - 0.5:
            return out
        out.append((x, y, z))


def empty(balls, lo=0.5, hi=3.5, r0=0.0, r1=2.0, n=60000, seed=3):
    """The empty share of a part of the tube, from random points: between two heights and two distances from the middle."""
    s, hit = seed, 0
    for _ in range(n):
        s = s * 48271 % 2147483647
        q = math.sqrt(r0 * r0 + (r1 * r1 - r0 * r0) * s / 2147483647)
        s = s * 48271 % 2147483647
        a = 2 * math.pi * s / 2147483647
        s = s * 48271 % 2147483647
        z = lo + (hi - lo) * s / 2147483647
        x, y = q * math.cos(a), q * math.sin(a)
        hit += any((x - b[0]) ** 2 + (y - b[1]) ** 2 + (z - b[2]) ** 2 < 0.25 for b in balls)
    return 1 - hit / n


def look():
    b = pile()
    assert len(b) == 47
    same(empty(b), 0.50, 2)
    same(empty(b, r1=1.0), 0.43, 2)
    same(empty(b, r0=1.5), 0.65, 2)


UNUSED = (FILL, GAS, LIQUID, FIRE)
