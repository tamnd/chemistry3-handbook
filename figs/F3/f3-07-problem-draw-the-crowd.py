"""F3, Chapter 7, fig:rep-problem-draw-the-crowd. One range from four readings, the true value, and ten empty rows."""

from _f3_07 import RANGE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MIDDLE, HALF = 0.35, 1.5                         # in standard deviations of one reading; an average range is 3.18 * 0.92 / 2 = 1.47


@figure("f3-07-problem-draw-the-crowd", size=(WIDE, 2.7), aspect="auto", kind="drawing",
        alt="Eleven rows, numbered from 1 to 11, with one upright line through all of them for the true value. In the first row a range is "
            "drawn that holds the line, with its middle a little to the right. The other ten rows are empty.")
def draw_the_crowd(c):
    f = ph.Frame(c, (-3.6, 3.6), (0, 12.2))
    c.path([f(0, 0.3), f(0, 11.6)], color="ink", width=1.0)
    c.text(f(0, 12.2), "true value", gap=0)
    for i in range(11):
        y = 11 - i
        c.path([f(-3.1, y - 0.42), f(3.5, y - 0.42)], color="muted", width=0.3)
        c.text(f(-3.2, y), str(i + 1), pos="left", gap=0)
    c.segment(tuple(f(MIDDLE - HALF, 11)), tuple(f(MIDDLE + HALF, 11)), color=RANGE, width=2.2)
    c.point(f(MIDDLE, 11), color=RANGE, r=2.4)
