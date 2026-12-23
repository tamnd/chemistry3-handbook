"""P4, Chapter 9, fig:alo-check-limit. The constant of an invented gas with three marks; no order is named."""

from _p4_09 import FULL, INK, SIMPLE, SMALL, frame, math, page, powers, simple, text

from chb.figlib import figure

H = 2.7
MARKS = ((1.5, "left"), (4, "middle"), (6.5, "right"))


def lg(p):
    """log10 of the constant (1/s) at the pressure 10^p Pa: limit 0.1 per second and centre 10^4 Pa."""
    return -1 + math.log10(simple(10 ** (p - 4)))


@figure("p4-09-check-limit", size=(FULL, H), kind="graph",
        alt="The constant of an invented gas against the pressure, both on powers of ten. The curve rises on the left, bends and is level on the right. Three open rings on it: at 30 pascals, "
            "at ten thousand pascals and at three million pascals.")
def limit(c):
    page(c, FULL, H)
    f = frame(c, (1, 7), (-4.2, -0.6), (1.8, 0.95, 10.4, 6.0))
    xt, xl = powers(1, 7)
    yt, yl = powers(-4, -1)
    f.axes("p", "k", r"\mathrm{Pa}", r"\mathrm{s}^{-1}", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    f.curve(lg, 1, 7, color=SIMPLE, width=1.8)
    for p, name in MARKS:
        c.point(f(p, lg(p)), color=INK, hollow=True, r=3.0)
        text(c, *f(p, lg(p)), name, INK, "below right", gap=5, size=SMALL)
    text(c, *f(4.4, -3.6), "an invented gas", SIMPLE, "right", gap=0, size=SMALL)
