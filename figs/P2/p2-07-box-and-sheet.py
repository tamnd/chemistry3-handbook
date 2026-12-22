"""P2, Chapter 7, fig:cat-box-and-sheet. One litre of the block and the area of its channel walls, both on one scale."""

import math

from _p2_07 import MARK

from chb.figlib import WIDE, figure, tint

PITCH, WIDTH = round(25.4 / math.sqrt(600), 2), 0.93   # mm, channel to channel, and the width of one, as in the text
AREA = round((100 / PITCH) ** 2, -2) * 4 * WIDTH * 100 / 1e6      # m^2 in a cube of 100 mm
assert PITCH == 1.04 and round(AREA, 1) == 3.4
LONG, HIGH = 2.1, AREA / 2.1                           # m, a sheet of this area as long as a bed
assert round(HIGH, 1) == 1.6


@figure("p2-07-box-and-sheet", size=(WIDE, 2.2), kind="drawing",
        alt="On one scale a small cube with edges of 10 centimetres, and a sheet 2.1 metres long and 1.6 metres wide. The sheet has the area of the walls in the cube.")
def box_and_sheet(c):
    s, d = 0.10, 0.045
    c.path([(0, 0), (s, 0), (s, s), (0, s)], closed=True, width=0.8, fill=tint("#8A8A8A", 0.6))
    c.path([(0, s), (d, s + d), (s + d, s + d), (s, s)], closed=True, width=0.8, fill=tint("#8A8A8A", 0.8))
    c.path([(s, 0), (s + d, d), (s + d, s + d), (s, s)], closed=True, width=0.8, fill=tint("#8A8A8A", 0.4))
    c.text((0.07, -0.12), "1 litre", pos="center")
    x = 0.62
    c.path([(x, 0), (x + LONG, 0), (x + LONG, HIGH), (x, HIGH)], closed=True, color=MARK, width=1.0, fill=tint(MARK, 0.8))
    c.text((x + LONG / 2, HIGH / 2), "the walls of its channels, 3.4 m²", pos="center", color=MARK)
    c.text((x + LONG / 2, -0.12), "2.1 m", pos="center")
    c.text((x, HIGH / 2), "1.6 m", pos="left", gap=5)
