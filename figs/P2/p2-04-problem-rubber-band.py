"""P2, Chapter 4, fig:why-problem-rubber-band. A rubber band, long and short, and a chain of ten links as its model."""

import math

from _p2_04 import SURR

from chb.figlib import FULL, figure, tint

FOLDED = (1, 1, -1, 1, -1, -1, 1, 1, -1, -1)
assert sum(FOLDED) == 0 and math.comb(10, FOLDED.count(1)) == 252


def band(c, x, y, length, height, width):
    """A band round two pins."""
    r = height / 2
    pts = [(x + r * math.cos(a), y + r * math.sin(a)) for a in (math.pi / 2 + math.pi * i / 20 for i in range(21))]
    pts += [(x + length + r * math.cos(a), y + r * math.sin(a)) for a in (-math.pi / 2 + math.pi * i / 20 for i in range(21))]
    c.path(pts, closed=True, color=SURR, width=width)
    for px in (x - r + 0.14 + 0.05 * width, x + length + r - 0.14 - 0.05 * width):
        c.circle((px, y), 0.12, color="ink", fill=tint("#000000", 0.6))


@figure("p2-04-problem-rubber-band", size=(FULL, 2.0), panels=2, aspect="equal", share=False, kind="drawing",
        alt="Left, a rubber band round two pins, above long and thin, below short and thick. Right, a chain of ten arrows of equal "
            "length: above all ten point to the right in one line, below five point to the right and five to the left, and the "
            "ends meet.")
def problem_rubber_band(a, b):
    a.view(-0.8, 10.4, -1.9, 5.3)
    b.view(-0.6, 10.6, -1.9, 5.3)
    band(a, 0.5, 3.9, 8.6, 0.55, 2.2)
    band(a, 3.7, 0.4, 2.2, 1.5, 4.4)
    a.text((4.8, 4.75), "long", color="muted")
    a.text((4.8, -1.2), "short", color="muted")
    for k in range(10):
        b.arrow((k, 3.9), (k + 1, 3.9), color="accent", width=1.3)
    for k in range(11):
        b.circle((k, 3.9), 0.09, color="ink", fill="ink")
    x, y = 4.0, -0.35
    b.circle((x, y), 0.09, color="ink", fill="ink")
    for d in FOLDED:
        b.arrow((x, y), (x + d, y + 0.17), color="accent", width=1.3)
        x, y = x + d, y + 0.17
        b.circle((x, y), 0.09, color="ink", fill="ink")
    b.text((5, 4.75), "ten links to the right", color="muted")
    b.text((5, -1.2), "the ends meet", color="muted")
    a.caption, b.caption = "the band", "one molecule, a model"
