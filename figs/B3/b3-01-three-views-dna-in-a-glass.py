"""B3, Chapter 1, fig:tfp-three-views. DNA for the eye, as a molecule and on paper. The step and the width of the helix are Table B of the plan of B3; the letters are the first six of the text for insulin."""

import math

from _b3 import DNA, EDGE, GREY, page, tint
from _b3_01 import panel, words
from _b3_numbers import RISE, WIDTH, text
from _b3_strand import APART, duplex
from chb.figlib import FULL, figure

LEFT, MIDDLE, RIGHT = (0.1, 3.75), (3.95, 7.55), (7.75, 13.4)


@figure("b3-01-three-views-dna-in-a-glass", size=(FULL, 2.95), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a dark glass rod lifts a tangle of white threads out of a clear liquid. The molecule: a double helix that stands upright, 20 angstroms wide and with a step of 3.32 angstroms. On paper: six letters with their six partners below.")
def three_views(c):
    page(c, FULL, 2.95)
    for (a, b), title in ((LEFT, "for the eye"), (MIDDLE, "the molecule"), (RIGHT, "on paper")):
        panel(c, a, 0.15, b, 7.35, GREY, 0.96)
        words(c, (a + b) / 2, 6.95, title)
    x = 1.92
    c.polygon([(0.75, 0.6), (3.1, 0.6), (3.1, 3.6), (0.75, 3.6)], fill="#8FA9BF", color=None)
    for k in range(11):
        pts = [(x + (0.1 + 0.062 * k) * math.sin(0.9 * j + 1.7 * k) * (1 - 0.35 * j / 24), 1.05 + (3.7 - 0.06 * k) * j / 24) for j in range(25)]
        c.path(pts, color="white", width=1.5, smooth=True)
    c.segment((x, 2.0), (x + 0.55, 6.5), color="#334155", width=3.2)
    c.path([(0.67, 5.0), (0.75, 4.9), (0.75, 0.6), (3.1, 0.6), (3.1, 4.9), (3.18, 5.0)], color=EDGE, width=1.4)
    # The helix: 15 pairs, drawn to scale; 1 nm is 0.92 cm
    s, x, y0, n = 0.92, 5.55, 1.0, 16
    r, high = WIDTH / 2 * s, RISE * s
    def side(k, shift):
        return x + r * math.cos(math.radians(360 / 10.5 * k + shift)), y0 + high * k
    for k in range(n):
        c.segment(side(k, 0), side(k, 150), color=tint(DNA, 0.6), width=2.0)
    for shift, ink in ((0, DNA), (150, tint(DNA, 0.45))):
        c.path([side(k / 6, shift) for k in range(6 * (n - 1) + 1)], color=ink, width=3.0)
    top = y0 + high * (n - 1) + 0.35
    c.arrow((x - r, top), (x + r, top), color=EDGE, width=0.8, both=True)
    words(c, x, top + 0.28, "20 Å")
    for k in (4, 5):
        c.segment((6.55, y0 + high * k), (6.95, y0 + high * k), color=EDGE, width=0.8)
    words(c, 6.72, y0 + high * 4 - 0.28, "3.32 Å")
    letters = text()[:6]
    duplex(c, 8.88, 3.1, letters)
    words(c, 10.6, 3.1 + APART + 0.65, "one strand")
    words(c, 10.6, 2.45, "the other one follows from it")
