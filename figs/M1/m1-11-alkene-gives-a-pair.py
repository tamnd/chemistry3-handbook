"""M1, Chapter 11, fig:tac-pair. The electron pair of the double bond points to an empty orbital of the metal. Drawn as lobes, not computed."""

import math

from _m1_11 import CRYSTAL, GREY, ONE, lines, page, tint, words
from chb.figlib import FULL, figure





@figure("m1-11-alkene-gives-a-pair", size=(FULL, 2.5), aspect="auto", kind="orbital",
        alt="On the right two carbon atoms one above the other with a blue cloud to their left and right. On the left a metal atom with an empty dashed lobe that points to the cloud. A curved arrow goes from the cloud to the lobe.")
def alkene_gives_a_pair(c):
    page(c, FULL, 2.5)
    def lobe(x, y, long, wide, a, **kw):
        pts = []
        for k in range(0, 101):
            t = math.pi * k / 100
            u, v = long * math.sin(t / 1.0) ** 1.0 * abs(math.sin(t / 2)) ** 0.6, wide * math.sin(2 * t) * 0.5
            pts.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
        c.path(pts, closed=True, **kw)
    def cloud(x, y, w, h, **kw):
        c.path([(x + w * math.cos(math.radians(t)), y + h * math.sin(math.radians(t))) for t in range(0, 361, 6)], closed=True, **kw)
    c.circle((3.6, 3.4), 0.42, fill=CRYSTAL, color="white", width=0.6)
    cloud(5.25, 3.4, 1.15, 0.5, fill="white", color=CRYSTAL, width=1.4, dash="dashed")
    words(c, 5.25, 3.4, "empty", colour=CRYSTAL)
    for s in (-1, 1):
        cloud(8.6 + 0.55 * s, 3.4, 0.42, 1.15, fill=tint(ONE, 0.55 if s < 0 else 0.8), color=ONE, width=1.2)
    c.segment((8.6, 2.65), (8.6, 4.15), color="ink", width=2.2)
    for y in (2.65, 4.15):
        c.circle((8.6, y), 0.2, fill="#4B5563", color="white", width=0.6)
    for dy in (-0.16, 0.16):
        c.circle((8.02, 3.4 + dy), 0.07, fill="ink", color="ink", width=0.4)
    c.arrow((7.55, 3.4), (6.5, 3.4), color=ONE, width=1.6)
    words(c, 3.6, 2.6, "metal", colour=CRYSTAL)
    lines(c, 11.6, 3.7, ("the pair of", "the double bond"), colour=ONE)
    words(c, 8.6, 1.6, "C=C, seen from its side")
    words(c, 0.2, 5.8, "a scheme of the clouds, not computed", pos="right", colour=GREY)
