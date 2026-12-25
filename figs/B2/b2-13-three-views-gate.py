"""B2, Chapter 13, three views gate."""

import math

from _b2_13 import ENZYME, GATE, GREY, PHOSPHATE, balls, enzyme, lines, page, panel, wall, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-13-three-views-gate", size=(FULL, H), kind="three-views",
        alt="Three panels. A muscle that starts to work, drawn as a bent arm with a weight. An enzyme with a sugar in its working place and a guest at a second place on top. A channel with a gate that is half open and an arrow through it.")
def f(c):
    page(c, FULL, H)
    for k, (head, ink) in enumerate((("what you see", GREY), ("what the molecule is", ENZYME), ("how we count it", GATE))):
        x = 0.15 + 4.42 * k
        panel(c, x, 0.2, x + 4.3, 6.0, ink)
        words(c, x + 2.15, 6.35, head, ink if ink != GREY else "ink")
    skin = "#E8B48F"
    c.path([(0.9, 2.2), (2.7, 1.95), (3.45, 4.0)], color="#B9805A", width=19)
    c.path([(0.9, 2.2), (2.7, 1.95), (3.45, 4.0)], color=skin, width=17)
    way = [(1.0 + 1.6 * k / 30, 2.5 - 0.12 * k / 30 + 0.75 * math.sin(math.pi * k / 30)) for k in range(31)]
    c.path(way, color="#B9805A", width=1.4)
    c.polygon(way + [(2.6, 2.1), (1.0, 2.3)], fill=skin, color=None)
    c.circle((3.5, 4.3), 0.34, fill=skin, color="#B9805A", width=1.2)
    c.segment((2.9, 4.45), (4.1, 4.45), color="#374151", width=3.0)
    for x in (2.8, 4.2):
        c.polygon([(x - 0.14, 4.0), (x + 0.14, 4.0), (x + 0.14, 4.9), (x - 0.14, 4.9)], fill="#374151", color="#374151", width=0.8)
    lines(c, 2.3, 0.85, ["a muscle", "begins to work"])
    enzyme(c, 6.85, 3.3, 1.15, guest=True, second=True)
    words(c, 7.2, 5.1, "AMP", pos="above", colour=PHOSPHATE)
    c.segment((6.98, 4.6), (7.15, 5.0), color=PHOSPHATE, width=0.8)
    words(c, 5.45, 4.6, "sugar", pos="above")
    c.segment((5.55, 3.6), (5.45, 4.5), color="ink", width=0.8)
    lines(c, 6.72, 0.85, ["a second place", "for a guest"])
    for y in (2.2, 4.4):
        c.segment((9.3, y), (13.0, y), color="ink", width=1.2)
    wall(c, 11.15, 2.2, 4.4, 0.9)
    balls(c, 9.35, 2.3, 10.95, 4.3, 22, 4)
    balls(c, 11.3, 2.3, 12.95, 4.3, 5, 2)
    c.arrow((10.75, 4.85), (11.75, 4.85), color=GATE, width=2.0)
    words(c, 11.2, 5.2, "flux")
    lines(c, 11.15, 0.85, ["a gate, more", "or less open"])
