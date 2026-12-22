"""P2, Chapter 2, fig:sol-calibration-line. Seven known glasses, the line through them, one unknown glass, and the residuals.
Simulated in _p2_02_light.py."""

from _p2_02 import DYE, MARK
from _p2_02_light import CUT, ERROR, FOUND, READ, SHARES, SLOPE, UNKNOWN

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert (round(FOUND, 1), round(ERROR, 2)) == (7.2, 0.15) and round(UNKNOWN, 3) == 0.347
assert (round(SLOPE, 4), round(CUT, 3)) == (0.0484, -0.002)


@figure("p2-02-calibration-line", size=(FULL, 3.4), kind="graph",
        alt="Simulated points. The absorbance of seven known glasses, from 0 to 12 percent of the stock, lies on a straight "
            "line up to 0.58. An unknown glass with 0.347 is read back to 7.2 percent. Below, the distances of the points "
            "from the line are at most 0.01.")
def calibration_line(c):
    f = pl.Frame(c, (0, 13), (-0.02, 0.68), box=(0, 0, 12.0, 5.0))
    f.axes("", "\\text{absorbance}", xticks=[0, 2, 4, 6, 8, 10, 12], xticklabels=[""] * 7, yticks=[0, 0.2, 0.4, 0.6], yticklabels=["0", "0.2", "0.4", "0.6"])
    c.segment(f(0, CUT), f(12.6, CUT + 12.6 * SLOPE), color=MARK, width=1.2)
    c.segment(f(0, UNKNOWN), f(FOUND, UNKNOWN), color="muted", width=0.8, dash="dashed")
    c.segment(f(FOUND, UNKNOWN), f(FOUND, -0.02), color="muted", width=0.8, dash="dashed")
    for x, y in zip(SHARES, READ, strict=True):
        c.circle(f(x, y), 0.12, color=None, fill="ink")
    p = f(FOUND, UNKNOWN)
    c.circle(p, 0.15, color="ink", width=0.8, fill=DYE)
    c.text((p[0] + 0.4, p[1] - 0.35), "the unknown glass: 7.2", pos="right", gap=0)
    g = pl.Frame(c, (0, 13), (-0.018, 0.018), box=(0, -2.9, 12.0, -0.7))
    g.axes("\\text{share of the stock}", "\\text{distance}", xunit="\\%", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[-0.01, 0, 0.01], yticklabels=["-0.01", "0", "0.01"])
    c.segment(g(0, 0), g(12.6, 0), color=MARK, width=1.0)
    for x, y in zip(SHARES, READ, strict=True):
        c.segment(g(x, 0), g(x, y - CUT - SLOPE * x), color="muted", width=0.8)
        c.circle(g(x, y - CUT - SLOPE * x), 0.12, color=None, fill="ink")
