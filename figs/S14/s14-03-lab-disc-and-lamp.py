"""S14, Chapter 3, fig:brg-lab-disc. Disc, lamp and eye from above, with the red light that leaves to the side."""

import math

from _s14_03 import RED, STRUT, eye, film, lamp, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K = 0.1                                            # cm of the page for 1 cm in the room
SIDE = 50 * math.tan(math.radians(film(1600)))
assert abs(SIDE - 21.4) < 0.05


@figure("s14-03-lab-disc-and-lamp", size=(FULL, 2.95), kind="apparatus",
        alt="From above. A disc stands against a wall and is seen from its edge. A piece of tape marks a place to the right of its middle. A red lamp stands 50 centimetres in front of the mark and points at it. A red ray goes from the lamp to the mark and leaves to the right. There, as far from the wall as the lamp, is the eye.")
def lab_disc(c):
    page(c, FULL, 2.95)
    wall = 6.35
    mark = 5.2
    low = wall - 50 * K
    c.path([(0.6, wall), (12.8, wall), (12.8, wall + 0.35), (0.6, wall + 0.35)], closed=True, color="ink", width=0.8, fill="light")
    c.path([(mark - 10 * K, wall - 0.1), (mark + 2 * K, wall - 0.1), (mark + 2 * K, wall), (mark - 10 * K, wall)], closed=True, color="ink", width=0.7, fill="#C7D2DE")
    c.segment((mark - 0.06, wall - 0.13), (mark + 0.06, wall - 0.13), color="#B45309", width=3.0)
    c.segment((mark, low + 0.1), (mark, wall - 0.16), color=RED, width=1.6)
    c.arrow((mark, low + 0.1), (mark, wall - 2.2), color=RED, width=1.6)
    e = (mark + SIDE * K, low)
    c.arrow((mark, wall - 0.16), (e[0] - 0.12, e[1] + 0.32), color=RED, width=1.6)
    lamp(c, mark, low, 0.13)
    c.path([(mark - 0.45, low - 0.55), (mark + 0.45, low - 0.55), (mark + 0.45, low - 0.15), (mark - 0.45, low - 0.15)], closed=True, color="ink", width=0.8, fill=tint("#B45309", 0.75))
    eye(c, *e, math.degrees(math.atan2(wall - low, mark - e[0])))
    c.segment((1.6, low), (mark - 0.3, low), color="muted", width=0.5, dash="dashed")
    ph.dimension(c, (2.0, low), (2.0, wall), r"50\ \mathrm{cm}", 0.0)
    c.angle((mark, wall - 0.16), (mark, low), e, r=70, label=r"\theta")
    c.text((mark, 7.0), STRUT + "wall")
    for q, to, words in (((mark + 0.15, wall - 0.16), (8.2, 5.7), "the mark on the disc"), ((mark + 0.5, low - 0.35), (8.2, 0.55), "the red LED, on books")):
        c.segment(q, to, color="muted", width=0.6)
        c.text((to[0] + 0.08, to[1]), STRUT + words, pos="right", gap=0)
    c.text((e[0] + 0.5, low), STRUT + "your eye", pos="right", gap=0)
    c.text((8.28, 3.6), STRUT + "red light, one wave later", pos="right", color=RED, gap=0)
    c.text((8.28, 3.15), STRUT + "from track to track", pos="right", color=RED, gap=0)
