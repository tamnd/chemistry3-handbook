"""P4, Chapter 11, fig:hel-curve-with-two-numbers. Where the two numbers of an enzyme sit in its curve."""

from _p4_11 import FORWARD, FULL, HIDDEN, dots, frame, full, page

from chb.figlib import figure

assert full(1) == 0.5 and full(9) == 0.9 and full(99) == 0.99


@figure("p4-11-curve-with-two-numbers", size=(FULL, 2.8), kind="graph",
        alt="The rate as a share of its top against S as a multiple of the constant, from 0 to 10. The curve is steep at first and then flatter. At 1 it "
            "has one half, at 9 it has 90 percent. A flat dashed line at 1 is the top, and a steep dashed line is the slope of the start.")
def curve(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 10), (0, 1), (1.3, 1.05, 11.9, 5.9))
    f.axes("[\\mathrm{S}]/K_\\mathrm{M}", "r_0/r_\\mathrm{max}", "", "", xticks=(0, 1, 5, 10), yticks=(0, 0.5, 1), over=0.3)
    c.segment(f(0, 1), f(10, 1), color="ink", width=1.0, dash="dashed")
    c.segment(f(0, 0), f(1, 1), color=HIDDEN, width=1.2, dash="dashed")
    f.curve(full, 0, 10, color=FORWARD, n=400)
    dots(c, f, (1, 9), (0.5, 0.9), "ink", 2.2)
    c.helper(f(1, 0), f(1, 0.5))
    c.text(f(1.05, 0.47), "half way up", pos="below right", gap=5)
    c.text(f(9, 0.9), "90 percent", pos="below", gap=7)
    c.text(f(5, 1), "the top", pos="above", gap=4)
    c.text(f(1.02, 0.86), "slope of the start", pos="right", gap=6, color=HIDDEN)
