"""S2, Chapter 9, fig:drp-rain-on-a-leaf. Round drops on a leaf after the rain."""

from _s2 import CM, Art, box, page, spline
from _s2_09 import ball

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-rain-on-a-leaf", size=(0.72 * FULL, 1.9), kind="drawing",
        alt="A large green leaf with seven round drops of water on it. The drops are of different sizes, and each stands for itself.")
def rain_on_a_leaf(c):
    w = 0.72 * FULL
    page(c, w, 1.9)
    a = Art(c)
    a.shape(box(0.05, 0.05, CM * w - 0.05, CM * 1.9 - 0.05, 0.3), "#E4F3FA", "#C9B99C", 1.0)
    m = Art(c, (4.85, 2.4), 1.0, turn=-6)
    m.stroke([(-4.4, 0.55), (-3.4, 0.0)], "#2F6B38", 6.0, soft=False)
    m.shape(spline([(-3.5, 0.0), (-2.2, 1.35), (0.2, 1.75), (2.6, 1.2), (4.1, 0.1), (2.5, -1.15), (0.1, -1.6), (-2.2, -1.2)]), "#5FA35A", "#2F6B38", 1.8)
    m.stroke([(-3.5, 0.0), (0.0, 0.12), (4.0, 0.1)], "#A9D59E", 2.6)
    for x in (-2.2, -0.9, 0.5, 1.9):
        for s in (1, -1):
            m.stroke([(x, 0.1), (x + 0.5, 0.1 + 0.55 * s), (x + 1.15, 0.1 + 0.95 * s)], "#A9D59E", 1.5)
    for x, y, r in ((-2.1, 0.55, 0.3), (-1.0, -0.65, 0.45), (0.1, 0.8, 0.5), (1.35, -0.55, 0.32), (2.1, 0.5, 0.42), (3.1, -0.1, 0.24), (-0.1, -0.25, 0.2)):
        ball(m, (x, y), r)
