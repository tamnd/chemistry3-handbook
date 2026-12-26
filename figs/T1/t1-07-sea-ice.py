"""T1, Chapter 7, Section 5. Young sea ice: crystals without salt, pockets and channels of brine."""

import math
import random

from _t1 import arrow, page, words
from _t1_07 import BACK, FILL, GREY, WATER, rect, tint

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.2
ICE, BRINE = "#DCEBF5", "#B45309"


@figure("t1-07-sea-ice", size=(FULL, H), kind="drawing",
        alt="A cut through young ice that floats on the sea, with cold air above. The ice is made of upright crystals. Between them lie small drops of brine, and three narrow channels run down through the whole ice. From the channels brine sinks into the sea. An inset shows the enlarged corner where three crystals meet, with a pocket of brine between them.")
def way(c):
    page(c, FULL, H)
    luck = random.Random(12)
    x0, x1, low, up = 0.3, 8.6, 2.6, 6.9
    rect(c, x0, 0.3, x1, low + 0.25, colour=None, fill=tint(WATER, 0.7), layer=BACK)
    edges = [x0]
    while edges[-1] < x1 - 1.0:
        edges.append(edges[-1] + luck.uniform(0.62, 0.9))
    edges = [*edges[:-1], x1]
    foot = [low + luck.uniform(-0.12, 0.12) for _ in edges]
    for k, (a, b) in enumerate(zip(edges, edges[1:])):
        c.path([(a, foot[k]), ((a + b) / 2, foot[k] - 0.2), (b, foot[k + 1]), (b, up), (a, up)], closed=True, color="#7C97AB", width=0.8, fill=ICE, layer=BACK)
    channels = (3, 6, 9)
    for k, x in enumerate(edges[1:-1], 1):
        if k in channels:
            side = [(x + 0.05 * math.sin(0.9 * i), foot[k] - 0.12 + i * (up - 0.5 - foot[k]) / 10) for i in range(11)]
            c.path([(p + 0.07, q) for p, q in side] + [(p - 0.07, q) for p, q in reversed(side)], closed=True, color=BRINE, width=0.7, fill=tint(BRINE, 0.45), layer=FILL)
            arrow(c, [(x, foot[k] - 0.2), (x, 1.0)], colour=BRINE, width=1.2)
        else:
            for _ in range(5):
                y = luck.uniform(low + 0.4, up - 0.3)
                c.path([(x + 0.075 * math.cos(t * math.pi / 8), y + 0.16 * math.sin(t * math.pi / 8)) for t in range(16)], closed=True, color=BRINE, width=0.7, fill=tint(BRINE, 0.45), layer=FILL)
    words(c, 4.45, 7.45, "cold air", colour=GREY)
    words(c, 1.6, 0.8, "the sea", colour=WATER)
    # the enlarged corner
    m = (11.15, 5.25)
    c.circle(m, 1.55, color="#7C97AB", width=1.2, fill=ICE, layer=BACK)
    corner = [(m[0] + r * math.cos(math.radians(a)), m[1] + r * math.sin(math.radians(a))) for a, r in ((90, 0.62), (150, 0.2), (210, 0.62), (270, 0.2), (330, 0.62), (30, 0.2))]
    for a in (90, 210, 330):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((m[0] + 0.6 * u[0], m[1] + 0.6 * u[1]), (m[0] + 1.55 * u[0], m[1] + 1.55 * u[1]), color="#7C97AB", width=1.0)
    c.path(corner, closed=True, color=BRINE, width=1.0, fill=tint(BRINE, 0.45))
    c.segment((8.0, 5.2), (9.6, 5.25), color=GREY, width=0.8, dash="dashed")
    words(c, 11.15, 3.2, "ice: no salt")
    words(c, 11.15, 2.65, "pocket: brine with much salt", colour=BRINE)
    words(c, 11.15, 1.4, ["brine sinks", "through the channels"], colour=BRINE)
    pt.not_to_scale(c, (11.0, 0.35))
