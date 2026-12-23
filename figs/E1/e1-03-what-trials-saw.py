"""E1, Chapter 3, fig:tee-trials. Three results of a review with their ranges."""

from _e1 import page
from _e1_03 import ACID, STRUT

from chb.figlib import FULL, figure

ROWS = (("1000 to 1250 ppm against no fluoride", "55 studies", -0.28, -0.32, -0.25), ("1450 to 1500 ppm against no fluoride", "4 studies", -0.36, -0.43, -0.29),
        ("1450 to 1500 against 1000 to 1250 ppm", "10 studies", -0.08, -0.14, -0.01))


@figure("e1-03-what-trials-saw", size=(FULL, 2.1), kind="graph",
        alt="Three points with bars, left of a line at zero. 1000 to 1250 ppm against no fluoride: minus 0.28. 1450 to 1500 ppm against no fluoride: minus 0.36. The higher "
            "strength against the lower: minus 0.08, and its bar almost touches zero.")
def trials(c):
    page(c, FULL, 2.1)
    X = lambda v: 12.3 + 11.8 * v
    for v in (-0.4, -0.3, -0.2, -0.1, 0):
        c.path([(X(v), 1.1), (X(v), 5.0)], color="ink" if v == 0 else "light", width=1.0 if v == 0 else 0.5)
        c.text((X(v), 0.82), STRUT + (f"−{-v:.1f}" if v else "0"))
    for k, (a, b, m, lo, hi) in enumerate(ROWS):
        y = 4.4 - 1.25 * k
        c.text((0.2, y + 0.2), STRUT + a, pos="right", gap=0)
        c.text((0.2, y - 0.22), STRUT + b, pos="right", gap=0, color="mutedtext")
        c.segment((X(lo), y), (X(hi), y), color=ACID, width=1.6)
        for v in (lo, hi):
            c.segment((X(v), y - 0.12), (X(v), y + 0.12), color=ACID, width=1.6)
        c.circle((X(m), y), 0.13, color=ACID, fill=ACID, width=0.8)
        c.text((X(m), y + 0.38), STRUT + f"−{-m:.2f}")
    c.text((X(-0.2), 0.3), STRUT + "fewer new damaged teeth to the left")
