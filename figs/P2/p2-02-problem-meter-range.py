"""P2, Chapter 2, fig:sol-exr-meter-range. For a problem: how far ten simulated readings lie from the line through the
first five."""

from _p2_02 import DYE, MARK
from _p2_02_prob import CUT, LEFT, SCATTER, SHARES, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert (round(CUT, 3), round(SLOPE, 3), round(SCATTER, 3)) == (0.004, 0.049, 0.008)
assert [round(v, 2) for v in LEFT[6:]] == [-0.0, -0.05, -0.09, -0.25]


@figure("p2-02-problem-meter-range", size=(FULL, 2.2), kind="graph",
        alt="The distance of ten points from a line, against the share of the stock. Up to 20 percent the points lie within "
            "0.01 of zero, above and below. Then they fall: 0.05 below at 25 percent, 0.09 at 30 and 0.25 at 40 percent.")
def meter_range(c):
    f = pl.Frame(c, (-1, 43), (-0.28, 0.05), box=(0, 0, 15.0, 5.2))
    f.axes("\\text{share of the stock}", "\\text{distance from the line}", xunit="\\%", xticks=[0, 10, 20, 30, 40],
           yticks=[-0.2, -0.1, 0], xticklabels=["0", "10", "20", "30", "40"], yticklabels=["-0.2", "-0.1", "0"])
    c.segment(f(-1, 0), f(43, 0), color=MARK, width=1.1)
    for x, v in zip(SHARES, LEFT, strict=True):
        c.circle(f(x, v), 0.17, color="ink", width=0.5, fill=DYE)
