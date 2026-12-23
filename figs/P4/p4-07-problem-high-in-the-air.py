"""P4, Chapter 7, fig:hit-high-air. The free path in the air at four heights up to 30 km."""

from _p4_07 import ONE, WIDE, frame, math, page, text

from chb.figlib import figure

H = 2.55
HEIGHT, FREE = (0, 20, 25, 30), (0.0663, 0.914, 2.03, 4.41)   # km and µm, U.S. Standard Atmosphere 1976, Tables I and II


@figure("p4-07-problem-high-in-the-air", size=(WIDE, H), kind="graph",
        alt="Four points on a scale of powers of ten: the free path in the air is 66 nanometres on the ground, 0.91 micrometres at 20 km, 2.0 at 25 km and "
            "4.4 at 30 km. A dashed line joins them.")
def problem_high_in_the_air(c):
    page(c, WIDE, H)
    f = frame(c, (0, 32), (-2, 1), (1.45, 1.0, 9.9, 5.5))
    f.axes("h", r"\lambda", r"\mathrm{km}", r"\text{µm}", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(-2, -1, 0, 1), over=0.25, yticklabels=("0.01", "0.1", "1", "10"))
    for d in range(-2, 1):
        for v in range(2, 10):
            c.tick(f(0, d + math.log10(v)), (-1, 0))
            c.segment(f(0, d + math.log10(v)), f(32, d + math.log10(v)), color="muted", width=0.2, dash="dotted")
    f.curve((HEIGHT, [math.log10(v) for v in FREE]), color=ONE, width=1.0, dash="dashed")
    for h, v in zip(HEIGHT, FREE, strict=True):
        c.point(f(h, math.log10(v)), color=ONE, r=2.6)
