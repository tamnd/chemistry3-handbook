"""F1, Chapter 6, fig:var-bowl. The sum of squares over the height and the slope of a line, with the two cuts through the best line."""

from _f1_06 import HOLD_P, HOLD_T, Surface, line
from _f1_06d import BEST_B, BEST_C, LEAST, MEAN, total

from chb.figlib import WIDE, figure


def height(c, b):
    """The sum of squares in thousands of s², with the height c of the line at the mean of x."""
    return total(c - b * MEAN, b) / 1000


@figure("f1-06-bowl", size=(WIDE, 3.1), kind="graph",
        alt="A surface like a bowl over a floor with the height of the line in seconds from 110 to 140 and its slope from 1.1 to 1.8 seconds "
            "per milligram. The height of the surface is the sum of squares, up to 2500. Two cuts cross at the lowest point, at 125 "
            "seconds and 1.44 seconds per milligram, where the sum is 223.")
def bowl(c):
    s = Surface(c, height, (110, 140), (1.1, 1.8), (0, 2.6), size=(4.6, 4.6, 3.2), elevation=34)
    s.floor((110, 120, 130, 140), (1.2, 1.4, 1.6), "height $C$ (s)", "slope $B$ (s/mg)", xat=110, yat=1.8)
    s.mesh(nx=12, ny=12, k=(0.94, 0.6), line=0.4)
    s.curve(line((110, BEST_B), (140, BEST_B)), color=HOLD_T, width=1.9)
    s.curve(line((BEST_C, 1.1), (BEST_C, 1.8)), color=HOLD_P, width=1.9)
    c.point(s.at(BEST_C, BEST_B), r=2.8)
    s.upright(140, 1.8, (1, 2), "sum (1000 s²)")


assert round(1000 * height(BEST_C, BEST_B)) == round(LEAST) == 223
