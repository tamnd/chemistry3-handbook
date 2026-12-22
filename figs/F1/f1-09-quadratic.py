"""F1, Chapter 9, fig:eig-quadratic. The determinant of M minus lambda is a parabola in lambda, and its zeros are the factors."""

from _f1_09 import FIRST, KEEP, OTHER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def p(x):
    return x * x - 1.69 * x + 0.69


assert abs(p(1)) < 1e-12 and abs(p(0.69)) < 1e-12 and p(0) == 0.69 and round(p(0.845), 3) == -0.024


@figure("f1-09-quadratic", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A parabola against lambda from 0 to 1.6. It starts at 0.69, falls, crosses zero at 0.69, stays a little below zero, and "
            "crosses zero again at 1.")
def quadratic(c):
    ph.plot_frame(c, 0, 1.6, -0.2, 0.8, "", "", xticks=(0, 0.5, 1.0, 1.5), yticks=(0, 0.4, 0.8))
    c.path([(0, 0), (1.6, 0)], color="ink", width=0.8)
    c.function(p, 0, 1.6, color=FIRST, width=1.7)
    for x, colour, words, pos in ((0.69, OTHER, "0.69", "below left"), (1, KEEP, "1", "below right")):
        c.point((x, 0), color=colour, r=2.8)
        c.text((x, 0), words, pos=pos, gap=4, color=colour)
    c.text((0.2, 0.52), "area for each λ", pos="right", gap=0, color=FIRST)
    c.text((1.6, -0.2), "λ", pos="above left", gap=5)
