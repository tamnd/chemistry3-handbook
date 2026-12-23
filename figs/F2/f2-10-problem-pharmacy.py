"""F2, Chapter 10, fig:mel-problem-tablet. The powder of a tablet in a thin tube, cold and hot: the medicine melts and the filler does not."""

import random

from _f2_10 import CRYSTAL, MELT, crystal, tube

from chb.figlib import WIDE, figure

FILLER = "#4A4A4A"


@figure("f2-10-problem-pharmacy", size=(WIDE, 2.3), kind="drawing",
        alt="A round tablet, then two thin tubes. In the cold tube white grains and dark grey grains lie mixed. In the hot tube the white grains have become a liquid, and the grey "
            "grains lie in it.")
def tablet(c):
    c.view(-0.5, 17.0, -1.6, 5.6)
    pts = [(0.6, 1.3), (4.4, 1.3), (4.7, 1.7), (4.7, 2.5), (4.4, 2.9), (3.4, 3.15), (1.6, 3.15), (0.6, 2.9), (0.3, 2.5), (0.3, 1.7)]
    c.path(pts, closed=True, fill="white", width=1.1)
    c.path([(0.35, 2.55), (1.6, 2.35), (3.4, 2.35), (4.65, 2.55)], color=CRYSTAL, width=0.6)
    c.segment((2.5, 2.36), (2.5, 3.14), color=CRYSTAL, width=0.8)
    c.text((2.5, -1.0), "a tablet", gap=0, size="small")
    c.segment((5.7, 2.2), (7.3, 2.2), width=1.2, arrow="->")
    tube(c, 9.0, 0, "dry", seed=4, long=5.2, colours=(CRYSTAL, CRYSTAL, FILLER))
    c.text((9.0, -1.0), "cold", gap=0, size="small")
    tube(c, 13.0, 0, "clear", seed=5, long=5.2)
    rnd = random.Random(8)
    for k in range(9):
        crystal(c, 13.0 + rnd.uniform(-0.3, 0.3) * (0.6 if k < 3 else 1), 0.2 + 0.09 * k, 0.12, rnd, colour=FILLER, k=0.45)
    c.text((13.0, -1.0), "hot", gap=0, size="small")
    c.segment((13.45, 1.1), (14.4, 1.7), color=MELT, width=0.7)
    c.text((14.5, 1.75), "melt", pos="right", gap=0, size="small", color=MELT)
    c.segment((13.4, 0.35), (14.4, 0.35), color=FILLER, width=0.7)
    c.text((14.5, 0.35), "filler", pos="right", gap=0, size="small", color=FILLER)
