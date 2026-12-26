"""Shared by the figures of F7, Chapter 12: octahedra that lose moves, curves of an energy over a shift, and rows on their way to a smaller box.

    six(c, v, pull(0.12), other=(0,))                      # an octahedron pulled along z, with another ligand at the place z
    left(pull(0.12))                                       # 16, the number of moves that leave these places as a whole
    way("Oh", "T1u", "D4h")                                # {"A2u": 1, "Eu": 1}
    p = plot(c, (1, 1), (5, 4), (-1, 1), (-0.5, 1))        # p(q, energy) is a point of the page

A view is v = (turn, tilt, scale, at), with x to the reader, y to the right and z up. The order of the six places is z, -z, x, -x, y, -y, as in
Chapter 11. Every number of moves is counted, every row comes from _f7_groups.py, and every curve is computed from its formula.
"""

import csv
import math
from pathlib import Path

from _f7 import group
from _f7_11 import DARK, EIGHT, GREEN, MIRROR, NAME, PAPER, RIGHT, SIX, TURN, VIOLET, WARM, WARM_EDGE, WRONG, M, act, ball, balls, bond, colour, cross, d_cloud, edges, fall, hook, page
from _f7_11 import paint, polar, row, shelf, small_row, spot3, square, sticks, strength, tie, tint
from _f7_groups import CLASS, GROUP, HEAD, ROWS, vibrations

DATA = Path(__file__).resolve().parents[2] / "data" / "F7"
GREY = "#94A3B8"
OTHER, OTHER_EDGE = "#86EFAC", "#15803D"                 # the ligand that is another one
BLUE = "#7DB8E8"                                         # the solution of copper
TILTED = {("Td", "C3v"): ("E", "C3", "sd"), ("Oh", "D3"): ("E", "C3", "C2'")}


def pull(q):
    """The six places with the pattern long along z: two steps out on z and one step in for the four others."""
    return tuple(tuple(x * (1 + (2 * q if p[2] else -q)) for x in p) for p in SIX)


def left(places, kinds=None):
    """How many of the 48 moves carry the places into themselves, each to a place of its own kind."""
    kinds = kinds or [0] * len(places)

    def goes(m, p, k):
        return any(k == j and math.dist(act(m, p), q) < 1e-6 for q, j in zip(places, kinds, strict=True))
    return sum(all(goes(m, p, k) for p, k in zip(places, kinds, strict=True)) for m in GROUP["Oh"])


def way(big, name, small):
    """What a row of the big box becomes in the small one: its characters for the moves that are left, taken apart."""
    if (big, small) in TILTED:                           # the axis of the small box is not the axis z of the big one
        return fall(small, [ROWS[big][name][[w for _, w in HEAD[big]].index(k)] for k in TILTED[big, small]])
    value = {_key(m): x for moves, x in zip(CLASS[big], ROWS[big][name], strict=True) for m in moves}
    return fall(small, lambda m: value[_key(m)])


def _key(m):
    return tuple(round(x) for r in m for x in r)


def six(c, v, places=SIX, r=0.15, other=(), far=(), rim=False, width=1.8):
    """The parts of an octahedron: other are the numbers of the places with another ligand, far those with a ring round the ball."""
    out = (edges(c, v) if rim else []) + sticks(c, v, places, metal=False, width=width)
    for k, p in enumerate(places):
        out += ball(c, v, p, r, fill=OTHER if k in other else WARM, edge=OTHER_EDGE if k in other else WARM_EDGE, ring=TURN if k in far else None)
    return out + ball(c, v, (0, 0, 0), r * 1.1, fill="#94A3B8", edge=DARK)


def plot(c, low, high, xs, ys, xword="", yword="", cross_at=0.0, ink="muted"):
    """Two axes with arrows. low and high are corners of the page in centimetres, xs and ys the ends of the scales. Gives the function to the page."""
    def p(x, y):
        return low[0] + (high[0] - low[0]) * (x - xs[0]) / (xs[1] - xs[0]), low[1] + (high[1] - low[1]) * (y - ys[0]) / (ys[1] - ys[0])
    c.arrow(p(xs[0], cross_at), p(xs[1], cross_at), color=ink, width=0.9)
    if xword:
        c.label((high[0] + 0.1, p(0, cross_at)[1]), xword, pos="right", gap=0, size="small")
    if yword:
        c.arrow(p(0, ys[0]), p(0, ys[1]), color=ink, width=0.9)
        c.label((p(0, 0)[0], high[1] + 0.25), yword, pos="center", size="small")
    return p


def line(c, p, f, lo, hi, color=TURN, width=2.0, dash="solid", n=121):
    """The curve of f between lo and hi, on the axes p."""
    c.path([p(lo + (hi - lo) * k / (n - 1), f(lo + (hi - lo) * k / (n - 1))) for k in range(n)], color=color, width=width, dash=dash)


def marble(c, at, r=0.13, color=WRONG):
    """The ball that shows where a shape is on its curve. It lies on the curve and not in it."""
    c.circle((at[0], at[1] + r), r, fill=color, color="white", width=0.6)


def names(d):
    """Some rows as TeX, with a plus sign between them: A1g + B1g."""
    return " + ".join((str(k) if k > 1 else "") + row(r) for r, k in d.items())


def crystals():
    """The three distances of the six double salts, from the lowest to the highest number of d electrons: (metal, d, [pm, pm, pm])."""
    out = {}
    with open(next((DATA / "six-distances" / "extract").glob("*.csv")), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["crystal"] == "double salt":
                out.setdefault((r["metal"], int(r["d"])), []).append(float(r["pm"]))
    return [(m, d, sorted(x)) for (m, d), x in sorted(out.items(), key=lambda t: t[0][1])]


def check():
    assert [left(SIX, [int(k in s) for k in range(6)]) for s in ((0,), (0, 1), (0, 2), (0, 2, 4), (0, 1, 2))] == [8, 16, 4, 6, 4]
    assert left(SIX) == 48 and left(pull(0.1)) == 16
    assert way("Oh", "Eg", "D4h") == {"A1g": 1, "B1g": 1} and way("Oh", "T2g", "D4h") == {"B2g": 1, "Eg": 1} and way("Oh", "T1u", "D4h") == {"A2u": 1, "Eu": 1}
    assert way("Oh", "T2u", "C4v") == {"B1": 1, "E": 1} and way("Td", "T2", "C3v") == {"A1": 1, "E": 1}
    assert way("Oh", "Eg", "D3") == {"E": 1} and way("Oh", "T1u", "D3") == {"A2": 1, "E": 1} and way("Oh", "T2g", "Td") == {"T2": 1}
    print("the ways down of Chapter 12: checked")


__all__ = [
    "BLUE", "CLASS", "DARK", "EIGHT", "GREEN", "GREY", "GROUP", "HEAD", "MIRROR", "NAME", "OTHER", "OTHER_EDGE", "PAPER", "RIGHT", "ROWS", "SIX", "TURN", "VIOLET", "WARM", "WARM_EDGE", "WRONG", "M",
    "act", "ball", "balls", "bond", "colour", "cross", "crystals", "d_cloud", "edges", "fall", "group", "hook", "left", "line", "marble", "names", "page", "paint", "plot", "polar", "pull", "row",
    "shelf", "six", "small_row", "spot3", "square", "sticks", "strength", "tie", "tint", "vibrations", "way"]

if __name__ == "__main__":
    check()
