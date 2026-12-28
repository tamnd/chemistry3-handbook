"""B3, Chapter 13, fig:sqc-strand-in-a-hole. A film with a pore, a strand that a motor protein lets down, and the ions. Not to scale."""

import math
import random

from _b3 import EDGE, PROTEIN, RNA, tint
from _b3_01 import lines, words
from _b3_12 import page
from _b3_strand import FILL
from chb.figlib import FULL, figure

LETTERS = "GATTCAGCATGGTCAACTGA"


@figure("b3-13-strand-in-a-hole", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A film lies across the picture between two layers of salt water, with a minus above and a plus below. A green pore sits in it, wide above and with a narrow place below. On top of the pore sits a purple motor protein. A double strand comes from the upper left into it, and one single strand goes down through the hole. Small blue and orange ions stand on both sides, and arrows show them passing the narrow place.")
def strand_in_a_hole(c):
    page(c, FULL, 3.5)
    c.polygon([(0.1, 0.1), (13.5, 0.1), (13.5, 8.8), (0.1, 8.8)], fill="#EEF6FB", color=None)
    x, low, high = 6.0, 2.3, 3.5
    for a, b in ((0.1, x - 1.7), (x + 1.7, 13.5)):
        c.polygon([(a, low), (b, low), (b, high), (a, high)], fill="#FDE9C8", color=None)
        n = round((b - a) / 0.3)
        for k in range(n):
            u = a + (k + 0.5) * (b - a) / n
            for v, d in ((low + 0.12, 1), (high - 0.12, -1)):
                c.segment((u, v), (u, v + 0.44 * d), color="#C9A45C", width=0.8)
                c.circle((u, v), 0.11, fill="#E4B866", color="#A16207", width=0.5)
    for s in (-1, 1):
        wall = [(0.28, 2.75), (0.75, 3.05), (1.0, 3.6), (1.05, 5.0), (1.75, 5.0), (1.8, 3.4), (1.7, 2.1), (0.95, 2.05), (0.9, 2.45), (0.28, 2.6)]
        c.polygon([(x + s * a, b) for a, b in wall], fill=tint(PROTEIN, 0.45), color=PROTEIN, width=1.2)
    c.polygon([(x + 1.45 * math.cos(math.pi * k / 24), 5.75 + 0.8 * math.sin(math.pi * k / 24)) for k in range(48)], fill=tint(RNA, 0.6), color=RNA, width=1.2)
    size = 0.3
    for k, a in enumerate(LETTERS):
        y = 6.2 - size * (k + 1)
        if y < 0.3:
            break
        u = x + 0.12 * (k % 2) - 0.06
        c.rounded_rect(u - 0.13, y, u + 0.13, y + size - 0.03, 0.03, fill=FILL[a], color="#475569", width=0.4)
    for k in range(13):
        t = k / 12
        u, v = 1.6 + 3.95 * t, 7.95 - 1.75 * t
        c.segment((u - 0.13, v - 0.3), (u + 0.13, v + 0.3), color="#CBD5E1", width=1.6)
    for d in (-1, 1):
        c.segment((1.4 + 0.13 * d, 8.0 + 0.3 * d), (5.55 + 0.13 * d, 6.15 + 0.3 * d), color="#1E3A8A", width=2.2)
    c.path([(5.7, 6.45), (6.4, 6.85), (7.3, 7.2), (8.3, 7.35)], color="#1E3A8A", width=2.2)
    rng = random.Random(4)
    for k in range(56):
        u, up = rng.uniform(0.5, 13.1), k % 2 == 0
        v = rng.uniform(5.2, 8.4) if up else rng.uniform(0.4, 1.8)
        near = abs(u - x) < (2.2 if up else 0.7) or (up and u < 6.2 and abs(v - (8.0 - 0.45 * (u - 1.4))) < 0.7) or (up and 6 < u < 10.6 and 6.6 < v) or (up and u > 8.2) or (u > 11.4 and v < 0.95) or (u < 1.6 and (v < 0.95 or v > 7.9))
        if not near:
            c.circle((u, v), 0.09, fill="#2563EB" if k % 4 < 2 else "#EA580C", color=None)
    for d in (-0.21, 0.21):
        c.circle((x + d, 3.25), 0.07, fill="#2563EB" if d < 0 else "#EA580C", color=None)
    c.arrow((x - 0.55, 4.3), (x - 0.55, 3.35), color="#2563EB", width=1.2)
    c.arrow((x + 0.55, 3.35), (x + 0.55, 4.3), color="#EA580C", width=1.2)
    c.segment((x + 0.35, 2.68), (8.9, 4.5), color=EDGE, width=0.7)
    lines(c, 9.0, 4.7, ["the narrow place, about 1 nm:", "strand and ions share it"], "right")
    words(c, 8.5, 7.35, "the other strand stays here", "right")
    words(c, 7.65, 5.9, "motor protein: opens, holds back", "right", RNA)
    words(c, 11.9, 2.9, "film")
    words(c, 0.5, 8.35, "−", colour="ink")
    words(c, 0.5, 0.5, "+", colour="ink")
