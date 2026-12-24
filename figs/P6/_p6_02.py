"""Shared by the figures of P6, Chapter 2: the game with squares of paper, the small crowds and stores of the text, and the
things that come back on its pages: a player with a pile, bars that fall, a ladder with its molecules.

A player and a molecule are discs, a packet of energy is a small square, a store is a grey box with its word. Each number that
the text gives and a figure shows is computed here or in the figure, and an `assert` compares the two.
"""

import math
import random
from math import comb, exp, log, sqrt

from _p6 import BACK, ENERGY, FACTOR, GREY, MANY, MARK, MEASURED, STORE, WAY, box, invented, ladder, measured, page, tint
from _p6_01 import hatch, ln_ways, many_bar, named, rect, ways, words

from chb.figlib import FILL, FULL
from chb.figlib import physics as pl

SMALL = "footnotesize"


# ---------------------------------------------------------------------------------------------- the game
def play(seed, draws, start=3, players=10):
    """The squares of all players after 0, 1, 2 ... draws. A draw names the giver and then the taker."""
    rnd, now = random.Random(seed), [start] * players
    out = [tuple(now)]
    for _ in range(draws):
        a, b = rnd.randrange(players), rnd.randrange(players)
        if a != b and now[a] > 0:
            now[a] -= 1
            now[b] += 1
        out.append(tuple(now))
    return out


def sharings(places, packets):
    """The number of ways in which marked places share packets that are all alike."""
    return comb(places + packets - 1, packets) if packets >= 0 else 0


def holding(players, squares):
    """The mean number of players with 0, 1, 2 ... squares, over all ways."""
    every = sharings(players, squares)
    return [players * sharings(players - 1, squares - j) / every for j in range(squares + 1)]


def five_and_more(row):
    """The first five numbers, and the sum of all others."""
    return list(row[:5]) + [sum(row[5:])]


assert [round(v, 2) for v in five_and_more(holding(10, 30))] == [2.31, 1.82, 1.43, 1.11, 0.86, 2.48]
assert sharings(3, 3) == 10 and sharings(10, 30) == 211915132


# ---------------------------------------------------------------------------------------------- crowds and stores
def crowds(n, units):
    """All distributions of n molecules with this many units on the levels 0, 1 and 3, each with its ways."""
    out = []
    for up in range(units // 3 + 1):
        middle = units - 3 * up
        if middle + up <= n:
            out.append(((n - middle - up, middle, up), ways(n - middle - up, middle, up)))
    return out


def shares(energies, x):
    """The Boltzmann distribution over single states, when each unit of energy keeps the share x."""
    w = [x**e for e in energies]
    return [v / sum(w) for v in w]


def rounded(values, total):
    """Whole numbers with the given sum that are nearest to the values."""
    out = [math.floor(v) for v in values]
    order = sorted(range(len(values)), key=lambda i: out[i] - values[i])
    for i in order[:total - sum(out)]:
        out[i] += 1
    return out


assert crowds(6, 6) == [((0, 6, 0), 1), ((2, 3, 1), 60), ((4, 0, 2), 15)]
assert [w for _, w in crowds(10, 10)] == [1, 360, 3150, 840]


# ---------------------------------------------------------------------------------------------- drawing
def packet(c, x, y, a=0.2, color=ENERGY):
    """A packet of energy or a square of paper, with its lower left corner at (x, y)."""
    rect(c, x, y, x + a, y + a, color=color, fill=color, k=0.35, width=0.6)


def pile(c, x, y, n, a=0.2, across=3, gap=0.05):
    """A pile of n squares, `across` in a row, from the bottom up. (x, y) is the middle of its foot."""
    for i in range(n):
        row, col = divmod(i, across)
        here = min(across, n - across * row)
        packet(c, x + (col - here / 2) * (a + gap) + gap / 2, y + row * (a + gap), a)


def table(c, x, y, squares, r=1.35, out=0.75):
    """Players on a circle about (x, y), each with a pile beside it."""
    n = len(squares)
    for i, s in enumerate(squares):
        t = math.radians(90 - 360 * i / n)
        named(c, x + r * math.cos(t), y + r * math.sin(t), str(i), r=0.24)
        rows = math.ceil(s / 3)
        pile(c, x + (r + out) * math.cos(t), y + (r + out) * math.sin(t) - 0.125 * rows, s)


def columns(c, x, y, squares, step=0.29, a=0.2, numbers=True):
    """The players side by side, each with a column of squares."""
    for i, s in enumerate(squares):
        for j in range(s):
            packet(c, x + step * i, y + 0.24 * j, a)
        if numbers:
            words(c, x + step * i + a / 2, y - 0.25, str(i), color=GREY, size=SMALL)
    c.segment((x - 0.06, y - 0.04), (x + step * len(squares) - 0.03, y - 0.04), width=0.7, color=GREY)


def bars(c, x, y, values, scale, width=0.42, gap=0.16, color=WAY, names=None, tops=None, k=0.6):
    """Bars side by side from the foot (x, y). scale is the height of the value one. Gives back the middle of each top."""
    out = []
    for i, v in enumerate(values):
        x0 = x + i * (width + gap)
        if v > 0:
            rect(c, x0, y, x0 + width, y + v * scale, color=color, fill=color, k=k, width=0.7, layer=FILL)
        out.append((x0 + width / 2, y + v * scale))
        if names:
            words(c, x0 + width / 2, y - 0.27, names[i], size=SMALL)
        if tops:
            words(c, x0 + width / 2, y + v * scale + 0.24, tops[i], size=SMALL, color=color)
    c.segment((x - 0.1, y), (x + len(values) * (width + gap) - gap + 0.1, y), width=0.8)
    return out


def levels(c, x0, x1, y0, step, energies, counts, r=0.09, across=None, names=False, color="ink"):
    """A ladder with its molecules as discs on the levels, side by side from the middle. names writes the energies."""
    for e, n in zip(energies, counts):
        y = y0 + step * e
        c.segment((x0, y), (x1, y), color=color, width=1.0)
        most = across or n
        for i in range(n):
            row, col = divmod(i, most)
            here = min(most, n - most * row)
            d = min(2.3 * r, (x1 - x0) / max(1, most))
            c.circle(((x0 + x1) / 2 + (col - (here - 1) / 2) * d, y + 1.15 * r + 2.2 * r * row), r, color=WAY, width=0.4, fill=WAY,
                     layer=MARK)
        if names:
            words(c, x0 - 0.12, y, str(e), pos="left", size=SMALL, color=GREY)


def arrow(c, p, q, color="ink", width=1.1):
    """A plain arrow from p to q."""
    c.arrow(p, q, color=color, width=width)


__all__ = ["BACK", "ENERGY", "FACTOR", "FILL", "FULL", "GREY", "MANY", "MARK", "MEASURED", "SMALL", "STORE", "WAY", "arrow", "bars",
           "box", "columns", "comb", "crowds", "exp", "five_and_more", "hatch", "holding", "invented", "ladder", "levels", "ln_ways",
           "log", "many_bar", "math", "measured", "named", "packet", "page", "pile", "pl", "play", "random", "rect", "rounded",
           "shares", "sharings", "sqrt", "table", "tint", "ways", "words"]
