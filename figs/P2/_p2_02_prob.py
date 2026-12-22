"""Shared by the figures of the wrong ideas and the problems of P2, Chapter 2: ions with their charge, a box of water, and
the numbers of the problems. A number that the text gives is checked here with `assert`."""

import math
import random

from _p2_02 import CLEAR, SOLID, places, sign, tint

from chb.figlib import BACK
from chb.figlib import elements as el

# name: radius in the drawing, colour, charge
KIND = {"Ba^2+": (0.52, el.colour("Ba"), 2), "K+": (0.46, el.colour("K"), 1), "Cl-": (0.5, el.colour("Cl"), -1),
        "SO4^2-": (0.6, el.colour("S"), -2), "OH-": (0.42, "#6A3FA0", -1), "Mg^2+": (0.4, el.colour("Mg"), 2),
        "Na+": (0.42, el.colour("Na"), 1)}


def disc(c, p, name, bare=False):
    """An ion as a disc with one sign for each unit of charge; `bare` leaves the signs out."""
    r, colour, q = KIND[name]
    c.circle(p, r, color="ink", width=0.5, fill=colour)
    if not bare:
        n, s = abs(q), 0.4 * r if abs(q) == 1 else 0.24 * r
        for k in range(n):
            sign(c, (p[0] + (k - (n - 1) / 2) * 0.82 * r, p[1]), "+" if q > 0 else "-", s)


def box(c, x0, y0, x1, y1):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, closed=True, layer=BACK, fill=CLEAR)
    c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.6)


def spread(c, counts, x0, y0, x1, y1, seed, gap=0.12):
    """The ions of `counts` at random places in the box."""
    order = [n for n, k in counts.items() for _ in range(k)]
    for n, p in zip(order, places(x0, y0, x1, y1, [KIND[n][0] for n in order], seed=seed, gap=gap), strict=True):
        disc(c, p, n)


def charge(counts):
    return sum(KIND[n][2] * k for n, k in counts.items())


def bottle(c, x, y, w=1.6, h=2.2, fill=CLEAR, mark=""):
    """A closed bottle with a letter on it."""
    n = 0.3 * w
    c.path([(x, y), (x + w, y), (x + w, y + h), (x + w / 2 + n, y + h + 0.3), (x + w / 2 + n, y + h + 0.7),
            (x + w / 2 - n, y + h + 0.7), (x + w / 2 - n, y + h + 0.3), (x, y + h)], closed=True, width=0.9, fill=fill)
    if mark:
        c.text((x + w / 2, y + h / 2), mark)


# exr:sol-lamp-goes-dark: 20.0 mL of 0.050 mol/L barium hydroxide, and magnesium sulfate of 0.050 mol/L
def free_plus(v):
    """The positive charge of the free ions, in mmol, after v mL. Both solids take all that they can."""
    return abs(2 * 0.050 * 20.0 - 2 * 0.050 * v)


assert (round(free_plus(0), 9), round(free_plus(20), 9), round(free_plus(30), 9)) == (2.0, 0.0, 1.0)

# exr:sol-range-of-the-meter: simulated readings. 5.0 parts in a hundred of absorbance for each percent of the stock,
# 1 percent of stray light, an error of 0.007 from the phone, seed 3.
_rnd = random.Random(3)
SHARES = [0, 3, 6, 9, 12, 15, 20, 25, 30, 40]
STRAY = 0.01


def seen(x):
    return -math.log10((10 ** (-0.050 * x) + STRAY) / (1 + STRAY))


READ = [round(seen(x) + _rnd.gauss(0, 0.007), 2) for x in SHARES]


def line(xs, ys):
    n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    return a, b, math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(xs, ys, strict=True)) / (n - 2))


CUT, SLOPE, SCATTER = line(SHARES[:5], READ[:5])
LEFT = [y - CUT - SLOPE * x for x, y in zip(SHARES, READ, strict=True)]
WHITE = tint(SOLID, 0.75)

if __name__ == "__main__":
    print(READ, CUT, SLOPE, SCATTER, [round(v, 3) for v in LEFT])
