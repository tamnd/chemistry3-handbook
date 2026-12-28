"""A cup of tea after a minute, and two crystals behind glass after a hundred years."""

from _m2_making import *


@figure("m2-12-opening-tea-and-two-crystals", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left a glass cup of tea with a spoon in it: after one minute the sugar is gone. On the right a glass case with two clear crystals that touch, sugar and salt: after a hundred years both are still there.")
def opening(c):
    page(c, FULL, 2.3)
    c.segment((6.3, 0.5), (6.3, 5.5), color=SOFT, width=0.8)
    words(c, 3.2, 5.45, "after one minute", colour="mutedtext")
    words(c, 9.9, 5.45, "after a hundred years", colour="mutedtext")
    c.segment((0.6, 0.7), (5.8, 0.7), color=SOFT, width=1.2)
    c.segment((3.4, 1.5), (4.7, 4.9), color=GREY, width=2.6)
    c.polygon([(1.75, 3.3), (4.25, 3.3), (3.95, 1.0), (2.05, 1.0)], fill=tint("#B45309", 0.45), color=tint("#B45309", 0.45), width=0.4)
    c.path([(1.6, 4.1), (2.0, 0.8), (4.0, 0.8), (4.4, 4.1)], color=EDGE, width=1.8)
    c.path([(4.33, 3.5), (5.1, 3.4), (5.0, 2.2), (4.18, 2.1)], color=EDGE, width=1.8)
    for k in range(3):
        c.path([(2.35 + 0.012 * j * (3 - k), 2.75 - 0.6 * k + 0.09 * math.sin(j / 4)) for j in range(26)], color=tint("#B45309", 0.1), width=1.1)
    words(c, 1.4, 2.3, "one drink", "left")
    c.segment((7.0, 0.7), (12.8, 0.7), color=EDGE, width=2.2)
    c.polygon([(7.5, 0.75), (12.3, 0.75), (12.3, 4.7), (7.5, 4.7)], fill=tint(BLUE, 0.96), color=EDGE, width=1.4)
    salt_cube(c, 8.2, 0.8, 1.35, "#CA8A04", 0.72)
    salt_cube(c, 9.95, 0.8, 1.35, BLUE, 0.86)
    words(c, 8.9, 3.3, "sugar")
    words(c, 11.0, 3.3, "salt")
    words(c, 9.9, 4.2, "still two crystals")
