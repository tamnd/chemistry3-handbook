"""Shared by the figures of B2, Chapter 4: words, molecules by their middle, the ladder, the clusters and the numbers of the chapter.

    page(c, FULL, H)
    say(c, 2, 3, "acetate")                        # words with a strut
    d = mol(c, "lumiflavin", 6, 3, bond=0.6)       # a record of structures/ with its middle at (6, 3)
    s = Scale(1.0, 7.4, -0.6, 0.9)                 # s(E) is the height of a rung; the most negative one is at the top
    cubane(c, 9, 3)
"""

import math

import numpy as np
from _b2 import CARBON, ELECTRON, GIBBS, GREY, LABEL, PHOSPHATE, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, proton, tray
from _b2_map import Map
from _b2_numbers import BODY, LADDER, F, R
from _b2_plot import Plot, card, number, rect
from chb.figlib import FULL, Canvas, figure, molecules, tint

IRON, SULFUR, OXYGEN = "#C2570C", "#CA8A04", "#B91C1C"
SMALL = "footnotesize"
EPS = 6220.0                                       # L/(mol cm) for NADH at 340 nm
TENFOLD = 1000 * R * BODY * math.log(10) / F       # mV for a factor of ten and one electron at 37 °C
assert abs(TENFOLD - 61.54) < 0.01


def say(c, x, y, words, pos="center", color="ink", size="", gap=0):
    c.text((x, y), STRUT + words, pos=pos, color=color, size=size, gap=gap)


def lines(c, x, y, words, pos="center", color="ink", size="", line=0.42):
    """Lines of words with the middle of the first one at (x, y)."""
    for k, t in enumerate(words):
        say(c, x, y - k * line, t, pos, color, size)


def volts(e, digits=2):
    """A potential as the text writes it, with a sign."""
    return ("$-$" if e < 0 else "+") + f"{abs(e):.{digits}f} V"


def mol(c, name, x, y, bond=0.62, **kw):
    """The record structures/<name>.yaml with the middle of its box at (x, y)."""
    m = molecules.structure(f"structures/{name}.yaml")
    trial = Canvas()
    molecules.skeletal(trial, m, (0, 0), bond=bond, **kw)
    x0, x1, y0, y1 = trial.bbox()
    return molecules.skeletal(c, m, (x - (x0 + x1) / 2, y - (y0 + y1) / 2), bond=bond, **kw)


def state(c, record, k, x, y, **kw):
    """The state k of a mechanism with its left side at x and its middle at y. Gives the drawing, and a function from the number of an
    atom in the record to its place."""
    d = molecules._place(c, x, y, lambda cc, p: molecules.state(cc, record, k, p, **kw))
    index = record.states[k - 1].index
    return d, lambda n: d.atom(index[n] + 1)


def pair(c, p, q, at=0.5, long=0.2):
    """Two blue dots, a pair of electrons, across the line from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    m, v = p + at * (q - p), np.array([-u[1], u[0]])
    for s in (-1, 1):
        electron(c, *(m + s * 0.5 * long * v), 0.075)


def ring(c, x, y, r=0.5, words="", full=False, turn=90):
    """The working ring as a hexagon with a corner at the top."""
    pts = [(x + r * math.cos(math.radians(turn + 60 * k)), y + r * math.sin(math.radians(turn + 60 * k))) for k in range(6)]
    c.polygon(pts, fill=tint(ELECTRON, 0.86) if full else "white", color=ELECTRON, width=1.4)
    if words:
        c.text((x, y), STRUT + words, gap=0)
    return pts


def rest(c, d, n, words=r"\mathrm{R}"):
    """Letters at the end of the short line that stands for the rest of a molecule."""
    i = n - 1
    j = d.mol._near(i)[0]
    u = (d.at[i] - d.at[j]) / np.linalg.norm(d.at[i] - d.at[j])
    c.label(d.at[i] + u * (0.13 + 0.05 * abs(u[0])), words, pos="center")


def bend(c, p, q, h, color="ink", width=1.0, dash="solid", n=24, arrow="->"):
    """A curved arrow from p to q. h is how far its middle stands to the left of the straight line."""
    (x0, y0), (x1, y1) = p, q
    long = math.dist(p, q)
    mx, my = (x0 + x1) / 2 - 2 * h * (y1 - y0) / long, (y0 + y1) / 2 + 2 * h * (x1 - x0) / long
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1)
           for t in (k / n for k in range(n + 1))]
    c.path(pts, color=color, width=width, dash=dash, arrow=arrow)


def electron(c, x, y, r=0.09):
    c.circle((x, y), r, fill=ELECTRON, color=ELECTRON, width=0.6)


def ball(c, x, y, colour, r=0.3, words=""):
    c.circle((x, y), r, fill=tint(colour, 0.35), color=colour, width=1.1)
    if words:
        c.text((x, y), words, gap=0)


class Scale:
    """The upright scale of the ladder: the height of a potential, with a at the top and b at the bottom."""

    def __init__(self, low, high, a, b):
        self.low, self.high, self.a, self.b = low, high, a, b

    def __call__(self, e):
        return self.high - (e - self.a) / (self.b - self.a) * (self.high - self.low)


# the corners of a cube seen a little from the right and from above: iron and sulfur take turns
def corners(x, y, a=1.5, dx=0.62, dy=0.42):
    """The eight corners as (place, is it iron, is it in front)."""
    out = []
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1):
                out.append(((x + (i - 0.5) * a + (k - 0.5) * dx, y + (j - 0.5) * a + (k - 0.5) * dy), (i + j + k) % 2 == 0, k == 0, (i, j, k)))
    return out


def cubane(c, x, y, a=1.5, r=0.24, outer=True):
    """The cluster 4Fe-4S. outer draws the sulfur atoms of the four cysteines."""
    pts = corners(x, y, a, 0.41 * a, 0.28 * a)
    at = {k: p for p, _, _, k in pts}
    for p, iron, front, (i, j, k) in sorted(pts, key=lambda q: q[2]):
        for other in ((1 - i, j, k), (i, 1 - j, k), (i, j, 1 - k)):
            if other > (i, j, k):
                c.segment(p, at[other], color=GREY, width=1.4 if front else 0.9)
    for p, iron, front, (i, j, k) in sorted(pts, key=lambda q: q[2]):
        if iron and outer:
            u = np.array([(i - 0.5) * a + (k - 0.5) * 0.41 * a, (j - 0.5) * a + (k - 0.5) * 0.28 * a])
            u = np.array([0.1, 1.0]) if front and i and j else u / np.linalg.norm(u)      # else it would hide the corner behind it
            q = np.asarray(p) + 0.62 * a * u
            c.segment(p, tuple(q), color=GREY, width=1.2)
            ball(c, *q, SULFUR, 0.8 * r)
        ball(c, *p, IRON if iron else SULFUR, r)


__all__ = ["BODY", "CARBON", "ELECTRON", "EPS", "FULL", "GIBBS", "GREY", "IRON", "LABEL", "LADDER", "Map", "OXYGEN", "PHOSPHATE", "PROTON", "RIGHT", "SMALL", "STRUT", "SULFUR", "TENFOLD",
           "WRONG", "Canvas", "F", "Plot", "R", "Scale", "ball", "bend", "card", "corners", "cross", "cubane", "electron", "figure", "hook", "lines", "mol", "molecules", "np",
           "number", "page", "pair", "proton", "rect", "rest", "ring", "say", "state", "tint", "tray", "volts"]
