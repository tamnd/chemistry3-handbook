"""T2, Chapter 4, fig:mfx-cloud-of-a-sneeze. Drops of many sizes from one mouth: the large ones fall, the small ones dry and stay in the air as grains."""

from _t2 import BACK, GREY, MARK, WATER, page, tint, words
from _t2_04 import drop, person, random

from chb.figlib import FULL, figure


@figure("t2-04-cloud-of-a-sneeze", size=(FULL, 2.8), kind="drawing",
        alt="A head on the left. Large drops leave the mouth and fall in a bow to the floor. Small drops go on to the right, shrink "
            "and become grey grains that float high in the room.")
def views(c):
    page(c, FULL, 2.8)
    c.segment((0.4, 0.9), (13.0, 0.9), color=GREY, width=1.0)
    person(c, 1.3, 0.9, 5.2, colour="ink")
    rng = random.Random(8)
    mouth = (1.95, 5.35)
    for k, (speed, r) in enumerate(((1.5, 0.2), (2.1, 0.17), (2.8, 0.15), (3.5, 0.13))):
        way = [(mouth[0] + speed * t, mouth[1] - 0.5 * 2.4 * t * t) for t in [i / 40 for i in range(81)]]
        way = [p for p in way if p[1] > 0.95 + r]
        c.path(way, color=tint(WATER, 0.6), width=0.7, dash="dashed", layer=BACK)
        for i in (len(way) // 3, 2 * len(way) // 3, len(way) - 1):
            drop(c, *way[i], r)
    for k in range(46):
        u = rng.random()
        x, y = 2.6 + 9.8 * u, 5.35 + 0.35 * u + (0.25 + 1.0 * u) * (2 * rng.random() - 1) * 0.8
        if u < 0.28:
            c.circle((x, y), 0.09 - 0.15 * u, fill=WATER, color=WATER, width=0.3, layer=MARK)
        else:
            c.circle((x, y), 0.045, fill=GREY, color=GREY, width=0.3, layer=MARK)
    words(c, 9.6, 2.6, ["the large ones fall", "in some seconds"], colour=WATER)
    words(c, 9.6, 4.0, "the small ones dry, and their grains float for hours")
    words(c, 13.2, 0.45, "the sizes are drawn too large", pos="left", colour="mutedtext")
