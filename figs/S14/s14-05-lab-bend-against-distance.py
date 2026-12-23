"""S14, Chapter 5, fig:une-lab-bend-against-distance. Empty axes for the readings of the home lab."""

from _s14_05 import ph, words
from chb.figlib import WIDE, figure


@figure("s14-05-lab-bend-against-distance", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Empty axes. Along the bottom the distance of the balloon from 0 to 12 centimetres, with marks at 3, 6 and 10. Upward the bend from 0 to 30 millimetres.")
def empty(c):
    f = ph.Frame(c, (0, 12), (0, 30), box=(0, 0, 9.0, 4.7))
    f.axes("", "", xticks=(0, 3, 6, 10, 12), yticks=range(0, 31, 5))
    words(c, (4.5, -0.95), "distance of the balloon in cm", size="footnotesize")
    words(c, (0.15, 5.05), "bend in mm", size="footnotesize", pos="right")
