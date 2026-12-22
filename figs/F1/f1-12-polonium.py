"""F1, Chapter 12, fig:apx-polonium. The straight line and the exponential for 300 days."""

from _f1_12 import EXACT, SHORT, K, curve, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-12-polonium", size=(FULL, 2.9), kind="graph",
        alt="The share of polonium that is left against the time, up to 300 days. A straight line falls from 1 to zero at 200 days and goes on below "
            "zero. The exponential starts in the same direction, bends away and is at 0.37 after 200 days. A small grey box at the upper left shows "
            "the first 30 days, where the two cannot be told apart.")
def polonium(c):
    f = ph.Frame(c, (0, 300), (-0.32, 1.0), box=(0, 0, 18.5, 9.4))
    c.polygon([f(0, 0.8), f(30, 0.8), f(30, 1.02), f(0, 1.02)], fill="#E9E9E6", color="none", width=0)
    f.axes("t", "", r"\mathrm{d}", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    c.text((0.3, 9.9), "share that is left", pos="right", gap=0)
    c.curve(f.fn(curve, 0, 300), color=EXACT, width=1.9)
    end = 1 / K
    c.segment(f(0, 1), f(end, 0), color=SHORT, width=1.6)
    c.segment(f(end, 0), f(258, line(258)), color=SHORT, width=1.2, dash="dashed")
    c.segment(f(200, 0), f(200, curve(200)), color="muted", width=0.8, dash="dashed")
    c.points([f(200, curve(200))], color=EXACT, r=2.8)
    c.points([f(end, 0)], color=SHORT, r=2.8)
    c.label(f(200, curve(200)), "0.37", pos="above right", gap=5, color=EXACT)
    c.label(f(108, curve(108)), r"\mathrm{e}^{-kt}", pos="above right", gap=5, color=EXACT)
    c.label(f(100, line(100)), "1 - kt", pos="below left", gap=5, color=SHORT)
    c.text(f(222, -0.2), "less than nothing", pos="left", gap=0, color=SHORT)
