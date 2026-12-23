"""P4, Chapter 9, fig:alo-data-lab-falloff. A sheet with powers of ten on both axes for the two curves of the lab. Only one point is drawn."""

from _p4_09 import FULL, KBAR, SIMPLE, SMALL, frame, math, page, powers, ratio, simple, text

from chb.figlib import figure

H = 3.2
SHOWN = simple(ratio(1000))
assert round(SHOWN, 3) == 0.303


@figure("p4-09-data-lab-falloff", size=(FULL, H), kind="graph",
        alt="A sheet with powers of ten on both axes: the pressure from 10 to 100000 pascals, and the share of the limit from a thousandth to 1. One point is drawn, the value of the simple law at 1000 pascals, 0.303. "
            "The rest is empty for the reader.")
def sheet(c):
    page(c, FULL, H)
    f = frame(c, (1, 5), (-3, 0), (1.6, 0.95, 12.0, 7.35))
    for a in range(1, 5):
        for k in range(1, 10):
            c.segment(f(a + math.log10(k), -3), f(a + math.log10(k), 0), color="muted", width=0.6 if k == 1 else 0.2)
    for a in range(-3, 0):
        for k in range(1, 10):
            c.segment(f(1, a + math.log10(k)), f(5, a + math.log10(k)), color="muted", width=0.6 if k == 1 else 0.2)
    c.segment(f(5, -3), f(5, 0), color="muted", width=0.6)
    c.segment(f(1, 0), f(5, 0), color="muted", width=0.6)
    xt, xl = powers(1, 5)
    yt, yl = powers(-3, 0)
    f.axes("p", KBAR, r"\mathrm{Pa}", "", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    c.circle(f(3, math.log10(SHOWN)), 0.11, n=40, color=SIMPLE, fill=SIMPLE)
    text(c, *f(2.97, math.log10(SHOWN) + 0.13), "simple law, 0.303", SIMPLE, "left", gap=0, size=SMALL)
