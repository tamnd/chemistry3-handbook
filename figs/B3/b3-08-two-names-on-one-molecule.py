"""B3, Chapter 8, fig:cdn-two-names. The transfer RNA for phenylalanine of yeast on paper and in space, from the entry 1EHZ. The moving figure is interactive/turn-transfer-rna."""

import math

from _b3 import EDGE, page
from _b3_01 import lines, words
from _b3_07_space import ball, paint
from _b3_08 import PATH, bead
from _b3_08_trna import flat, leaf, tube
from chb.figlib import FULL, figure


@figure("b3-08-two-names-on-one-molecule", size=(FULL, 3.6), aspect="auto", kind="molecule-3d",
        alt="Left: the chain of 76 units on paper as a leaf with three arms and a stem. The word GAA is at the bottom, and the amino acid Phe hangs at the top end. Right: the same chain in space has the form of an L. The word is at one end, the amino acid at the other, 7 nanometres apart.")
def two_names(c):
    page(c, FULL, 3.6)
    at = leaf(c, 3.3, 4.3, ["G" if n == 34 else "A" for n in range(1, 77)])
    p = at[76]
    c.segment(p, (p[0] + 0.55, p[1]), color=EDGE, width=1.2)
    bead(c, p[0] + 0.85, p[1], "F", r=0.32)
    words(c, at[1][0] - 0.25, at[1][1], "5\u2032", "left")
    words(c, p[0] - 0.25, p[1], "3\u2032", "left")
    lines(c, at[34][0] - 0.45, at[35][1] + 0.35, ("the word", "GAA"), "left", "#BE123C")
    s, x, y = 0.104, 9.45, 4.75
    chain = [flat(PATH[n, "P"]) for n in range(1, 77)]
    tube(c, chain, x, y, s)
    def put(q):
        return x + s * q[0], y + s * q[1]
    ring = [flat(PATH[n, "ring"]) for n in (34, 35, 36)]
    for n, q in zip((34, 35, 36), ring, strict=True):
        c.segment(put(chain[n - 1]), put(q), color="#BE123C", width=1.6)
    paint(c, [ball(q, 0.19, "#BE123C", "white") for q in ring], x, y, s)
    a, b = put(ring[1]), put(flat(PATH[76, "O3'"]))
    c.segment(a, b, color="ink", width=1.0, dash="dashed")
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    words(c, m[0] + 0.15, m[1] - 0.15, f"{math.dist(PATH[35, 'ring'], PATH[76, chr(79) + '3' + chr(39)]) / 10:.0f} nm", "right")
    bead(c, b[0] + 0.3, b[1] + 0.12, "F", r=0.32)
    words(c, a[0] + 0.4, a[1] - 0.1, "the word", "right", "#BE123C")
    words(c, 0.1, 8.85, "on paper", "right")
    words(c, 7.0, 8.85, "in space", "right")
