"""P4, Chapter 9, fig:alo-check-read-the-curve. Two invented gases with the same limit in dense gas."""

from _p4_09 import COOL, FORMED, FULL, KBAR, SMALL, INK, frame, math, page, powers, real, text

from chb.figlib import figure

H = 2.7


@figure("p4-09-check-read-the-curve", size=(FULL, H), kind="graph",
        alt="The constant as a share of its limit against the pressure, both on powers of ten, for two invented gases A and B. Both curves become level at one. A is level above ten thousand pascals, and B only above "
            "ten million pascals.")
def read(c):
    page(c, FULL, H)
    f = frame(c, (0, 8), (-4, 0.3), (1.6, 0.95, 10.4, 6.0))
    xt, xl = powers(0, 8, 2)
    yt, yl = powers(-4, 0)
    f.axes("p", KBAR, r"\mathrm{Pa}", "", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    for name, centre, x, y, col in (("A", 1.6, 1.0, -0.45, COOL), ("B", 5.0, 4.4, -2.0, FORMED)):
        f.curve(lambda p, q=centre: math.log10(real(10 ** (p - q), 0.6)), 0 if centre < 2 else 1.03, 8, color=col, width=2.0)
        text(c, *f(x, y), name, col, gap=0)
    text(c, *f(5.2, -3.6), "invented gases", INK, "right", gap=0, size=SMALL)
