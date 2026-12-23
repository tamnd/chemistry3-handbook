"""P4, Chapter 9, fig:alo-problem-low-pressure-order. Six constants of an invented gas."""

from _p4_09 import FULL, HOT, INK, SMALL, frame, math, page, powers, rings, text

from chb.figlib import figure

H = 2.8
POINTS = ((10, 2.2e-4), (20, 4.2e-4), (40, 8.1e-4), (80, 1.52e-3), (1e4, 0.036), (2e4, 0.047))


@figure("p4-09-problem-low-pressure-order", size=(FULL, H), kind="graph",
        alt="Six open rings on axes with powers of ten: the constant from 0.0001 to 0.1 per second against the pressure from 10 to 100000 pascals. Four rings at the left lie on a steep line. Two rings at the right lie on a much "
            "flatter one.")
def six(c):
    page(c, FULL, H)
    f = frame(c, (0.7, 5), (-4, -1), (1.9, 0.95, 10.8, 6.2))
    xt, xl = powers(1, 5)
    yt, yl = powers(-4, -1)
    f.axes("p", "k", r"\mathrm{Pa}", r"\mathrm{s}^{-1}", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    rings(c, f, [math.log10(p) for p, _ in POINTS], [math.log10(k) for _, k in POINTS], HOT, r=2.8)
    text(c, *f(2.9, -3.4), "an invented gas", INK, "right", gap=0, size=SMALL)
