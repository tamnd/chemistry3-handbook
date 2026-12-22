"""F1, Chapter 4, fig:slo-sign-of-slope. Technetium-99m in a washed column: the amount, and its slope below."""

from _f1_04 import AIR, FULLEST, OTHER, SLOPE, THIRD, growth, grown

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-04-sign-of-slope", size=(WIDE, 3.4), kind="graph",
        alt="Two graphs over three days, one above the other. Above, the amount of technetium rises from zero, has a flat top "
            "after 22.8 hours and falls slowly. Below, its slope starts at 0.92 per hour, is zero at the same time, and "
            "is a little below zero after it.")
def sign_of_slope(c):
    f = ph.Frame(c, (0, 72), (0, 7), box=(0, 5.9, 11.5, 9.9))
    g = ph.Frame(c, (0, 72), (-0.2, 1.0), box=(0, 0, 11.5, 4.1))
    for h in (f, g):
        low, high = h.yr
        c.polygon([h(0, low), h(FULLEST, low), h(FULLEST, high), h(0, high)], fill=tint(OTHER, 0.9), color="none", width=0)
        c.polygon([h(FULLEST, low), h(72, low), h(72, high), h(FULLEST, high)], fill=tint(SLOPE, 0.9), color="none", width=0)
    f.axes("", "", "", "", xticks=range(0, 73, 12), yticks=(0, 2, 4, 6), over=0.4)
    g.axes("t", "", "h", "", xticks=range(0, 73, 12), yticks=(0, 0.5, 1.0), yticklabels=("0", "0.5", "1.0"), over=0.4)
    c.curve(f.fn(grown), color=AIR, width=1.6)
    c.segment(f(FULLEST - 9, grown(FULLEST)), f(FULLEST + 9, grown(FULLEST)), color=THIRD, width=1.4)
    c.segment(g(0, 0), g(72, 0), color="ink", width=0.8)
    c.curve(g.fn(growth), color=SLOPE, width=1.6)
    c.segment(f(FULLEST, 0), f(FULLEST, grown(FULLEST)), color=THIRD, width=0.8, dash="dashed")
    c.segment(g(FULLEST, -0.2), g(FULLEST, 1.0), color=THIRD, width=0.8, dash="dashed")
    c.points([f(FULLEST, grown(FULLEST)), g(FULLEST, 0)], color=THIRD, r=2.8)
    c.text(f(12, 1.0), "more comes", pos="center", color=OTHER, gap=0)
    c.text(f(48, 1.0), "more goes", pos="center", color=SLOPE, gap=0)
    c.text(g(12, 0.80), "slope +", pos="center", color=OTHER, gap=0)
    c.text(g(48, 0.25), "slope −", pos="center", color=SLOPE, gap=0)
    c.text((0.25, 10.65), "technetium for 100 molybdenum", pos="right", gap=0)
    c.text((0.25, 4.7), "slope (1/h)", pos="right", gap=0)
