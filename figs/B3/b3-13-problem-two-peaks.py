"""B3, Chapter 13, fig:sqc-problem-two-peaks. A computed trace of 13 places with two half peaks, A and G, at place 8."""

from _b3 import EDGE, note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import INK, peaks
from chb.figlib import FULL, figure

TEXT = "CATGATCAGTTCA"


@figure("b3-13-problem-two-peaks", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="A trace with peaks at the places 1 to 13. All are about equally high and have one colour, but at place 8 a green and a brown peak stand in the same place, and both are half as high as the others.")
def two_peaks(c):
    page(c, FULL, 2.1)
    x, y, s = 1.2, 0.85, 0.93
    c.segment((x - 0.7, y), (x + 12.7 * s, y), color=EDGE, width=0.9)
    curves = peaks(TEXT, 1.0, 0.21, second=((7, "G"),))
    c.path([(x + s * u, y + 2.8 * v) for u, v in curves["A"] if 6.4 < u < 7.6], color=INK["A"], width=5.0)
    for name, pts in curves.items():
        c.path([(x + s * u, y + 2.8 * v) for u, v in pts], color=INK[name], width=1.8)
    for k, a in enumerate(TEXT):
        words(c, x + s * k, y - 0.35, str(k + 1), colour="mutedtext")
        if k != 7:
            words(c, x + s * k, y + 3.15, a, colour=INK[a])
    words(c, x + 7 * s, y + 3.15, "?")
    note(c, 13.4, 4.95, "computed for this page")
