"""O3, Chapter 13: problem three rings."""

from _o3_13 import IN, camera, model, number, page, words
from chb.figlib import FULL, figure


@figure("o3-13-problem-three-rings", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Three maps of the speed of an ion X. 1: one strong spot at the right edge. 2: two equal spots, right and left, at "
            "half of the radius. 3: a strong spot on the right and a weaker one on the left, at about 0.7 of the radius.")
def problem_three_rings(c):
    page(c, FULL, 2.15)
    for k, spots in enumerate(([(0.93, 27, 0, 1.0)], [(0.5, 40, 0, 0.85), (0.5, 40, 180, 0.85)], [(0.7, 34, 0, 1.0), (0.7, 34, 180, 0.4)])):
        x = 2.55 + 4.4 * k
        camera(c, x, 2.4, 1.6, "", spots)
        number(c, x - 1.5, 4.35, str(k + 1), r=0.22)
        c.arrow((x - 0.55, 4.35), (x + 0.55, 4.35), color=IN, width=1.6)
        words(c, x + 0.7, 4.35, "partner", IN, pos="right")
    model(c, 13.2, 0.3)
