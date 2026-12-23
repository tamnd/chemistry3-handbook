"""P4, Chapter 11, fig:hel-three-constants. The curve of glucose as the sum of three straight lines."""

from _p4_11 import BACK, FORWARD, FULL, GREY, K0, KH, KOH, KW, frame, math, page, ph_law

from chb.figlib import figure

LEFT, RIGHT = -math.log10(K0 / KH), -math.log10(KOH * KW / K0)
assert (round(LEFT, 1), round(RIGHT, 1)) == (1.4, 7.8)


@figure("p4-11-three-constants", size=(FULL, 2.9), kind="graph",
        alt="The rate constant in powers of ten against the pH. A line that falls, a flat line and a line that rises cross at pH 1.4 and at pH 7.8. "
            "A thick curve follows the highest of the three and rounds both corners.")
def three(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 10), (-3, 1), (1.5, 1.05, 12.9, 6.6))
    f.axes("\\mathrm{pH}", "k'", "", "1/min", xticks=range(0, 11, 2), yticks=(-3, -2, -1, 0, 1), over=0.3,
           yticklabels=["0.001", "0.01", "0.1", "1", "10"])
    lg = math.log10
    f.curve(lambda x: lg(ph_law(x)), 0, 9.5, color="ink", width=2.6, n=300)
    c.segment(f(0, lg(KH)), f(lg(KH) + 3, -3), color=FORWARD, width=1.2, dash="dashed")
    c.segment(f(-lg(KW) - lg(KOH) - 3, -3), f(9.5, lg(KOH * KW) + 9.5), color=BACK, width=1.2, dash="dashed")
    c.segment(f(0, lg(K0)), f(10, lg(K0)), color=GREY, width=1.2, dash="dashed")
    for x in (LEFT, RIGHT):
        c.helper(f(x, -3), f(x, lg(K0)))
    c.text(f(LEFT, -3), "1.4", pos="above right", gap=2)
    c.text(f(RIGHT, -3), "7.8", pos="above right", gap=2)
    c.label(f(0.95, -0.55), "k_\\mathrm{H}[\\mathrm{H^+}]", pos="right", gap=0, color=FORWARD)
    c.label(f(8.25, -0.55), "k_\\mathrm{OH}[\\mathrm{OH^-}]", pos="left", gap=0, color=BACK)
    c.label(f(4.65, lg(K0)), "k_0", pos="above", gap=5, color=GREY)
