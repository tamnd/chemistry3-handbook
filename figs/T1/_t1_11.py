"""Shared by the figures of T1, Chapter 11: the rounds of the ammonia loop, a pair of scissors, boxes in a flow sheet with their
streams, and the staircase between two lines. All in centimetres. The numbers of the loop are those of Table E (_t1_numbers.LOOP):
a fifth reacts in one pass, and 1 part of 40 leaves at the split.
"""

import math

from _t1 import GREY, MARK, ROUND, arrow, tint, words
from _t1_05 import NH3, S, block

REACT = "#1F5FBF"                    # nitrogen and hydrogen together
ARGON = "#8F5B00"
RED = "#D9480F"                      # the scissors, and what the reader has to look at
FEED = (99.0, 1.0)                   # mol of reactants and of argon in the fresh gas
KEEP = (0.8 * 0.975, 0.975)          # what one round leaves of an error
END = (351.0, 39.0)


def once(state):
    """One round: what comes back when `state` = (reactants, argon) is guessed."""
    return tuple(k * (f + v) for k, f, v in zip(KEEP, FEED, state))


def rounds(n, start=(0.0, 0.0)):
    """The guesses 0, 1, ... n."""
    out = [tuple(start)]
    for _ in range(n):
        out.append(once(out[-1]))
    return out


assert all(abs(a - b) < 1e-9 for a, b in zip(once(END), END))
assert abs(S[7]["N2"] + S[7]["H2"] - END[0]) < 1e-9 and abs(S[7]["Ar"] - END[1]) < 1e-9
_r = rounds(200)
assert [round(_r[k][0], 1) for k in (1, 2, 5, 10, 20)] == [77.2, 137.5, 249.7, 321.7, 348.6]
assert all(abs(_r[k][1] - v) < 0.0051 for k, v in ((1, 0.98), (2, 1.93), (5, 4.64), (10, 8.72), (200, 38.75)))


def plant(feed=100.0, share=0.2, out=0.025, argon=0.01):
    """The end of all rounds for other numbers of the plant: (ammonia, recycle, percent of argon before the reactor)."""
    r = feed * (1 - argon) / (1 - (1 - out) * (1 - share))
    g = feed * argon / out
    return share * r / 2, (1 - out) * ((1 - share) * r + g), 100 * g / (r + g)


assert [round(v, 1) for v in plant()] == [45.0, 390.0, 8.2]
BASE = dict(feed=100.0, share=0.2, out=0.025, argon=0.01)
SCREW = {k: tuple(100 * (b / a - 1) for a, b in zip(plant(), plant(**{k: 1.1 * v}))) for k, v in BASE.items()}
assert [[round(v, 1) for v in SCREW[k]] for k in ("share", "out", "argon")] == [[1.0, -9.4, 8.1], [-0.9, -2.0, -7.6], [-0.1, 0.9, 9.2]]


def scissors(c, x, y, turn=90, s=1.0, colour=RED):
    """An open pair of scissors that cuts at (x, y). turn is the direction in which it points, in degrees."""
    a = math.radians(turn)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(f, g):
        return x + s * (f * u[0] + g * n[0]), y + s * (f * u[1] + g * n[1])

    for k in (1, -1):
        c.path([at(-0.42, -0.02 * k), at(0.24, 0.17 * k), at(-0.3, 0.06 * k)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.45), layer=MARK)
        c.path([at(-0.36, 0.0), at(-0.62, -0.13 * k)], color=colour, width=1.8, layer=MARK)
        c.circle(at(-0.78, -0.2 * k), 0.15 * s, color=colour, width=1.8, layer=MARK)
    c.circle(at(-0.36, 0), 0.035 * s, color=colour, width=0.8, fill="white", layer=MARK)


def badge(c, x, y, text, colour=RED, r=0.25):
    """A number in a circle."""
    c.circle((x, y), r, color=colour, width=1.3, fill="white", layer=MARK)
    words(c, x, y, str(text), colour=colour)


def ring(c, x, y, names, rx=1.3, ry=0.95, w=1.15, h=0.62, colour=GREY):
    """Four boxes in a loop, clockwise from the upper left corner."""
    at = [(x - rx, y + ry), (x + rx, y + ry), (x + rx, y - ry), (x - rx, y - ry)]
    for (p, q), t in zip(at, names):
        block(c, p, q, t, w, h, colour)
    arrow(c, [(x - rx + w / 2, y + ry), (x + rx - w / 2, y + ry)])
    arrow(c, [(x + rx, y + ry - h / 2), (x + rx, y - ry + h / 2)])
    arrow(c, [(x + rx - w / 2, y - ry), (x - rx + w / 2, y - ry)])
    arrow(c, [(x - rx, y - ry + h / 2), (x - rx, y + ry - h / 2)])
    return at


def mill(c, xs, y1, y2, y3, w=1.55, h=0.95, names=True, over=0.85):
    """The mill for old paper: A to E in a row to the right, F, G, I, J in a row back to the left, H under F and G. xs are the
    five middles of the upper row. Gives the middles of the boxes."""
    what = dict(A="shred", B="soak", C="sieve", D="thicken", E="blend", F="spread", G="press", H="tank", I="dry", J="wind")
    at = {k: (x, y1) for k, x in zip("ABCDE", xs)} | {k: (x, y2) for k, x in zip("FGIJ", xs[::-1])}
    at["H"] = ((at["F"][0] + at["G"][0]) / 2, y3)
    for k, (x, y) in at.items():
        block(c, x, y, [k, what[k]] if names else "", w, h, line=0.38)
    v, u = w / 2, h / 2
    arrow(c, [(at["A"][0] - v - 0.55, y1), (at["A"][0] - v, y1)])
    for p, q in ("AB", "BC", "CD", "DE"):
        arrow(c, [(at[p][0] + v, y1), (at[q][0] - v, y1)])
    arrow(c, [(at["D"][0], y1 + u), (at["D"][0], y1 + over), (at["B"][0], y1 + over), (at["B"][0], y1 + u)], "round")
    arrow(c, [(at["E"][0], y1 - u), (at["F"][0], y2 + u)])
    d = 0.2 * h
    arrow(c, [(at["F"][0] - v, y2 + d), (at["G"][0] + v, y2 + d)])
    for p, q in ("GI", "IJ"):
        arrow(c, [(at[p][0] - v, y2), (at[q][0] + v, y2)])
    arrow(c, [(at["J"][0] - v, y2), (at["J"][0] - v - 0.55, y2)], colour=NH3)
    arrow(c, [(at["F"][0], y2 - u), (at["F"][0], y3), (at["H"][0] + v, y3)])
    arrow(c, [(at["G"][0], y2 - u), (at["G"][0], y3), (at["H"][0] - v, y3)])
    arrow(c, [(at["H"][0], y3 + u), (at["H"][0], y2 - d), (at["F"][0] - v, y2 - d)], "round")
    return at


def stairs(c, at, g, x, n, colour=ROUND, width=1.3, ground=0.0, tip=False):
    """The staircase of n rounds from the guess x: up to the line g, across to the line of equal numbers. Gives the last guess."""
    pts = [(x, ground)]
    for _ in range(n):
        pts += [(x, g(x)), (g(x), g(x))]
        x = g(x)
    c.path([at(*p) for p in pts], color=colour, width=width, arrow="->" if tip else "")
    return x


def grid(c, x0, top, widths, height, rows, head=None, colours=None, tints=None):
    """A small table with its upper left corner at (x0, top). rows are lists of strings. tints colours cells {(row, column): colour}."""
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    y = top
    if head:
        for j, t in enumerate(head):
            words(c, (xs[j] + xs[j + 1]) / 2, y - height / 2, t, colour="mutedtext")
        y -= height
    c.segment((xs[0], y), (xs[-1], y), width=0.9)
    for i, row in enumerate(rows):
        for j, t in enumerate(row):
            if (i, j) in (tints or {}):
                c.path([(xs[j], y - height), (xs[j + 1], y - height), (xs[j + 1], y), (xs[j], y)], closed=True, color=None, fill=tint(tints[i, j], 0.75), layer=0)
            if t:
                words(c, (xs[j] + xs[j + 1]) / 2, y - height / 2, t, colour=(colours or {}).get(j, "ink"))
        y -= height
    c.segment((xs[0], y), (xs[-1], y), width=0.9)
    return y


__all__ = ["ARGON", "BASE", "END", "FEED", "KEEP", "NH3", "REACT", "RED", "ROUND", "S", "SCREW", "badge", "block", "grid", "mill", "once", "plant", "ring", "rounds", "scissors", "stairs"]
