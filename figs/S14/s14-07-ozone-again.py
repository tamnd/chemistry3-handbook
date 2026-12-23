"""S14, Chapter 7, fig:rng-ozone. The two drawings of ozone and the measured molecule."""

import math

from _s14 import page
from _s14_06 import ANGLE, built, flat
from _s14_07 import both_ways

from chb.figlib import FULL, figure

A = math.radians(ANGLE["O3"] / 2)
ENDS = [(-math.sin(A), -math.cos(A)), (math.sin(A), -math.cos(A))]


@figure("s14-07-ozone-again", size=(FULL, 1.6), kind="molecule-3d",
        alt="Two drawings of ozone with an arrow with two tips between them. In the first one the double line is on the left, and in the second one it is on "
            "the right. The end atom with the double line has two lone pairs, the other end atom has three, and the middle atom has one. "
            "Right, the molecule with two equal bonds of 127.8 pm.")
def ozone(c):
    page(c, FULL, 1.6)
    away = 90 + math.degrees(A)                                          # the direction from the middle to the left end is 180 + 90 - away
    left, right = 270 - math.degrees(A), 270 + math.degrees(A)
    assert abs(away - 148.4) < 0.01
    for x, two in ((2.1, 0), (6.2, 1)):
        lone, count = [(0, 90)], 1
        for k, way in ((1, left), (2, right)):
            for d in ((60, -60) if k == two + 1 else (90, 0, -90)):
                lone.append((k, way + d))
                count += 1
        shared = 3
        assert 2 * (count + shared) == 18
        flat(c, (x, 2.65), [("O", 0, 0), ("O", *ENDS[0]), ("O", *ENDS[1])], [(0, 1, 2 - two), (0, 2, 1 + two)], lone, bond=1.35)
    both_ways(c, (3.75, 2.35), (4.55, 2.35))
    s, d = 1.35, 1.278
    at = built(c, [("O", (0, 0, 0)), ("O", (d * ENDS[0][0], d * ENDS[0][1], 0)), ("O", (d * ENDS[1][0], d * ENDS[1][1], 0))], [(0, 1, 1), (0, 2, 1)],
               scale=s, at=(11.0, 2.75))
    for k in (0, 1):
        m = (at((0, 0, 0)) + at((d * ENDS[k][0], d * ENDS[k][1], 0))) / 2
        c.text(m + ((-0.72, 0.45) if k == 0 else (0.72, 0.45)), "127.8", size="small")
    c.text((4.15, 0.35), "two drawings", size="small")
    c.text((11.0, 0.35), "one molecule", size="small")
