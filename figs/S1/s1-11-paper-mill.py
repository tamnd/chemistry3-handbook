"""S1, Chapter 11, fig:new-paper-mill. The paper mill as one long line: old paper, a tub with mash, a long net, hot rollers, a new roll."""

import numpy as np
from _s1 import CM, Art, box, drop, ground, page
from _s1_11 import MASH, MASH_LINE, arrow, basin, news, paper_roll, rail

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-paper-mill", size=(FULL, 3.1), kind="drawing",
        alt="A long line of machines. On the left old newspapers fall into a big tub with a machine that stirs a grey mash. The mash runs onto a long net on small "
            "wheels, and drops of water fall through the net into a tray. The sheet goes over and under four big rollers. On the right is a big white roll.")
def paper_mill(c):
    page(c, FULL, 3.1)
    ground(c, 0.05, 0.05, 13.4, CM * 3.1 - 0.05, floor=1.1)
    a = Art(c)
    for x, y, t in ((1.0, 5.0, 12), (1.95, 5.85, -18), (1.15, 6.55, 14)):
        news(Art(c, (x, y), 0.45, turn=t))
    basin(Art(c, (2.0, 0.75)), 1.75, 2.55)
    arrow(a, [(1.1, 4.85), (1.15, 3.8)], 3.4, 0.26)
    # the mash runs from the tub onto the net
    a.shape(box(3.55, 2.35, 4.75, 2.75, 0.1), "#9FB4CC", "#46505C", 1.2)
    a.shape([(4.6, 2.38), (4.82, 2.38), (4.95, 2.0), (4.75, 2.0)], MASH, MASH_LINE, 1.0)
    # the net, its wheels and the tray
    a.shape(box(4.85, 0.7, 8.1, 1.0, 0.08), "#BFE3F5", "#46505C", 1.2)
    rail(a.sub((0, 1.62)), 0.18, np.arange(5.0, 8.2, 0.6))
    a.stroke([(4.75, 1.84), (8.15, 1.84)], "#46505C", 1.4, soft=False)
    for x in np.arange(4.8, 8.12, 0.16):
        a.stroke([(x, 1.78), (x + 0.08, 1.9)], "#46505C", 1.0, soft=False)
    for k, x in enumerate(np.arange(5.3, 7.9, 0.43)):
        drop(a, (x, 1.18 + 0.1 * (k % 2)), 0.1)
    # the sheet over the net and round the rollers
    a.shape([(4.75, 1.9), (8.15, 1.9), (8.15, 2.02), (4.75, 2.14)], MASH, MASH_LINE, 1.0)
    rollers = [(8.75, 2.1), (9.45, 3.35), (10.15, 2.1), (10.85, 3.35)]
    r = 0.52
    way = [(8.1, 1.96), (8.45, 1.62), (8.95, 1.55), (9.2, 2.6), (9.05, 3.6), (9.45, 3.92), (9.9, 3.55), (9.72, 2.7), (9.72, 1.85), (10.15, 1.53), (10.6, 1.9), (10.42, 2.8), (10.4, 3.6), (10.85, 3.92), (11.4, 3.55)]
    for q in rollers:
        a.dot(q, r, "#C9D1D9", "#46505C", 1.4)
        a.dot(q, 0.13, "#46505C")
        a.stroke([(q[0] - 0.32, q[1] + 0.14), (q[0] - 0.12, q[1] + 0.33)], "#FFFFFF", 2.2, soft=False)
    a.stroke(way, MASH_LINE, 5.4)
    a.stroke(way, "#FFFFFF", 3.4)
    paper_roll(Art(c, (11.75, 0.75)), 1.5, 0.35)
    a.stroke([(11.35, 3.6), (11.75, 3.74)], MASH_LINE, 5.4, soft=False)
    a.stroke([(11.35, 3.6), (11.75, 3.74)], "#FFFFFF", 3.4, soft=False)
    a.word((2.0, 0.32), "mash")
    a.word((6.45, 0.32), "water")
    a.word((12.1, 0.32), "new")
    a.word((3.35, 6.3), "old")
    arrow(a, [(5.0, 4.6), (8.0, 4.6)], 3.0, 0.26)
