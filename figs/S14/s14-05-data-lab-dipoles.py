"""S14, Chapter 5, fig:une-data-lab-dipoles. Empty axes for HF, HCl, HBr and HI, with one point that is there already."""

from _s14_05 import MARK, ph, words
from chb.figlib import WIDE, figure


@figure("s14-05-data-lab-dipoles", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Empty axes. Along the bottom the difference of the electronegativities from 0 to 2. Upward the dipole moment from 0 to 2 debye. One point at the "
            "lower left corner has the words two equal atoms.")
def empty(c):
    f = ph.Frame(c, (0, 2), (0, 2), box=(0, 0, 8.6, 5.3))
    ticks = [0, 0.5, 1, 1.5, 2]
    f.axes("", "", xticks=ticks, yticks=ticks)
    c.point(f(0, 0), r=2.8, color=MARK)
    words(c, f(0, 0) + (0.2, 0.33), "two equal atoms", size="footnotesize", colour=MARK, pos="right")
    words(c, (4.3, -0.95), "difference of the electronegativities", size="footnotesize")
    words(c, (0.15, 5.65), "dipole moment in debye", size="footnotesize", pos="right")
