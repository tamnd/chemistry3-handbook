"""A1, Chapter 2, fig:sep-mask. Fluoride hides aluminium: without it, with it, and the ion with six fluorides at the corners of an octahedron."""

import math

import numpy as np
from _a1_02 import ANALYTE, MATRIX, STRUT, TITRANT, W, WATER, box, lines, page, tint

from chb.figlib import FULL, figure

H = 2.6
F_INK = "#0F6868"


@figure("a1-02-mask-over-aluminium", size=(FULL, H), aspect="auto", kind="particles",
        alt="(a) A solution with a blue ball, iron, and a grey square, aluminium; an open ring, the partner, holds each of them. (b) The aluminium has six small green balls, fluoride, around it "
            "and no partner; the iron still has its partner. (c) The ion in space: aluminium in the middle, one fluoride at each corner of an octahedron.")
def mask(c):
    page(c, FULL, H)
    s = W / 3
    for i in (0, 1):
        x = i * s + 0.25
        box(c, x, 1.4, x + 3.95, 5.5, fill=WATER, color="#5B86B8", width=1.0)
        for u, v, turn in ((1.05, 4.5, 20), (2.9, 2.4, 200)):
            c.circle((x + u, v), 0.24, n=30, fill=ANALYTE, color=None)
            c.arc((x + u, v), 0.44, 35 + turn, 325 + turn, color=TITRANT, width=3.2)
        for u, v, turn in ((2.85, 4.3, 120), (1.1, 2.5, 300)):
            a = 0.19
            c.polygon([(x + u - a, v - a), (x + u + a, v - a), (x + u + a, v + a), (x + u - a, v + a)], fill=MATRIX, color=None)
            if i == 0:
                c.arc((x + u, v), 0.44, 35 + turn, 325 + turn, color=TITRANT, width=3.2)
            else:
                for k in range(6):
                    t = math.radians(60 * k + 30)
                    c.circle((x + u + 0.46 * math.cos(t), v + 0.46 * math.sin(t)), 0.17, n=24, fill=tint(F_INK, 0.35), color=F_INK, width=0.9)
        if i:
            for u, v, turn in ((2.0, 3.4, 60), (0.5, 3.5, 0)):
                c.arc((x + u, v), 0.3, 35 + turn, 325 + turn, color=TITRANT, width=2.4)
    lines(c, 0.5 * s, 0.75, ("(a) both are taken",))
    lines(c, 1.5 * s, 0.75, ("(b) only iron is taken",))
    x, y = 2.5 * s + 0.1, 3.4
    ax = [np.array(v) for v in ((1.35, -0.32), (0.62, 0.55), (0.0, 1.55))]
    ends = [t * a for a in ax for t in (1, -1)]
    for i in range(6):
        for j in range(i + 1, 6):
            if j != i + 1 or i % 2:
                c.segment((x + ends[i][0], y + ends[i][1]), (x + ends[j][0], y + ends[j][1]), color="light", width=0.8)
    for e in ends:
        c.segment((x, y), (x + e[0], y + e[1]), color="#4B5563", width=2.0)
    for e in ends:
        c.circle((x + e[0], y + e[1]), 0.3, n=30, fill=tint(F_INK, 0.35), color=F_INK, width=1.0)
        c.text((x + e[0], y + e[1]), r"\small\sffamily F", color="white")
    c.circle((x, y), 0.36, n=34, fill=MATRIX, color="#374151", width=1.0)
    c.text((x, y), r"\small\sffamily Al", color="white")
    lines(c, 2.5 * s, 0.75, ("(c) the hidden ion, $\\ce{AlF6^3-}$",))
    c.circle((1.5, 0.22), 0.12, n=20, fill=ANALYTE, color=None)
    c.text((1.7, 0.22), STRUT + "iron", pos="right", color="mutedtext")
    c.polygon([(3.3, 0.12), (3.5, 0.12), (3.5, 0.32), (3.3, 0.32)], fill=MATRIX, color=None)
    c.text((3.6, 0.22), STRUT + "aluminium", pos="right", color="mutedtext")
    c.arc((6.2, 0.22), 0.13, 35, 325, color=TITRANT, width=2.0)
    c.text((6.4, 0.22), STRUT + "partner", pos="right", color="mutedtext")
    c.circle((8.5, 0.22), 0.12, n=20, fill=tint(F_INK, 0.35), color=F_INK, width=0.8)
    c.text((8.7, 0.22), STRUT + "fluoride", pos="right", color="mutedtext")
