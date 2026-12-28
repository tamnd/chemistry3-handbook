"""Shared by the figures of E4 Chapter 5: the axes of a rare-earth pattern, the melt and what it leaves, and the numbers of the chapter.

    at = pattern(c, (1.4, 1.2, 9.0, 6.4), (1, 100), (1, 10, 100))      at("Ce", 35.7) is a place on the page
    trail(c, at, over("558-29-1"), COLOUR, sign=dot)                   the points of a rock and the line between neighbours
    batch(0.07, "Ce")                                                 the melt at 7 percent, over the chondrite, from our mantle rock
    kept(0.07, "Ce")                                                  what its crystals keep

The drawing helpers are those of Chapter 9 (_e4_wea). A measured point is a filled dot, an invented one an open ring, a computed one a small square.
"""

import csv
import math
import os

from _e4_wea import (BACK, BLUE, DATA, FILL, FULL, GREY, LINE, MAIN, MARK, OLIV, PLAG, PULL, RIGHT, W, WRONG, arrow, card, cross, curve, dot, figure, grain, grid,  # noqa: F401
                     line, mark, page, panel, plot, powers, rect, ring, says, soft, tint, under, words)

PYROX, GARNET, MELT, DIOP = "#7A5230", "#B3261E", "#D97706", "#A97142"        # the colours of the volume: pyroxene brown, garnet red, melt orange
ONE, TWO, THREE = "#1D4ED8", "#B45309", "#0F766E"                             # three lines that are told apart
DARK, BRIGHT = "#3F3F46", "#A8A29E"


def _rows(name, folder):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(r for r in f if not r.startswith("#")))


RARE = {r["symbol"]: r for r in _rows("rare-earths.csv", "rare-earths")}
NUMBER = {s: int(r["z"]) for s, r in RARE.items()}
CHONDRITE = {s: float(r["chondrite_ppm"]) for s, r in RARE.items()}
RADIUS = {s: float(r["radius_8_pm"]) for s, r in RARE.items()}
BASALT = {r["sample"]: {k: float(v) for k, v in r.items() if k != "sample" and v} for r in _rows("nine-elements.csv", "basalts-leg-82")}

# partition coefficients, crystal over melt, means of Arth (1976): olivine, orthopyroxene, diopside, plagioclase, garnet
ARTH = {"Ce": (0.0069, 0.024, 0.070, 0.12, 0.028), "Nd": (0.0066, 0.033, 0.12, 0.081, 0.068), "Sm": (0.0066, 0.054, 0.18, 0.067, 0.29),
        "Eu": (0.0068, 0.054, 0.18, 0.34, 0.49), "Gd": (0.0077, 0.091, 0.19, 0.063, 0.97), "Yb": (0.014, 0.34, 0.16, 0.067, 11.5),
        "Lu": (0.016, 0.42, 0.13, 0.060, 11.9), "Sr": (0.014, 0.017, 0.12, 1.83, 0.012)}
ROCK = (0.57, 0.28, 0.15, 0.0, 0.0)                    # our mantle rock: olivine, orthopyroxene, diopside, plagioclase, garnet
START = 2.7                                            # its content of each rare earth, over the chondrite
SEVEN = ("Ce", "Nd", "Sm", "Eu", "Gd", "Yb", "Lu")
SIX = ("Ce", "Nd", "Sm", "Eu", "Yb", "Lu")             # the six that both basalts and the table of coefficients have


def bulk(e, rock=ROCK):
    return sum(x * d for x, d in zip(rock, ARTH[e]))


def with_garnet(g):
    """Our mantle rock with the share g of garnet, the other minerals scaled down."""
    return tuple((1 - g) * x for x in ROCK[:4]) + (g,)


def rich(F, D):
    """How many times richer than its rock a batch is."""
    return 1 / (D + F * (1 - D))


def batch(F, e, rock=ROCK, start=START):
    return start * rich(F, bulk(e, rock))


def kept(F, e, rock=ROCK, start=START):
    return bulk(e, rock) * batch(F, e, rock, start)


def over(sample, elements=None):
    """A basalt over the chondrite."""
    row = BASALT[sample]
    return {e: row[e] / CHONDRITE[e] for e in (elements or [s for s in RARE if s in row])}


def column(name):
    """A column of rare-earths.csv in ppm, over the chondrite."""
    return {s: float(r[name]) / CHONDRITE[s] for s, r in RARE.items() if r[name]}


def distance(model, stone):
    return math.sqrt(sum(math.log(model[e] / stone[e]) ** 2 for e in stone) / len(stone))


def pattern(c, box, ys, yticks, elements=SEVEN, ylabel="over the chondrite", faint=()):
    """The axes of a pattern: the elements in the order of their numbers, and powers of ten upwards."""
    x0, y0, x1, y1 = box
    lo, hi = math.log10(ys[0]), math.log10(ys[1])

    def at(e, v):
        return x0 + 0.35 + (x1 - x0 - 0.7) * (NUMBER[e] - 57) / 14, y0 + (y1 - y0) * (math.log10(v) - lo) / (hi - lo)

    for v in yticks:
        y = at("La", v)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, y, f"{v:g}", pos="left", gap=1.5)
    for s in elements:
        x = at(s, ys[0])[0]
        c.segment((x, y0), (x, y1), color="light", width=0.5, layer=BACK)
        words(c, x, y0 - 0.3, s, colour="mutedtext" if s in faint else "ink")
    c.path([(x0, y0), (x1 + 0.2, y0)], width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if ylabel:
        words(c, x0 - 0.3, y1 + 0.55, ylabel, pos="right", colour="mutedtext")
    return at


def trail(c, at, values, colour, sign=None, width=1.8, dash="solid", skip=()):
    """The line through a pattern, and its points when a sign (dot, mark or ring) is given."""
    pts = [at(e, v) for e, v in values.items() if e not in skip]
    c.path(pts, color=colour, width=width, dash=dash, layer=MAIN)
    if sign:
        for p in pts:
            sign(c, *p, colour)


assert abs(bulk("Ce") - 0.02115) < 1e-4 and abs(bulk("Yb") - 0.1272) < 1e-4
assert abs(batch(0.07, "Ce") - 30.1) < 0.05 and abs(kept(0.07, "Yb") - 1.82) < 0.01
assert abs(distance({e: batch(0.07, e) for e in SIX}, over("558-29-1", SIX)) - 0.146) < 0.001
