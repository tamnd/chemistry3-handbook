"""Shared by the figures of F5, Chapter 10: the dice of the programs, written a second time in Python.

`Dice` is the generator PCG of the Go library math/rand/v2, rebuilt from its rule: multiply, add, keep the rest of the division by
2 to the power 128, and then mix the digits. With the same seed it gives the same numbers as the Go programs in examples/F5, so a
picture shows the very run that the page prints. The three programs of the chapter stand here again in their own words.
"""

import math

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

FINE = "footnotesize"
UPPER, LOWER = "#B45309", "#1D4ED8"
LN2 = math.log(2)
BIG, WORD = (1 << 128) - 1, (1 << 64) - 1
TIMES = (2549297995355413924 << 64) | 4865540595714422341
PLUS = (6364136223846793005 << 64) | 1442695040888963407


class Dice:
    def __init__(self, seed):
        self.state = seed << 64

    def next(self):
        """A number from 0 up to, but not including, 1."""
        self.state = (self.state * TIMES + PLUS) & BIG
        hi, lo = self.state >> 64, self.state & WORD
        hi ^= hi >> 32
        hi = hi * 0xDA942042E4DD58B5 & WORD
        hi ^= hi >> 48
        hi = hi * (lo | 1) & WORD
        return (hi & ((1 << 53) - 1)) / (1 << 53)


def rule(start, a, c, m):
    """The numbers of a remainder rule from start until one comes for the second time."""
    out, seen = [start], {start}
    while (x := (a * out[-1] + c) % m) not in seen:
        out.append(x)
        seen.add(x)
    return out, x


def steps(n, count, chance, dice):
    """The copies left after each step, when each copy that is left goes with the given chance."""
    left = [n]
    for _ in range(count):
        n -= sum(dice.next() < chance for _ in range(n))
        left.append(n)
    return left


def decay(n, k, dice):
    """The time of each event, from one event to the next."""
    t, out = 0.0, []
    while n:
        t += -math.log(1 - dice.next()) / (n * k)
        out.append(t)
        n -= 1
    return out


def ladder(levels, gap, moves, dice, keep_all=False):
    """The share of the moves after which the molecule stands on each level. A step off the ladder is refused."""
    level, seen = 0, [0] * levels
    for _ in range(moves):
        new = level + (1 if dice.next() < 0.5 else -1)
        if 0 <= new < levels:
            climb = (new - level) * gap
            if keep_all or climb <= 0 or dice.next() < math.exp(-climb):
                level = new
        seen[level] += 1
    return [s / moves for s in seen]


def two_levels(gap, moves, dice, keep_all=False, record=None):
    """The share of the moves after which the molecule stands on the upper of two levels."""
    level, up = 0, 0
    for _ in range(moves):
        climb = gap if level == 0 else -gap
        if keep_all or climb <= 0 or dice.next() < math.exp(-climb):
            level = 1 - level
        up += level
        if record is not None:
            record.append(level)
    return up / moves


def chances(n=30, p=0.5):
    """The chance that exactly 0, 1, ... n of n copies are left, when each is left with the chance p."""
    return [math.comb(n, j) * p**j * (1 - p)**(n - j) for j in range(n + 1)]


def mean_spread(xs):
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m)**2 for x in xs) / (len(xs) - 1))


class Frame:
    """Two axes in centimetres on the page. Calling it with a value on each axis gives the place on the page."""

    def __init__(self, c, box, xs, ys, xticks=(), yticks=(), xlabel="", ylabel="", xnames=None, ynames=None, grid=False, size=FINE):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys
        x0, y0, x1, y1 = box
        for x, name in zip(xticks, xnames or [f"{x:g}" for x in xticks], strict=True):
            px = self(x, ys[0])[0]
            c.segment((px, y0), (px, y1 if grid else y0 - 0.09), color="light" if grid else "ink", width=0.5)
            if name:
                c.text((px, y0 - 0.33), STRUT + name, size=size)
        for y, name in zip(yticks, ynames or [f"{y:g}" for y in yticks], strict=True):
            py = self(xs[0], y)[1]
            c.segment((x0, py), (x1 if grid else x0 - 0.09, py), color="light" if grid else "ink", width=0.5)
            if name:
                c.text((x0 - 0.17, py), STRUT + name, size=size, pos="left", gap=0)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.8)
        if xlabel:
            c.text((x1, y0 - 0.75), STRUT + xlabel, size=size, pos="left", gap=0)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.28), STRUT + ylabel, size=size, pos="right", gap=0)

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        return x0 + (x1 - x0) * (x - self.xs[0]) / (self.xs[1] - self.xs[0]), y0 + (y1 - y0) * (y - self.ys[0]) / (self.ys[1] - self.ys[0])

    def line(self, pts, **kw):
        self.c.path([self(x, y) for x, y in pts], **kw)

    def function(self, f, a, b, n=120, **kw):
        self.line([(x, f(x)) for x in (a + (b - a) * i / n for i in range(n + 1))], **kw)

    def stairs(self, ys, step=1, **kw):
        """Counts at the times 0, step, 2 step ... as stairs that come down at the end of each step."""
        pts = [(0, ys[0])]
        for i in range(1, len(ys)):
            pts += [(i * step, ys[i - 1]), (i * step, ys[i])]
        self.line([p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]], **kw)

    def bar(self, x, y, wide, **kw):
        (a, b), (d, e) = self(x - wide / 2, self.ys[0]), self(x + wide / 2, y)
        self.c.polygon([(a, b), (d, b), (d, e), (a, e)], **kw)


def copy(c, x, y, left, r=0.1, color=CHOSEN):
    """One copy: a filled dot if it is left, and an open ring if it has gone."""
    if left:
        c.circle((x, y), r, n=24, color=color, width=0.6, fill=color)
    else:
        c.circle((x, y), r * 0.9, n=24, color=LOST, width=0.8, fill="white")


def says(c, x, y, words, color="ink", size=FINE, pitch=0.44):
    """Lines of words that begin at x. The first one stands at the height y."""
    for i, line in enumerate(words if isinstance(words, (list, tuple)) else [words]):
        c.text((x, y - i * pitch), STRUT + line, size=size, color=color, pos="right", gap=0)


def lives(n, chance, count, dice):
    """The step in which each copy goes, or None. It throws the dice in the same order as `steps`."""
    end, here = [None] * n, list(range(n))
    for i in range(1, count + 1):
        stay = []
        for j in here:
            if dice.next() < chance:
                end[j] = i
            else:
                stay.append(j)
        here = stay
    return end


def die(c, x, y, s, pips=5):
    """A die with its middle at (x, y) and the side s."""
    c.rounded_rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, s * 0.16, color="ink", width=0.9, fill="white")
    d = s * 0.27
    spots = {1: [(0, 0)], 2: [(-d, -d), (d, d)], 5: [(0, 0), (-d, -d), (d, d), (-d, d), (d, -d)]}[pips]
    for a, b in spots:
        c.circle((x + a, y + b), s * 0.085, n=16, color="ink", width=0.4, fill="ink")


def wheel(c, cx, cy, r, m):
    """A ring with the numbers from 0 to m - 1, the 0 at the top, in the way of a clock. Gives a function: the place of a number,
    pulled by a gap toward the place of a second number or toward the middle."""
    c.circle((cx, cy), r, color="light", width=0.9)

    def spot(i, k=1.0):
        w = math.pi / 2 - 2 * math.pi * i / m
        return cx + k * r * math.cos(w), cy + k * r * math.sin(w)

    def at(i, gap=0.0, toward=None):
        (x, y), (u, v) = spot(i), (cx, cy) if toward is None else spot(toward)
        d = math.hypot(u - x, v - y) or 1
        return x + gap * (u - x) / d, y + gap * (v - y) / d

    for i in range(m):
        c.circle(at(i), 0.31, n=36, color="light", width=0.5, fill="white")
        c.text(at(i), str(i), size=FINE)
    return at


MINUTE = 1 - math.exp(-LN2 / 10)                           # the chance to go in one minute, with a half-life of 10 minutes


__all__ = ["BAD", "CHOSEN", "FINE", "GOOD", "LN2", "LOST", "LOWER", "MINUTE", "RAW", "STRUT", "UPPER", "Dice", "Frame", "chances", "copy",
           "decay", "die", "ladder", "lives", "mean_spread", "page", "rule", "says", "steps", "tint", "two_levels", "wheel"]
