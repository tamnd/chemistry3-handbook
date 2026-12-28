"""Shared by the figures of T6, Chapter 3: rows of tanks, the tube with a loop, two reactions side by side and in a row, the slow feed, and the die.

Everything is computed here, and `same` compares each number with the one that the chapter prints. A is violet, B ochre, C the colour of coal.
In the pair in a row, times are counted in units of 1/k1, and `ka` is k2/k1. In the pair side by side, `RATIO` is k2 c0/k1.
"""

import math

from _t6 import FILL, MARK, rect, tint, words

COAL = "#57534E"
RATIO = 4
BEST = math.log(0.1) / (0.1 - 1)                                              # the best time of a tube for ka = 0.1


def same(a, b, digits):
    assert abs(a - b) <= 0.5000001 * 10 ** -digits, (a, b)


# ------------------------------------------------------------------------------------------ rows and loops
def rowleft(n, k):
    """The share of A behind n equal tanks with k chances in all."""
    return (1 + k / n) ** -n


def rowneeds(n, x):
    """The chances that n equal tanks need for the conversion x; n = 0 is the tube."""
    return n * ((1 - x) ** (-1 / n) - 1) if n else -math.log(1 - x)


def loopleft(back, k):
    """The share of A behind a tube with a loop."""
    return 1 / ((1 + back) * math.exp(k / (1 + back)) - back)


def loopdoor(back, k):
    return (1 + back * loopleft(back, k)) / (1 + back)


# ------------------------------------------------------------------------------------------ side by side
def seltank(x):
    return 1 / (1 + RATIO * (1 - x))


def seltube(x):
    return math.log((1 + RATIO) / (1 + RATIO * (1 - x))) / (RATIO * x) if x > 1e-9 else 1 / (1 + RATIO)


# ------------------------------------------------------------------------------------------ one after the other
def hillt(t, ka=0.1):
    """B in a tube against the time."""
    return t * math.exp(-t) if abs(ka - 1) < 1e-9 else (math.exp(-ka * t) - math.exp(-t)) / (1 - ka)


def hillx(x, ka=0.1):
    """B in a tube against the conversion of A."""
    return hillt(-math.log(1 - x), ka) if x < 1 else 0.0


def tankx(x, ka=0.1):
    """B in a stirred tank against the conversion of A."""
    if x >= 1:
        return 0.0
    t = x / (1 - x)
    return t / ((1 + t) * (1 + ka * t))


def rowb(n, t, ka=0.1):
    """B behind n equal tanks with the time t in all."""
    a = b = 1.0
    b = 0.0
    for _ in range(n):
        a /= 1 + t / n
        b = (b + a * t / n) / (1 + ka * t / n)
    return b


def ages(n, u):
    """The spread of the times in n equal tanks, against the time divided by the mean."""
    return n * (n * u) ** (n - 1) / math.factorial(n - 1) * math.exp(-n * u)


# ------------------------------------------------------------------------------------------ the slow feed
def slowly(over, end, parts=4000):
    """Feed one mol/L of D in the time `over`: rows (t, A, D, B). k = 1, k' = 4, two mol/L of A."""
    a, d, b, h = 2.0, (0.0 if over else 1.0), 0.0, end / parts
    out = [(0.0, a, d, b)]

    def slope(t, a, d):
        r, w = a * d, 4 * d * d
        return -r, (1 / over if over and t < over - 1e-9 else 0.0) - r - w, r

    for i in range(parts):
        t = i * h
        p = slope(t, a, d)
        q = slope(t + h / 2, a + h / 2 * p[0], d + h / 2 * p[1])
        s = slope(t + h / 2, a + h / 2 * q[0], d + h / 2 * q[1])
        z = slope(t + h * 0.999, a + h * s[0], d + h * s[1])
        a, d, b = (v + h / 6 * (p[j] + 2 * q[j] + 2 * s[j] + z[j]) for j, v in enumerate((a, d, b)))
        out.append((t + h, a, d, b))
    return out


# ------------------------------------------------------------------------------------------ drawings
def coal(c, x, y, r=0.1, layer=MARK):
    """A molecule of C: a small full square, so that it differs from A and B without its colour."""
    rect(c, x - 0.88 * r, y - 0.88 * r, x + 0.88 * r, y + 0.88 * r, colour=COAL, width=0.6, fill=COAL, layer=layer)


def slice_(c, x, y, w, colour, share, letter=None):
    """A slice of bread with the middle at (x, y), w wide."""
    h = 0.95 * w
    pts = [(-0.42, -0.5), (0.42, -0.5), (0.43, 0.12)] + [(0.27 + 0.23 * math.cos(q), 0.27 + 0.2 * math.sin(q)) for q in (-0.5, 0.1, 0.7, 1.3, 1.9)]
    pts += [(-px, py) for px, py in reversed(pts[3:])] + [(-0.43, 0.12)]
    c.path([(x + w * px, y + h * py) for px, py in pts], closed=True, color=tint(colour, 0.2), width=2.4, fill=tint(colour, share), layer=FILL)
    if letter:
        words(c, x, y - 0.02, letter)


# ------------------------------------------------------------------------------------------ the numbers of the chapter
for n_, v_ in ((1, 0.667), (2, 0.750), (3, 0.784), (5, 0.814), (10, 0.8385), (100, 0.862)):
    same(1 - rowleft(n_, 2), v_, 4 if n_ == 10 else 3)
for n_, v_ in ((1, 9.0), (2, 4.3), (3, 3.5), (5, 2.9), (10, 2.6), (0, 2.3)):
    same(rowneeds(n_, 0.9), v_, 1)
for n_, v_ in ((1, 99), (2, 18), (3, 10.9), (5, 7.6), (10, 5.8), (0, 4.6)):
    assert abs(rowneeds(n_, 0.99) - v_) < 0.051
for b_, v_ in ((0, 0.865), (1, 0.775), (3, 0.722), (10, 0.687), (100, 0.669)):
    same(1 - loopleft(b_, 2), v_, 3)
same(loopdoor(1, 2), 0.61, 2)
same(loopdoor(3, 2), 0.46, 2)
same(seltank(0.9), 0.71, 2)
same(seltube(0.9), 0.35, 2)
same(BEST, 2.56, 2)
same(hillt(BEST), 0.774, 3)
same(1 - math.exp(-BEST), 0.923, 3)
same(hillx(0.99), 0.690, 3)
same(hillx(0.5), 0.481, 3)
same(max(tankx(i / 1000) for i in range(1000)), 0.577, 3)
for n_, v_ in ((1, 0.573), (3, 0.695)):
    assert abs(rowb(n_, BEST) - v_) < 0.0006
for o_, e_, p_, b_ in ((0, 6, 1, 0.53), (5, 12, 0.11, 0.82), (20, 26, 0.04, 0.93), (50, 56, 0.02, 0.965)):
    r_ = slowly(o_, e_)
    same(max(q[2] for q in r_), p_, 2)
    assert abs(r_[-1][3] - b_) < 0.006, (o_, r_[-1])

__all__ = [
    "BEST", "COAL", "RATIO", "ages", "coal", "hillt", "hillx", "loopdoor", "loopleft", "rowb", "rowleft", "rowneeds",
    "same", "seltank", "seltube", "slice_", "slowly", "tankx",
]
