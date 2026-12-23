"""P4, Chapter 9, fig:alo-fall-off-curve. The opening of N2O5 in nitrogen at 25 °C: the recommended curve and the law of Lindemann."""

from _p4_09 import CENTRE, CURVE, FULL, INK, K0, KINF, SIMPLE, SMALL, amount, frame, math, opening, page, powers, ratio, simple, text

from chb.figlib import figure

H = 3.0


@figure("p4-09-fall-off-curve", size=(FULL, H), kind="graph",
        alt="The constant of the opening against the pressure of nitrogen, both on powers of ten. A thin line, the law of Lindemann, and a thick line, the recommended curve, which lies lower and bends more slowly. "
            "Both approach the same two dashed straight limits, which cross at 2300 pascals.")
def fall_off(c):
    page(c, FULL, H)
    f = frame(c, (0, 8), (-5, -0.7), (1.7, 0.95, 10.4, 6.7))
    xt, xl = powers(0, 8, 2)
    yt, yl = powers(-5, -1)
    f.axes("p", "k", r"\mathrm{Pa}", r"\mathrm{s}^{-1}", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    c.segment(f(0, math.log10(K0 * amount(1))), f(3.75, math.log10(K0 * amount(10 ** 3.75))), color=INK, width=0.8, dash="dashed")
    c.segment(f(2.6, math.log10(KINF)), f(8, math.log10(KINF)), color=INK, width=0.8, dash="dashed")
    f.curve(lambda p: math.log10(KINF * simple(ratio(10 ** p))), 0, 8, color=SIMPLE, width=1.0)
    f.curve(lambda p: math.log10(opening(10 ** p)), 0, 8, color=CURVE, width=2.6)
    x = math.log10(CENTRE)
    c.segment(f(x, -5), f(x, math.log10(KINF)), color=INK, width=0.6, dash="dotted")
    text(c, *f(x, -4.6), "centre, 2300 Pa", INK, "right", gap=4, size=SMALL)
    text(c, *f(5.0, -2.05), "recommended", CURVE, "right", gap=0, size=SMALL)
    text(c, *f(2.5, -1.62), "Lindemann", SIMPLE, "left", gap=0, size=SMALL)
    text(c, *f(5.3, -0.92), r"$k_\infty$", INK, "right", gap=0, size=SMALL)
    text(c, *f(1.1, -3.2), r"$k_0[\mathrm{M}]$", INK, "left", gap=0, size=SMALL)
