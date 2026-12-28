"""B3, Chapter 3, fig:pkg-three-views. A nucleus under the microscope, the bead of entry 1KX5, and its numbers."""

import math

import numpy as np
from _b3 import DNA, EDGE, PROTEIN, page, tint
from _b3_01 import panel, words
from _b3_03 import MINUS, PLUS, real_bead
from chb.figlib import FULL, figure


@figure("b3-03-three-views-nucleosome", size=(FULL, 2.45), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a cell under the microscope with a grey ball in it, the nucleus. The molecule: DNA in two turns round a bead of eight proteins. On paper: 146 pairs, 1.67 turns to the left, 292 minus and 146 plus.")
def three_views(c):
    page(c, FULL, 2.45)
    for a, b, title in ((0.1, 3.9, "for the eye"), (4.05, 9.25, "the molecule"), (9.4, 13.35, "on paper")):
        panel(c, a, 0.1, b, 6.1)
        words(c, (a + b) / 2, 5.72, title)
    x, y = 2.0, 3.1
    c.circle((x, y), 1.72, fill="#EDEDE8", color=EDGE, width=1.4)
    edge = [(x + 1.38 * math.cos(t) * (1 + 0.06 * math.sin(3 * t)), y + 1.3 * math.sin(t) * (1 + 0.05 * math.cos(2 * t))) for t in np.linspace(0, 2 * math.pi, 60)]
    c.path(edge, color="#A8A29E", width=0.9, closed=True, fill="#F7F6F2")
    c.circle((x + 0.12, y - 0.05), 0.72, fill="#B9BBBE", color="#8B8F94", width=0.9)
    rng = np.random.default_rng(5)
    for _ in range(26):
        t, r = rng.uniform(0, 6.28), 0.6 * math.sqrt(rng.uniform())
        c.circle((x + 0.12 + r * math.cos(t), y - 0.05 + r * math.sin(t)), rng.uniform(0.04, 0.1), fill="#A4A7AB", color=None)
    c.segment((0.75, 0.95), (2.19, 0.95), color="ink", width=1.4)
    words(c, 2.3, 0.95, "10 µm", "right")
    real_bead(c, (6.78, 3.15), 0.365, 90, 24)
    c.segment((5.2, 0.6), (5.2 + 5 * 0.365, 0.6), color="ink", width=1.4)
    words(c, 5.3 + 5 * 0.365, 0.6, "5 nm", "right")
    x = 11.37
    c.segment((9.8, 4.6), (12.95, 4.6), color=DNA, width=3)
    words(c, x, 4.95, "146 pairs", colour=DNA)
    c.path([(x + 1.0 * math.cos(t) * (1 - 0.012 * t), 3.45 + 0.34 * math.sin(t) - 0.05 * t + 0.42) for t in np.linspace(0.5, 0.5 + 1.67 * 2 * math.pi, 90)], color=DNA, width=1.6)
    words(c, x, 2.55, "1.67 turns")
    words(c, x, 2.13, "to the left")
    words(c, x, 1.35, "DNA: −292", colour=MINUS)
    words(c, x, 0.9, "proteins: +146", colour=PLUS)
