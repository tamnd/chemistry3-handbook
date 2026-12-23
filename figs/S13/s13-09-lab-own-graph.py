"""S13, Chapter 9, fig:mos-lab-own-graph. The empty axes of the lab, with the point of copper as an example."""

from _s13_09 import RED, STRONG, root

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-09-lab-own-graph", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="Empty axes with a grid: the place from 19 to 31 to the right, and the root from 0.9 to 1.5 upwards. One point is drawn, copper, at the place 29 and the root 1.39, with dashed lines to both axes.")
def axes(c):
    ph.plot_frame(c, 19, 31, 0.9, 1.5, "Z", r"\sqrt{f}", xticks=range(20, 31), yticks=(0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5))
    q = root(STRONG[29])
    c.segment((29, 0.9), (29, q), color=RED, width=1.0, dash="dashed")
    c.segment((19, q), (29, q), color=RED, width=1.0, dash="dashed")
    c.point((29, q), color=RED, r=2.8)
    c.label((29, q), r"\mathrm{Cu}", pos="above left", gap=4)
