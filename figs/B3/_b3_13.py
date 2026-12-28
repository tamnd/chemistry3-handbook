"""Drawings shared by the figures of B3 Chapter 13, in the units of _b3_12.page: the full width is 13.6.

    NEW                                     the new strand after the right primer, from the gene of insulin
    tiles(c, 1.0, 2.0, "GATT", 0.4)         a row of letters as squares; its left edge is at x, and y is the middle
    ladder(c, 1.0, 0.9, "TGTG", 6.0)        four lanes with the stopped chains; the shortest one lies at the bottom
    peaks("TGTG", ...)                      the curves of a trace in four colours
    silence(words, times, seed)             the current of a pore, computed from invented numbers; staircase() draws it
    rain(25), dry(rain(25))                 reads at chance places of a text, and the pieces that nobody has read
"""

import math
import random
import zlib

from _b3 import EDGE, GREY, tint
from _b3_01 import words
from _b3_numbers import gene
from _b3_strand import FILL, SIGN

NEW = gene()[326:]        # the right primer has the letters 307 to 326
INK = {"A": "#15803D", "C": "#2563EB", "G": "#A16207", "T": "#C2410C"}     # the letters as lines, darker than their tiles
LANES = "GATC"
if not NEW.startswith("TGTGCGGCTCACACCTGG"):
    raise ValueError("the text after the right primer has changed")


def tiles(c, x, y, letters, size=0.4, signs=True, wrong=(), faded=(), edge="#475569"):
    """A row of letters. wrong are the numbers of the letters with a red frame, faded those in a pale colour. A hyphen is a gap."""
    for k, a in enumerate(letters):
        u = x + k * size
        if a == "-":
            c.segment((u + 0.2 * size, y), (u + 0.8 * size, y), color=GREY, width=1.2)
            continue
        fill = "white" if a == "N" else tint(FILL[a], 0.7) if k in faded else FILL[a]
        c.polygon([(u, y - size / 2), (u + size, y - size / 2), (u + size, y + size / 2), (u, y + size / 2)], fill=fill, color=edge, width=0.5)
        if signs:
            words(c, u + size / 2, y, a, colour="black" if a == "N" or k in faded else SIGN[a])
    for k in wrong:
        u = x + k * size
        c.polygon([(u, y - size / 2), (u + size, y - size / 2), (u + size, y + size / 2), (u, y + size / 2)], fill=None, color="#BE123C", width=2.0)


def heights(n, tall, low=1.0, bend=0.045):
    """The places of n rungs: they come closer to each other as the chains get longer."""
    whole = 1 - math.exp(-bend * n)
    return [low + tall * (1 - math.exp(-bend * k)) / whole for k in range(n)]


def ladder(c, x, y, letters, tall, lane=0.95, side=False, bend=0.045, lanes=LANES):
    """A film with four lanes. A letter N has no stripe. side writes the letter beside its rung. Gives the heights of the rungs."""
    ys = heights(len(letters), tall, y + 0.35, bend)
    top = ys[-1] + 0.45
    c.polygon([(x, y), (x + 4 * lane, y), (x + 4 * lane, top), (x, top)], fill="#F3F4F6", color=EDGE, width=1.0)
    for k, a in enumerate(lanes):
        words(c, x + (k + 0.5) * lane, top + 0.25, a)
        if k:
            c.segment((x + k * lane, y), (x + k * lane, top), color="#D5D9DE", width=0.6)
    for v, a in zip(ys, letters, strict=True):
        if a != "N":
            m = x + (lanes.index(a) + 0.5) * lane
            c.rounded_rect(m - 0.36 * lane, v - 0.07, m + 0.36 * lane, v + 0.07, 0.05, fill="#1F2937", color=None)
        if side:
            words(c, x + 4 * lane + 0.25, v, a, colour=INK.get(a, "ink"))
    return ys


def peaks(letters, step=1.0, first=0.24, grow=0.0, fade=0.0, second=(), n=14):
    """The curves of a trace: for each letter a peak at its number times step, broader and lower the later it comes. second is a
    list of (place, letter) where a second peak stands and both are half as high. Gives a list of points for each letter."""
    both = dict(second)
    rows = []
    for k, a in enumerate(letters):
        wide, high = first + grow * k, math.exp(-fade * k) * first / (first + grow * k)
        rows.append((k * step, wide, high * (0.52 if k in both else 1), a))
        if k in both:
            rows.append((k * step, wide, high * 0.49, both[k]))
    out = {}
    end = (len(letters) - 0.4) * step
    xs = [-0.6 * step + (end + 0.6 * step) * i / (n * len(letters)) for i in range(n * len(letters) + 1)]
    for a in "ACGT":
        out[a] = [(x, sum(h * math.exp(-((x - m) ** 2) / (2 * w * w)) for m, w, h, b in rows if b == a and abs(x - m) < 6 * w)) for x in xs]
    return out


PIECE = {"A": "#7C93E0", "B": "#F5C451", "C": "#86C5A0", "D": "#E09BB4", "R": "#D5D9DE"}
LONG = {"A": 1.5, "B": 1.5, "C": 1.5, "D": 1.5, "R": 1.75}


def row(c, x, y, pieces, tall=0.6, longs=None, signs=True, edge="#475569"):
    """A text of pieces, such as ARBRC. The R is the repeat. Gives the borders."""
    out = [x]
    for a in pieces:
        w = (longs or LONG)[a]
        c.polygon([(x, y - tall / 2), (x + w, y - tall / 2), (x + w, y + tall / 2), (x, y + tall / 2)], fill=PIECE[a], color=edge, width=0.7)
        if signs:
            words(c, x + w / 2, y, a, colour="black")
        x += w
        out.append(x)
    return out


def level(word):
    """An invented current between 60 and 100 for a word of five letters. The middle letters count most."""
    share = {"A": 1.0, "C": 0.62, "G": 0.38, "T": 0.0}
    chance = zlib.crc32(("3518" + word).encode()) % 1000 / 1000
    return 60 + 40 * (0.3 * sum(w * share[a] for w, a in zip((0.08, 0.2, 0.44, 0.2, 0.08), word, strict=True)) + 0.7 * chance)


def silence(words_, times, seed, noise=1.1, n=9):
    """A computed trace: for each word a flat stretch with noise. times are lengths in units of a normal step. Gives points and borders."""
    rng = random.Random(seed)
    out, borders, x = [], [0.0], 0.0
    for word, long in zip(words_, times, strict=True):
        m = max(2, round(n * long))
        out += [(x + long * (i + 0.5) / m, level(word) + rng.gauss(0, noise)) for i in range(m)]
        x += long
        borders.append(x)
    return out, borders


def staircase(points):
    """The points of a trace as a path of steps."""
    out = []
    for k, (x, y) in enumerate(points):
        a = (points[k - 1][0] + x) / 2 if k else x
        b = (points[k + 1][0] + x) / 2 if k < len(points) - 1 else x
        out += [(a, y), (b, y)]
    return out


ROAD, DROP = 1000, 40


def rain(n, seed=1988):
    """n reads of 40 letters at chance places of a text of 1000 letters: a list of (first letter, row). interactive/rain-on-a-line has the same."""
    ends, out, x = [], [], seed
    for _ in range(n):
        x = x * 16807 % 2147483647
        a = int(x / 2147483647 * (ROAD - DROP + 1))
        k = next((i for i, e in enumerate(ends) if e <= a), len(ends))
        ends[k:k + 1] = [a + DROP + 8]
        out.append((a, k))
    return out


def dry(reads):
    """The pieces (from, to) of the text that no read has met."""
    met = {p for a, _ in reads for p in range(a, a + DROP)}
    out = []
    for p in range(ROAD):
        if p not in met:
            if out and out[-1][1] == p:
                out[-1][1] = p + 1
            else:
                out.append([p, p + 1])
    return out


__all__ = ["DROP", "INK", "LANES", "NEW", "ROAD", "dry", "heights", "ladder", "level", "peaks", "rain", "row", "silence", "staircase", "tiles"]
