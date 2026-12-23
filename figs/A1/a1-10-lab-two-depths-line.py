"""A1, Chapter 10, fig:bee-lab-line. Room for the four points of the home lab, with the law and 10 percent to both sides."""

from _a1_10 import ANALYTE, STRUT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-10-lab-two-depths-line", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Empty axes: one over the depth, from 0 to 0.06 per millimetre, against the share of strong tea from 0 to 1. A line goes from zero to 0.050 at 1, with a dashed line 10 "
            "percent above it and one 10 percent below. Light strips mark the shares 0.25, 0.40, 0.60 and 0.80.")
def line(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (0, 1.05), (0, 0.06), box=(1.5, 1.35, W - 0.3, 7.5))
    for x in (0.25, 0.4, 0.6, 0.8):
        a, b = f(x - 0.012, 0)[0], f(x + 0.012, 0)[0]
        c.polygon([(a, 1.35), (b, 1.35), (b, 7.3), (a, 7.3)], fill="#E3EEFB", color=None, layer=0)
    f.axes("", "", "", "", xticks=(0, 0.25, 0.4, 0.6, 0.8, 1.0), xticklabels=("0", "0.25", "0.40", "0.60", "0.80", "1"),
           yticks=(0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06), yticklabels=("0", "0.01", "0.02", "0.03", "0.04", "0.05", "0.06"), grid=True)
    f.curve(((0, 1), (0, 0.05)), color=ANALYTE, width=1.8)
    for k in (0.9, 1.1):
        f.curve(((0, 1), (0, 0.05 * k)), color="muted", width=1.0, dash="dashed")
    c.text(f(0.9, 0.0347), STRUT + r"10\,\% less", pos="right", color="mutedtext")
    c.text(f(0.7, 0.0452), STRUT + r"10\,\% more", pos="left", color="mutedtext")
    c.text((W - 0.3, 0.35), STRUT + "share of strong tea", pos="left", color="mutedtext")
    c.text((0.15, 7.9), STRUT + "one over the depth, 1/mm", pos="right", color="mutedtext")
