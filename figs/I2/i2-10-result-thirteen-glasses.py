"""I2, Chapter 10, fig:stb-glasses-result. The thirteen points of table 3 of Bjerrum 1931, the curve of his four constants, and the curve of the
constants read off at the half heights."""
import math

from _i2 import STRUT, page
from _i2_10 import AMMONIA, GLASSES, HALF_WAY, Frame, mean

from chb.figlib import FULL, figure

H = 3.3
SOLID, DASHED, POINT = "#0F6868", "#BE123C", "#1D4ED8"


@figure("i2-10-result-thirteen-glasses", size=(FULL, H), aspect="auto", kind="graph",
        alt="Thirteen points climb from 0.5 to 3.9 without a flat piece. The solid curve goes through nearly all of them. The dashed curve lies near "
            "it in the middle and a little beside it at both ends.")
def result(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.0, 7.5, (-5, -1), (0, 4.2))
    f.axes([-5, -4, -3, -2, -1], [0, 1, 2, 3, 4])
    c.label((13.0, 0.27), r"\log[\mathrm{NH_3}]", pos="left", gap=0)
    c.label((1.5, 7.85), r"\bar n", pos="right", gap=0)
    best, read = AMMONIA["Cu"][:4], [-math.log10(v) for v in HALF_WAY]
    assert [round(v, 2) for v in best] == [4.31, 3.67, 3.04, 2.30] and [round(v, 2) for v in read] == [4.48, 3.68, 3.01, 2.16]
    f.curve(lambda x: mean(read, 10 ** x), color=DASHED, width=1.5, dash="dashed")
    f.curve(lambda x: mean(best, 10 ** x), color=SOLID, width=1.9)
    f.dots([(math.log10(g[2]), g[3]) for g in GLASSES], r=0.11, fill=POINT, color="white", width=0.8)
    c.segment((7.7, 2.6), (8.5, 2.6), color=SOLID, width=1.9)
    c.text((8.7, 2.6), STRUT + "Bjerrum's four", pos="right", gap=0, color=SOLID)
    c.segment((7.7, 2.0), (8.5, 2.0), color=DASHED, width=1.5, dash="dashed")
    c.text((8.7, 2.0), STRUT + "read at half heights", pos="right", gap=0, color=DASHED)
