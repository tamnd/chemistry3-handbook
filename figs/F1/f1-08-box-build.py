"""F1, Chapter 8, fig:vec-box-build. The strings, the test card and the finished box."""

import itertools
import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage, between

from chb.figlib import FULL, figure

ENDS = [(-1, -1, 1), (1, 1, 1), (1, -1, -1), (-1, 1, -1)]
assert {round(between(p, q), 2) for p, q in itertools.combinations(ENDS, 2)} == {109.47}
assert abs(2 * math.degrees(math.atan(297 / 210)) - 109.47) < 0.01


@figure("f1-08-box-build", size=(FULL, 2.35), panels=3, kind="apparatus",
        alt="Left: two strings that cross and are tied at their middles. Middle: a sheet of paper with both diagonals; the wide angle where they "
            "cross, 109.5 degrees, is coloured near its point. Right: an open cube with a knot in the middle, four strings to four corners, and a card between the two upper strings.")
def box_build(strings, sheet, box):
    c = strings
    c.fixed = 1.0
    t = np.linspace(-1, 1, 41)
    for sign, colour in ((1, FIRST), (-1, SECOND)):
        pts = [(1.35 * x, sign * (1.0 * x + 0.12 * math.sin(3 * x))) for x in t]
        for p, q in itertools.pairwise(pts):
            c.segment(p, q, color=colour, width=2.2)
    c.circle((0, 0), 0.13, fill="ink", color="ink")
    c.text((1.1, 0), "one knot", pos="center")
    c.view(-1.7, 1.7, -1.6, 1.6)
    c.caption = "2 strings of 35 cm"

    c = sheet
    c.fixed = 1.0
    w, h = 1.45, 1.45 / math.sqrt(2)
    c.polygon([(-w, -h), (w, -h), (w, h), (-w, h)], fill="white", color="ink", width=1.4)
    c.segment((-w, -h), (w, h), color="muted", width=1.0)
    c.segment((-w, h), (w, -h), color="muted", width=1.0)
    c.polygon([(0, 0), (0.6 * w, 0.6 * h), (-0.6 * w, 0.6 * h)], fill="#DDEFEA", color=SUM, width=1.8)
    c.text((0, 0.33), "109.5°", pos="center")
    c.view(-1.7, 1.7, -1.6, 1.6)
    c.caption = "a sheet of A4"

    c = box
    s = Stage(c, turn=24, tilt=20, scale=1.02)
    for p, q in itertools.combinations(itertools.product((-1, 1), repeat=3), 2):
        if sum(i != j for i, j in zip(p, q, strict=True)) == 1:
            s.line(p, q, color="ink", width=1.1, lift=-3)
    s.face([(0, 0, 0), (-0.6, 0.6, -0.6), (0.6, 0.6, 0.6)], fill="#DDEFEA", color=SUM, width=1.8)
    for k, p in enumerate(ENDS):
        s.line((0, 0, 0), p, color=FIRST if k in (0, 2) else SECOND, width=2.2)
        s.parts.append((s.depth(p) + 0.3, lambda p=p: c.circle(s.at(p), 0.08, fill="white", color="ink", width=1.0)))
    s.show()
    c.circle((0, 0), 0.1, fill="ink", color="ink")
    c.view(-1.7, 1.7, -1.6, 1.6)
    c.caption = "the box, open at the top"
