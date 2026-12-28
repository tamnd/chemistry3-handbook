"""B3, Chapter 10, fig:swi-two-that-hold. The two lasting states of a = 4/(1 + b^2), b = 4/(1 + a^2)."""

import math

from _b3 import page
from _b3_01 import panel, words
from _b3_10 import BRAKE, GREY, WORKER, gene, tint
from chb.figlib import FULL, figure

HIGH, LOW = 2 + math.sqrt(3), 2 - math.sqrt(3)


def bar(c, a, b, ink, loud, off=0.18):
    """The sign of a brake: a line with a crossbar at its end."""
    c.segment(a, b, color=ink, width=1.8 if loud else 0.7, dash="solid" if loud else "dashed")
    c.segment((b[0] - off, b[1]), (b[0] + off, b[1]), color=ink, width=1.8 if loud else 0.7)


@figure("b3-10-two-that-hold-each-other", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two cells with the same two genes A and B. In the left one there is much of protein A and little of B, so A holds gene B down. In the right one it is the other way round.")
def two_genes(c):
    page(c, FULL, 2.8)
    for k in range(2):
        x = 0.15 + 6.75 * k
        panel(c, x, 0.75, x + 6.45, 6.95, GREY, 0.97)
        amounts = (HIGH, LOW) if k == 0 else (LOW, HIGH)
        for j, (ink, name) in enumerate(((BRAKE, "A"), (WORKER, "B"))):
            u = x + 1.65 + 3.15 * j
            gene(c, u - 0.8, 1.5, 1.6, "gene " + name, ink)
            h = 0.62 * amounts[j]
            c.polygon([(u - 0.45, 3.2), (u + 0.45, 3.2), (u + 0.45, 3.2 + h), (u - 0.45, 3.2 + h)], fill=tint(ink, 0.45), color=ink, width=1.0)
            words(c, u, 3.2 + h + 0.32, f"{amounts[j]:.2f}")
            c.arrow((u - 0.6, 1.85), (u - 0.6, 3.1), color=ink, width=0.9)
        for j, ink in ((0, BRAKE), (1, WORKER)):
            u, v = x + 1.65 + 3.15 * j, x + 1.65 + 3.15 * (1 - j)
            d = 1 if j == 0 else -1
            bar(c, (u + d * 0.5, 3.25), (v - d * 0.25, 1.95), ink, amounts[j] > 1)
    words(c, 0.15, 0.3, "bars: amounts of the two proteins", "right", "mutedtext")
    words(c, 13.35, 0.3, "same genes, same broth", "left", "mutedtext")
