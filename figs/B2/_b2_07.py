"""Shared by the figures of B2, Chapter 7: words, a frame for curves, molecules by their middle, and the way of the carbon atoms.

    page(c, FULL, H)
    say(c, 2, 3, "acetyl group")                    # words with a strut
    d = mol(c, "succinate", 6, 3, bond=0.6)         # a record of structures/ with its middle at (6, 3)
    f = Frame(c, (0, 9), (0, 1), (1.5, 1, 12, 6))   # f(x, y) is a point of the page
    after(3)                                        # the shares of the places at the end of turn 3
"""

import math

from chb.figlib import FULL, Canvas, figure, molecules, tint

from _b2 import (CARBON, ELECTRON, GIBBS, GREY, LABEL, PHOSPHATE, PROTON, RIGHT, STRUT, WRONG, adp, atp, books, carbon, cross, hook, page,
                 phosphate, proton, tray)

ACCENT = "#0F6868"
SULFUR = "#A16207"
COA = r"\textsf{CoA}"
SMALL = "footnotesize"


def say(c, x, y, words, pos="center", color="ink", size="", gap=0):
    c.text((x, y), STRUT + words, pos=pos, color=color, size=size, gap=gap)


def lines(c, x, y, words, pos="center", color="ink", size="", line=0.42):
    """Lines of words with the middle of the first one at (x, y)."""
    for k, t in enumerate(words):
        say(c, x, y - k * line, t, pos, color, size)


def mol(c, name, x, y, bond=0.62, coa=None, **kw):
    """The record structures/<name>.yaml with the middle of its box at (x, y). coa is the number of a CH3 on sulfur: the letters CoA
    stand at this end of the line."""
    m = molecules.structure(f"structures/{name}.yaml")
    trial = Canvas()
    molecules.skeletal(trial, m, (0, 0), bond=bond, **kw)
    x0, x1, y0, y1 = trial.bbox()
    d = molecules.skeletal(c, m, (x - (x0 + x1) / 2, y - (y0 + y1) / 2), bond=bond, **kw)
    if coa:
        s = next(n for n in range(1, len(d.at) + 1) if n != coa and abs(math.dist(d.atom(n), d.atom(coa)) - bond) < 0.01 * bond)
        right = d.atom(coa)[0] > d.atom(s)[0]
        c.text(tuple(d.atom(coa)), STRUT + COA, pos="right" if right else "left", gap=1)
    return d


def thick(c, d, m, n, color=LABEL, width=3.2):
    """One bond of a drawing, thick and in a colour."""
    a, b = d.atom(m), d.atom(n)
    c.segment(tuple(a + 0.08 * (b - a)), tuple(b - 0.08 * (b - a)), color=color, width=width)


def ring(c, p, r=0.24, color=LABEL, width=1.3):
    c.circle(tuple(p), r, color=color, width=width)


def bend(c, p, q, h, color="ink", width=1.0, dash="solid", n=24, arrow="->"):
    """A curved arrow from p to q. h is how far its middle stands to the left of the straight line."""
    (x0, y0), (x1, y1) = p, q
    long = math.dist(p, q)
    mx, my = (x0 + x1) / 2 - 2 * h * (y1 - y0) / long, (y0 + y1) / 2 + 2 * h * (x1 - x0) / long
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1)
           for t in (k / n for k in range(n + 1))]
    c.path(pts, color=color, width=width, dash=dash, arrow=arrow)


def road(c, x, y, r, a0, a1, color="ink", width=1.4, arrow="->", dash="solid", n=30):
    """A part of a circle around (x, y) from the angle a0 to a1, in degrees, with an arrow at its end."""
    c.path([(x + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)],
           color=color, width=width, arrow=arrow, dash=dash)


def polar(x, y, r, a):
    return x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))


class Frame:
    """A frame for curves: f(x, y) is the point of the page for a value."""

    def __init__(self, c, xs, ys, box):
        self.c, self.xs, self.ys, self.box = c, xs, ys, box

    def __call__(self, x, y):
        a, b, u, v = self.box
        return a + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (u - a), b + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (v - b)

    def axes(self, xticks, yticks, xname, yname, grid=True):
        c, (a, b, u, v) = self.c, self.box
        for y in yticks:
            p = self(self.xs[0], y[0] if isinstance(y, tuple) else y)
            if grid and p[1] > b + 0.01:
                c.segment(p, (u, p[1]), color="#D5D9DE", width=0.5)
            say(c, p[0] - 0.12, p[1], y[1] if isinstance(y, tuple) else f"{y:g}", "left", size=SMALL)
        for x in xticks:
            p = self(x, self.ys[0])
            c.segment(p, (p[0], p[1] - 0.09), width=0.7)
            say(c, p[0], b - 0.32, f"{x:g}", size=SMALL)
        c.arrow((a, b), (u + 0.3, b), width=0.9)
        c.arrow((a, b), (a, v + 0.3), width=0.9)
        say(c, u + 0.3, b - 0.75, xname, "left", "mutedtext")
        say(c, a - 0.6, v + 0.62, yname, "right", "mutedtext")


# the way of the atoms: the row is (carbon beside the C=O end, C=O, CH2, last), and each place holds the share of the molecules whose
# label is there. One turn: the row 1, 2, 3, 4 with the guests M and C becomes 3, 2, M, C, and in one half of the cases C, M, 2, 3.
def turn(row, guests=(0.0, 0.0)):
    one, two, three, four = row
    m, k = guests
    new = (three, two, m, k)
    return tuple((a + b) / 2 for a, b in zip(new, reversed(new), strict=True))


def after(n, atom="M"):
    """The shares of the four places at the end of turn n (n = 1, 2 ...) for one labelled atom of the acetyl group, M (CH3) or C (C=O)."""
    row = turn((0, 0, 0, 0), (1, 0) if atom == "M" else (0, 1))
    for _ in range(n - 1):
        row = turn(row)
    return row


assert [sum(after(n)) for n in (1, 2, 3, 4)] == [1, 1, 0.5, 0.25] and [sum(after(n, "C")) for n in (1, 2)] == [1, 0]

__all__ = ["ACCENT", "CARBON", "COA", "ELECTRON", "FULL", "GIBBS", "GREY", "LABEL", "PHOSPHATE", "PROTON", "RIGHT", "SMALL", "SULFUR", "WRONG",
           "Canvas", "Frame", "adp", "after", "atp", "bend", "books", "carbon", "cross", "figure", "hook", "lines", "mol", "molecules", "page",
           "phosphate", "polar", "proton", "ring", "road", "say", "thick", "tint", "tray", "turn"]
