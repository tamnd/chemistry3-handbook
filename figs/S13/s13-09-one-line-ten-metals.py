"""S13, Chapter 9, fig:mos-one-line-ten-metals. The root of the frequency against the proton number, with the best straight line."""

from _s13_09 import RED, STRONG, SYMBOL, TEAL, TEN, on_line, root

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-09-one-line-ten-metals", size=(FULL, 3.2), kind="graph", aspect="auto",
        alt="A graph of the root of the frequency against the proton number from 19 to 31. Ten points for calcium, titanium to zinc lie on one straight line that goes from 0.94 at 20 to 1.44 at 30. At 21 the line has no point.")
def line(c):
    ph.plot_frame(c, 19, 31, 0.85, 1.5, "Z", r"\sqrt{f}", xticks=range(20, 31), yticks=(0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5))
    c.segment((19, on_line(19)), (31, on_line(31)), color=TEAL, width=1.2)
    for z in TEN:
        c.point((z, root(STRONG[z])), color=RED, r=2.3)
        c.label((z, root(STRONG[z])), rf"\mathrm{{{SYMBOL[z]}}}", pos="above left", size="small", gap=3)
