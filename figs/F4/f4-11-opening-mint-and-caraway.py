"""F4, Chapter 11, fig:han-opening. Leaves of spearmint and seeds of caraway, each with the molecule that gives most of the smell."""

import math

import numpy as np
from _f4_11 import letter, note, page
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules, tint

COLOURS = "real"


def leaf(c, o, a, size, fill="#6FA45A"):
    """A leaf of mint: an oval with teeth on its edge, one rib in the middle and pairs of ribs at the sides."""
    o, u = np.asarray(o, float), np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
    n = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, 91)
    w = 0.36 * np.sin(np.pi * t ** 0.8) ** 0.9 * (1 + 0.07 * np.abs(np.sin(11 * np.pi * t)))
    up = [o + size * (x * u + y * n) for x, y in zip(t, w)]
    down = [o + size * (x * u - y * n) for x, y in zip(t, w)]
    c.path(up + down[::-1], closed=True, fill=fill, color="#2F5D2A", width=0.8)
    c.segment(o - 0.18 * size * u, o + 0.95 * size * u, color="#2F5D2A", width=1.0)
    for x in (0.18, 0.34, 0.5, 0.66):
        y = 0.27 * math.sin(math.pi * x ** 0.8)
        for s in (-1, 1):
            c.path([o + size * (x * u), o + size * ((x + 0.1) * u + 0.55 * s * y * n), o + size * ((x + 0.17) * u + s * y * n)], color="#2F5D2A", width=0.5)


def seed(c, o, a, size=0.62):
    """A caraway seed: a brown sickle with light ribs."""
    o = np.asarray(o, float)
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))

    def at(x, y):
        return o + size * np.array([ca * x - sa * y, sa * x + ca * y])

    t = np.linspace(-1, 1, 31)
    bow = 0.22 * (1 - t ** 2)
    w = 0.17 * (1 - t ** 2) ** 0.6
    c.path([at(x, b + v) for x, b, v in zip(t, bow, w)] + [at(x, b - v) for x, b, v in zip(t[::-1], bow[::-1], w[::-1])],
           closed=True, fill="#7A5230", color="#3F2A17", width=0.7)
    for k in (-0.45, 0.45):
        c.path([at(x, b + k * v) for x, b, v in zip(t, bow, w)], color="#D9BC93", width=0.7)


@figure("f4-11-opening-mint-and-caraway", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left: three leaves of spearmint, and the skeletal formula of carvone with a broken wedge. Right: caraway seeds, and the "
            "same skeletal formula with a full wedge. No other line differs.")
def opening(c):
    page(c, FULL, 2.6)
    for x0, colour in ((0.0, "#6FA45A"), (6.85, "#C9A26B")):
        c.rounded_rect(x0 + 0.05, 0.05, x0 + 6.55, 6.5, 0.12, color=None, fill=tint(colour, 0.86), layer=0)
    leaf(c, (1.5, 3.55), 128, 1.75, "#7DB266")
    leaf(c, (1.62, 3.45), 52, 1.75)
    leaf(c, (1.55, 3.7), 90, 2.0, "#8CBF73")
    c.path([(1.55, 3.4), (1.6, 2.9), (1.55, 2.35)], color="#2F5D2A", width=1.8, smooth=True)
    for x, y, a in ((7.75, 5.2, 20), (8.8, 5.45, -35), (8.2, 4.5, 75), (9.1, 4.35, 10), (7.6, 3.75, -50), (8.55, 3.55, 40), (9.35, 3.15, -20),
                    (7.95, 2.85, 5), (9.3, 5.0, 60), (8.75, 2.55, 65)):
        seed(c, (x, y), a)
    r, s = molecules.structure("structures/carvone-r.yaml"), molecules.structure("structures/carvone-s.yaml")
    assert (letter(r, 5), letter(s, 5)) == ("R", "S") and r.xy == s.xy and r.formula == s.formula == "C10H14O"
    skeleton(c, r, (4.85, 3.95), 0.72)
    skeleton(c, s, (11.7, 3.95), 0.72)
    for x, one, two in ((3.3, "leaves of spearmint", "(R)-carvone"), (10.15, "seeds of caraway", "(S)-carvone")):
        note(c, (x, 1.05), rf"\textbf{{{one}}}", "ink")
        note(c, (x, 0.55), rf"\emph{{{two[1]}}}".join(("(", two[2:])))
