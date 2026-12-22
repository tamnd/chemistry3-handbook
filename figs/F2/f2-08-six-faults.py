"""F2, Chapter 8, fig:dis-six-faults. Six stills on paper, each with one fault."""

import math

from _f2_08 import BOTTOM, SLOPE, STEEL, bath, block, grip, rod, still

from chb.figlib import FULL, figure

BLUE = "#3B78A8"


@figure("f2-08-six-faults", size=(FULL, 3.6), panels=6, cols=3, kind="apparatus",
        alt="Six stills. In the first a stopper closes the neck of the receiver round the end of the condenser. In the second the water goes in at the upper joint of the condenser. In the third the bulb "
            "of the thermometer is far above the side arm. In the fourth the flask is full up to the neck. In the fifth the bath stands on a solid block. In the sixth no clamp holds the flask.")
def faults(*cs):
    for k, c in enumerate(cs):
        c.view(-12.0, 25.5, BOTTOM - 0.4, 23.0)
        if k == 4:
            block(c, 0, -2.8, BOTTOM, w=9.5)
            bath(c)
        s = still(c, heat=k != 4, stands=k != 5, drop=False, collected=6, inside=255 if k == 3 else 110)
        x, y = s.end
        if k == 0:
            for m in (-1, 1):
                c.path([(x + m * 1.3, y + 0.8), (x + m * 0.5, y + 0.8), (x + m * 0.5, y + 2.8), (x + m * 1.5, y + 2.8)], closed=True, fill=STEEL, width=0.6)
        if k == 2:
            jx, jy = s.joint
            c.path([(jx - 0.62, jy + 0.2), (jx + 0.62, jy + 0.2), (jx + 0.62, jy + 4.9), (jx - 0.62, jy + 4.9)], closed=True, fill="white", color=None)
            c.path([(jx - 0.75, jy - 0.9), (jx - 0.75, jy + 5.0)], width=1.0)
            c.circle((jx, jy + 4.75), 0.5, fill="#C2183C", width=0.5)
        if k == 5:
            q = (s.mid[0] - 1.6, s.mid[1] + 1.6 * math.tan(math.radians(SLOPE)))
            rod(c, q[0], BOTTOM, s.mid[1] + 3.4)
            grip(c, q, w=0.9, h=3.6, angle=-SLOPE)
        low, high = s.water_in, s.water_out
        if k == 1:
            c.arrow((high[0], high[1] + 3.2), (high[0], high[1] + 0.2), color=BLUE, width=1.3)
            c.arrow((low[0], low[1] - 0.2), (low[0], low[1] - 3.2), color=BLUE, width=1.3)
        else:
            c.arrow((low[0], low[1] - 3.2), (low[0], low[1] - 0.2), color=BLUE, width=1.3)
            c.arrow((high[0], high[1] + 0.2), (high[0], high[1] + 3.2), color=BLUE, width=1.3)
