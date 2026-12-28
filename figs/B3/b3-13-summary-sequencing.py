"""B3, Chapter 13, fig:sqc-summary. Three signals (a ladder, dots, a current), snips with errors, and counting and joining."""

import random

from _b3 import GREY, PROTEIN
from _b3_01 import lines, panel, words
from _b3_12 import page
from _b3_13 import INK, silence, staircase, tiles
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-13-summary-sequencing", size=(FULL, 3.2), aspect="auto", kind="three-views",
        alt="On the left three small pictures, one above the other: a ladder with four lanes, a dark square with coloured dots, and a current with steps. Arrows lead from them to snips with one letter in a red frame. From there an arrow leads to rows of snips that overlap, and to one row below them, the text.")
def summary(c):
    page(c, FULL, 3.2)
    for y, name in ((6.1, "a stop"), (3.7, "a dot"), (1.3, "a pore")):
        panel(c, 0.1, y - 1.0, 4.3, y + 1.1, GREY, 0.97)
        words(c, 0.3, y + 0.8, name, "right")
        c.arrow((4.4, y + 0.05), (5.3, 3.7 + 0.35 * (y - 3.7)), color="ink", width=1.4)
    for k, a in enumerate("TGACCTGA"):
        x = 1.9 + 0.55 * "GATC".index(a)
        c.rounded_rect(x, 5.3 + 0.2 * k, x + 0.42, 5.39 + 0.2 * k, 0.03, fill=INK[a], color=None)
    c.polygon([(1.9, 2.85), (4.05, 2.85), (4.05, 4.65), (1.9, 4.65)], fill="#111827", color=None)
    rng = random.Random(9)
    for i in range(6):
        for j in range(5):
            c.circle((2.08 + 0.36 * i + rng.uniform(-0.06, 0.06), 3.05 + 0.35 * j + rng.uniform(-0.06, 0.06)), 0.1, fill={**FILL, "A": "#22A35A"}[rng.choice("ACGT")], color=None)
    points, borders = silence(["ACGTA", "CGTAC", "GTACA", "TACAT", "ACATT", "CATTC", "ATTCA"], (1,) * 7, 2)
    c.path([(1.9 + 2.15 * t / borders[-1], 0.6 + 1.3 * (i - 60) / 40) for t, i in staircase(points)], color=PROTEIN, width=1.4)
    words(c, 6.6, 6.3, "snips with errors")
    for k, (t, bad) in enumerate((("GATTACA", ()), ("CAGCGTG", (4,)), ("TACAGCC", ()), ("GCCTGAA", ()))):
        tiles(c, 5.55 + 0.12 * (k % 2), 5.3 - 1.0 * k, t, 0.3, wrong=bad)
    c.arrow((8.0, 3.75), (8.7, 3.75), color="ink", width=1.4)
    words(c, 11.1, 6.3, "count and join")
    s, x = 0.33, 8.9
    for k, (a, t, bad) in enumerate(((0, "GATTACA", ()), (3, "TACAGCC", ()), (5, "CAGCGTG", (4,)), (7, "GCCTGAA", ()))):
        tiles(c, x + a * s, 5.4 - 0.6 * k, t, s, wrong=bad)
    c.segment((x, 3.1), (x + 14 * s, 3.1), color="ink", width=1.0)
    tiles(c, x, 2.7, "GATTACAGCCTGAA", s)
    lines(c, x, 1.7, ["the text, and a list of the", "places that nobody could read"], "right", "mutedtext")
