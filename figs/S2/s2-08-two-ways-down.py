"""S2, Chapter 8, fig:six-two-ways-down. Two crystals begin side by side, and each goes its own way."""

from _s2 import CM, Art, box, cloud, page, spline
from _s2_08 import flake, grown, hexagon, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-two-ways-down", size=(FULL, 3.6), kind="drawing",
        alt="Two small plates begin side by side in a cloud and go down on two dashed ways. The left way goes through dark blue air, where "
            "there is much water. At its end is a star with long thin arms and many branches. The right way goes through light blue air with "
            "less water. At its end is a small star with short wide arms.")
def two_ways_down(c):
    page(c, FULL, 3.6)
    a, h = Art(c), CM * 3.6 - 0.05
    a.shape(box(0.05, 0.05, 13.41, h, 0.3), "#E4F3FA", "#C9B99C", 1.0)
    a.shape(spline([(0.6, 5.9), (2.6, 6.6), (5.6, 6.3), (6.2, 5.0), (5.8, 3.2), (6.1, 1.0), (4.0, 0.45), (1.3, 0.6), (0.4, 2.0), (0.8, 4.0)]), "#7FB4DC", None)
    a.shape(spline([(7.4, 6.3), (10.0, 6.6), (12.6, 6.1), (12.9, 4.2), (12.6, 2.2), (12.9, 0.9), (10.0, 0.45), (7.5, 0.7), (7.1, 2.4), (7.6, 4.2)]), "#CFE8F5", None)
    cloud(Art(c, (6.73, 6.55), 2.1))
    for x, pts, ways in ((6.1, [(6.0, 6.9), (4.6, 6.1), (3.2, 5.6), (2.2, 4.9), (3.0, 4.3), (3.2, 3.9)], (1, 1, 1)), (7.4, [(7.5, 6.9), (8.7, 6.1), (10.6, 5.6), (11.2, 4.8), (10.0, 4.0), (9.9, 3.45)], (0, 0, 0))):
        way(a, pts)
        hexagon(Art(c, (x, 7.35)), 0.36)
        flake(Art(c, (3.3, 2.1) if ways[0] else (9.9, 2.1), 1.28), grown(ways), plate=0.28)
    for x, w, f in ((0.35, "much water", "#7FB4DC"), (9.6, "less water", "#CFE8F5")):
        a.shape(box(x, h - 0.85, x + 0.6, h - 0.35, 0.08), f, "#4F9FC4", 1.0)
        c.text((x + 0.8, h - 0.6), w, pos="right", gap=0)
