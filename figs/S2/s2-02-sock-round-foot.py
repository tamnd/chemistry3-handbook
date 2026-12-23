"""S2, Chapter 2, fig:thw-sock-round-foot. A sock cut open round a warm foot."""

import numpy as np
from _s2 import CM, FLOOR, INK, Art, box, ground, page, spline
from _s2_02 import WOOL, WOOL_LINE

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-sock-round-foot", size=(FULL, 2.4), kind="drawing",
        alt=("A foot and a part of the leg from the side, inside a red woolly sock that is cut open. The wool is a thick layer all round "
             "the foot. The room round the sock is light blue, for cool. The words are cool room, wool and warm foot."))
def sock_round_foot(c):
    page(c, FULL, 2.4)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.4 - 0.05)
    ground(c, *b, floor=0.8, wall="#E4F0F7", under=FLOOR)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=2)
    a = Art(c, (5.3, 0.8))
    out = [(-1.55, 5.0), (-1.6, 3.2), (-1.75, 1.4), (-1.6, 0.35), (-0.8, 0.02), (1.5, 0.02), (3.6, 0.02), (4.5, 0.4), (4.55, 1.1), (3.7, 1.75), (2.2, 2.15), (1.35, 2.75), (1.2, 3.6), (1.15, 5.0)]
    foot = [(-1.05, 5.0), (-1.1, 3.2), (-1.25, 1.5), (-1.1, 0.75), (-0.6, 0.48), (1.5, 0.48), (3.4, 0.48), (3.98, 0.65), (4.0, 1.0), (3.45, 1.35), (2.0, 1.72), (0.95, 2.45), (0.72, 3.6), (0.68, 5.0)]
    o, f = spline(out, closed=False), spline(foot, closed=False)
    a.shape(o, WOOL, None)
    for k in range(8, len(o) - 6, 5):                       # threads across the wool
        j = int(k * (len(f) - 1) / (len(o) - 1))
        m = (np.array(o[k]) + np.array(f[j])) / 2
        a.stroke([o[k], m + np.array((0.05, 0.05)), f[j]], WOOL_LINE, 1.0)
    a.shape(f, "#B97F56", None)
    a.stroke(o, WOOL_LINE, 1.8, soft=False)
    a.stroke(f, "#5A3723", 1.4, soft=False)
    for p in ([(3.45, 1.32), (3.6, 1.15), (3.95, 1.1)],):
        a.stroke(p, "#5A3723", 1.2)
    a.stroke([(-1.55, 5.0), (1.15, 5.0)], WOOL_LINE, 1.4, soft=False)
    a.word((0.85, 1.05), "warm foot", size="large", color="#FFFFFF")
    a.stroke([(3.9, 1.35), (5.0, 2.55)], INK, 1.2, soft=False)
    a.dot((3.88, 1.33), 0.07)
    a.word((5.5, 2.75), "wool", size="large")
    a.word((-3.5, 2.6), "cool room", size="large")
