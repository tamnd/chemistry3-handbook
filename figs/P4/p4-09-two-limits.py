"""P4, Chapter 9, fig:alo-two-limits. The law of Lindemann on axes of powers of ten, with its two straight limits."""

from _p4_09 import COOL, FORMED, FULL, INK, KBAR, SIMPLE, SMALL, frame, math, page, powers, simple, text

from chb.figlib import figure

H = 2.9


@figure("p4-09-two-limits", size=(FULL, H), kind="graph",
        alt="The constant as a share of its limit against the amount of gas as a ratio, both on powers of ten. The curve rises with slope one on the left, bends at the ratio one, and is level on the right. "
            "Two dashed straight lines, the limits, cross at the ratio one. There the curve is at one half.")
def limits(c):
    page(c, FULL, H)
    f = frame(c, (-3, 3), (-3.3, 0.45), (1.6, 0.95, 10.4, 6.45))
    xt, xl = powers(-3, 3)
    yt, yl = powers(-3, 0)
    f.axes(r"k_0[\mathrm{M}]/k_\infty", KBAR, "", "", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    c.segment(f(-3, -3), f(0.45, 0.45), color=COOL, width=1.0, dash="dashed")
    c.segment(f(-1.4, 0), f(3, 0), color=FORMED, width=1.0, dash="dashed")
    f.curve(lambda x: math.log10(simple(10 ** x)), -3, 3, color=SIMPLE, width=2.2)
    c.circle(f(0, math.log10(0.5)), 0.1, n=30, color=SIMPLE, fill=SIMPLE)
    text(c, *f(0.12, -0.52), "one half", SIMPLE, "right", gap=3, size=SMALL)
    text(c, *f(-2.88, -1.0), "thin gas:", COOL, "right", gap=0, size=SMALL)
    text(c, *f(-2.88, -1.32), r"$k = k_0[\mathrm{M}]$", COOL, "right", gap=0, size=SMALL)
    text(c, *f(1.0, 0.24), r"dense gas: $k = k_\infty$", FORMED, "right", gap=0, size=SMALL)
    text(c, *f(0.75, -1.9), "left: wait for the gift", INK, "right", gap=0, size=SMALL)
    text(c, *f(0.75, -2.2), "right: wait for the opening", INK, "right", gap=0, size=SMALL)
