"""P4, Chapter 14, fig:osc-steepest. The rate against the part that is done: a hill, and a slope for a plain reaction."""

from _p4_14 import FORMED, GREY, WIDE, frame, page

from chb.figlib import figure


@figure("p4-14-steepest-moment", size=(WIDE, 2.3), kind="graph",
        alt="The rate against the part of A that has reacted. The curve of A plus B gives 2 B is a hill: nearly zero at the start, highest when half "
            "has reacted, zero at the end. A dashed straight line for a reaction of the first order starts at its highest value and falls to zero.")
def hill(c):
    page(c, WIDE, 2.3)
    f = frame(c, (0, 1), (0, 0.3), (1.6, 1.0, 9.9, 5.0))
    f.axes("\\text{part that has reacted}", "r", "", "k\\,a_0^2", xticks=(0, 0.5, 1), yticks=(0, 0.1, 0.2, 0.3), over=0.2)
    f.curve(lambda x: 0.25 * (1 - x), 0, 1, color=GREY, dash="dashed")
    f.curve(lambda x: (1 - x) * (0.001 + x), 0, 1, color=FORMED, width=1.8)
    c.segment(f(0.5, 0), f(0.5, 0.25), color="muted", width=0.7, dash="dashed")
    c.point(f(0.4995, 0.2505), color=FORMED, r=2.6)
    c.text(f(0.5, 0.275), "as much A as B", pos="center", color=FORMED)
    c.text(f(0.05, 0.02), "no helper yet", pos="right", gap=6)
    c.text(f(0.8, 0.22), "no fuel left", pos="right", gap=0)
    c.path([f(0.96, 0.2), f(0.985, 0.04)], width=0.7, color="muted", arrow="->")
