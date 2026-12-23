"""S2, Chapter 2, fig:thw-sock-round-ice. A sock cut open round a cup with ice."""

import math

import numpy as np
from _s2 import CM, INK, TABLE, WATER, WATER_EDGE, Art, box, ground, page, spline
from _s2_02 import CUP, CUP_LINE, WOOL, WOOL_LINE
from _s2_ice import CRACK, ICE, ICE_LINE

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-sock-round-ice", size=(FULL, 2.6), kind="drawing",
        alt=("A plastic cup with a block of ice and a little water stands on a table. A thick red woolly sock is pulled over the cup, over "
             "its top too. Sock and cup are cut open. The room round them is light orange, for warm. The words are warm room, wool and cold "
             "ice."))
def sock_round_ice(c):
    page(c, FULL, 2.6)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.6 - 0.05)
    ground(c, *b, floor=0.75, wall="#FDE9C9", under=TABLE)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=2)
    a = Art(c, (6.3, 0.75))
    out = [(-2.0, 0.03), (-2.2, 1.0), (-2.45, 2.6), (-2.4, 4.0), (-1.7, 4.75), (-0.4, 5.0), (1.2, 5.15), (2.7, 5.2), (3.7, 4.95), (3.95, 4.4), (3.5, 3.95), (2.7, 3.9), (2.42, 3.2), (2.3, 1.6), (2.0, 0.03)]
    inn = [(-1.48, 0.03), (-1.68, 1.0), (-1.92, 2.6), (-1.92, 3.8), (-1.45, 4.25), (-0.4, 4.45), (0.6, 4.48), (1.45, 4.35), (1.9, 3.95), (1.93, 3.6), (1.92, 3.2), (1.88, 2.6), (1.8, 2.0), (1.68, 1.0), (1.48, 0.03)]
    o, f = spline(out, closed=False), spline(inn, closed=False)
    a.shape(o, WOOL, None)
    for k in range(5, len(o) - 4, 5):
        j = int(k * (len(f) - 1) / (len(o) - 1))
        m = (np.array(o[k]) + np.array(f[j])) / 2
        if math.dist(o[k], f[j]) < 0.95:
            a.stroke([o[k], m + np.array((0.05, 0.05)), f[j]], WOOL_LINE, 1.0)
    for t in ([(2.35, 5.15), (2.2, 4.7), (2.3, 4.0)], [(3.0, 5.12), (2.9, 4.6), (2.95, 3.95)], [(3.55, 4.95), (3.4, 4.5), (3.45, 4.0)], [(2.0, 3.7), (2.2, 3.75), (2.6, 3.7)]):
        a.stroke(t, WOOL_LINE, 1.0)
    a.shape(f, "#FFF9EA", None)
    a.stroke(o, WOOL_LINE, 1.8, soft=False)
    a.stroke(f, WOOL_LINE, 1.3, soft=False)
    cup = [(-1.75, 3.6), (-1.35, 0.1), (1.35, 0.1), (1.75, 3.6)]
    a.shape(cup, CUP, None, opacity=0.4)
    a.shape([(-1.41, 0.65), (-1.35, 0.13), (1.35, 0.13), (1.41, 0.65)], WATER, WATER_EDGE, 1.0)
    a.shape(spline([(-1.15, 0.2), (-1.28, 1.2), (-1.3, 2.05), (-1.0, 2.35), (0, 2.42), (1.0, 2.35), (1.3, 2.05), (1.28, 1.2), (1.15, 0.2), (0, 0.16)]), ICE, ICE_LINE, 1.4)
    for q in ([(-0.95, 2.0), (-0.7, 1.7), (-0.85, 1.4)], [(0.75, 2.1), (0.95, 1.8), (0.8, 1.55)], [(-0.5, 0.75), (-0.3, 0.55), (-0.45, 0.35)], [(0.6, 0.8), (0.5, 0.5)]):
        a.stroke(q, CRACK, 2.2)
    a.stroke(cup, CUP_LINE, 2.4, soft=False)
    a.word((0, 1.15), "cold ice", size="large")
    a.stroke([(3.3, 4.55), (4.5, 3.85)], INK, 1.2, soft=False)
    a.dot((3.28, 4.56), 0.07)
    a.word((5.0, 3.65), "wool", size="large")
    a.word((-4.2, 3.0), "warm room", size="large")
