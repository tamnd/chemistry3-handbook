"""O2, Chapter 1, fig:mov-summary. The chapter on one page: the charge, the empty cloud, the four moves and the line of readiness."""

import math

import numpy as np
from _o2 import CENTRE, IN, MOVES, SAY, move, page
from _o2_01 import S3, acyl, edge, ink, petal, say
from _o2_lew import lew

from chb.figlib import FULL, figure

H = 3.45


@figure("o2-01-summary-one-page", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four panels. The charge: methanal with plus 0.40 at carbon and minus 0.40 at oxygen, 2.33 debye over 1.205 angstroms. The place: C=O from the edge with the empty cloud, and a partner that comes from above at 105 degrees. "
            "Four moves: a skeleton with A and L at the carbon atom of C=O and H and E at the carbon atom beside it. Who is ready: aldehyde, ketone, ester, amide, from ready to patient.")
def summary(c):
    page(c, FULL, H)
    W, T = 6.6, 4.25
    for k, words in enumerate(("Carbon is poor", "The pair goes in from above", "Four moves", "Who is ready?")):
        x, y = 0.05 + 6.75 * (k % 2), 4.45 - 4.4 * (k // 2)
        c.rounded_rect(x, y, x + W, y + T, 0.12, color="light", width=0.8, fill="white")
        say(c, x + 0.25, y + T - 0.4, r"\textbf{" + words + "}", CENTRE, "right")
    # the charge
    x, y, b = 2.4, 6.6, 0.95
    lew(c, {"C": ("C", 0, 0), "O": ("O", 1.15, 0), "a": ("H", -0.5, S3), "b": ("H", -0.5, -S3)}, [("C", "O", 2), ("C", "a", 1), ("C", "b", 1)], (), (x, y), b)
    c.label((x + 0.1, y + 0.42), "+0.40\\,e", pos="right", color="#1D4ED8", gap=0)
    c.label((x + 1.15 * b + 0.25, y), "-0.40\\,e", pos="right", color="#BE123C", gap=0)
    say(c, 3.35, 4.95, "2.33 D over 1.205 Å")
    # the place
    x, y = 9.4, 6.0
    for s in (1, -1):
        petal(c, (x, y + 0.12 * s), (x - 0.27, y + 1.15 * s), 0.42, CENTRE, dash="dashed", filled=s == 1)
        petal(c, (x + 1.2, y + 0.12 * s), (x + 1.3, y + 0.7 * s), 0.26, "#B45309", dash="dashed", filled=False)
    edge(c, x, y, 1.2)
    u = np.array([math.cos(math.radians(105)), math.sin(math.radians(105))])
    p = np.array([x, y]) + 1.6 * u
    c.circle(p, 0.2, color=IN, width=1.1, fill="white")
    c.arrow(p - 0.24 * u, p - 0.8 * u, color=IN, width=1.2)
    c.path([(x + 0.68 * math.cos(v), y + 0.68 * math.sin(v)) for v in np.linspace(0, math.radians(105), 40)], color="ink", width=0.8)
    say(c, x + 0.62, y + 0.88, "105°", pos="right")
    say(c, x + 2.0, y - 1.1, "empty cloud", CENTRE)
    # the moves
    B, at = 1.0, (3.6, 1.75)
    lew(c, {"C": ("C", 0, 0), "O": ("O", 0, 1), "Z": ("Z", S3, -0.5), "a": ("C", -S3, -0.5), "h": ("H", -2 * S3, 0)}, [("C", "O", 2), ("C", "Z", 1), ("C", "a", 1), ("a", "h", 1)], (), at, B)
    for letter, q, pos in (("A", (4.7, 2.5), 1), ("L", (5.0, 0.65), 1), ("H", (1.75, 2.55), 0), ("E", (2.2, 0.65), 0)):
        move(c, letter, *q, r=0.22)
        say(c, q[0] + (0.33 if pos else -0.33), q[1], {"A": "add", "L": "leave", "H": "take H", "E": "attack"}[letter], MOVES[letter], "right" if pos else "left")
    # the line
    for k, (right, left, words) in enumerate(((("H", "C"), "R", "aldehyde"), (("R", "C"), "R", "ketone"), (("OR", "O"), "R", "ester"), (("NH_2", "N"), "R", "amide"))):
        x = 7.65 + 1.52 * k
        acyl(c, x, 2.35, right=right, left=left, bond=0.58)
        c.circle((x, 1.45), 0.08, color=None, fill=CENTRE)
        say(c, x, 1.05, words)
    c.arrow((7.05, 1.45), (13.2, 1.45), color=CENTRE, width=1.2)
    say(c, 7.05, 0.45, "ready", CENTRE, "right")
    say(c, 13.2, 0.45, "patient", CENTRE, "left")
