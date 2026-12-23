"""S2, Chapter 8, fig:six-problem-half-star. Half a star, to draw the other half."""

from _s2 import CM, Art, box, page
from _s2_08 import flake

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-problem-half-star", size=(FULL, 3.3), kind="drawing",
        alt="The right half of a star on squared paper. A dashed line goes from the top to the foot through the middle of the star. One arm "
            "points up and one points down along the line, and two arms go to the right.")
def problem_half_star(c):
    page(c, FULL, 3.3)
    h = CM * 3.3 - 0.05
    a = Art(c)
    a.shape(box(2.6, 0.05, 10.86, h, 0.3), "#FFFFFF", "#C9B99C", 1.0)
    s = Art(c, (6.73, h / 2), 1.0)
    flake(s, [(0.0, 1.5, 0.34, 1.0), (1.5, 2.4, 0.3, 0.8), (2.4, 3.45, 0.26, 0.0)], plate=0.7, fill="#D6EDF8", edge="#3F78B5")
    a.shape(box(2.75, 0.25, 6.73, h - 0.2, 0.02), "#FFFFFF", None)
    for k in range(-7, 8):
        a.stroke([(6.73 + 0.55 * k, 0.15), (6.73 + 0.55 * k, h - 0.1)], "#C5D6E8", 0.6)
    for k in range(-7, 8):
        a.stroke([(2.7, h / 2 + 0.55 * k), (10.76, h / 2 + 0.55 * k)], "#C5D6E8", 0.6)
    for k in range(19):
        a.stroke([(6.73, 0.35 + 0.42 * k), (6.73, 0.35 + 0.42 * k + 0.26)], "#D8392F", 2.2)
