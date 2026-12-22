"""F1, Chapter 13, fig:num-to-and-fro. A cubic on which the tangents from 0 and from 1 lead to each other for ever."""

from _f1_13 import MINUS, PLUS, ROOT, newton

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def cube(x):
    return x ** 3 - 2 * x + 2


def cube_slope(x):
    return 3 * x * x - 2


assert newton(cube, cube_slope, 0.0, 4) == [0, 1, 0, 1, 0]
END = newton(cube, cube_slope, -2.0, 8)[-1]
assert f"{END:.3f}" == "-1.769"


@figure("f1-13-to-and-fro", size=(FULL, 2.9), kind="graph",
        alt="A curve that crosses the level line only once, at -1.77. It has a lowest point above the line, near 0.8. The tangent at 0 falls and meets the line at 1. "
            "The tangent at 1 rises to the right and meets the line at 0.")
def to_and_fro(c):
    f = ph.Frame(c, (-2.2, 1.9), (-1.4, 4.2), box=(0, 0, 14.5, 7))
    f.axes("x", "", "", "", xticks=(-2, -1, 0, 1), yticks=(), over=0.2)
    c.path([f(-2.2, 0), f(1.9, 0)], width=0.8)
    c.curve(f.fn(cube, -1.93, 1.55), color="ink", width=1.9)
    c.path([f(-0.35, 2.7), f(1, 0)], color=PLUS, width=1.4)
    c.path([f(1.6, 1.6), f(0, 0)], color=MINUS, width=1.4)
    c.points([f(0, 2), f(1, 0)], color=PLUS, r=3)
    c.points([f(1, 1), f(0, 0)], color=MINUS, r=3)
    c.points([f(END, 0)], color=ROOT, r=3.4)
    c.text(f(0.08, 2.05), "from 0 you land at 1", pos="right", gap=6, color=PLUS)
    c.text(f(1.62, 1.55), "from 1 you land at 0", pos="right", gap=6, color=MINUS)
    c.text(f(END, 0), "the only root, \u22121.77", pos="below right", gap=5, color=ROOT)
    c.view(-0.6, 19.4, -0.8, 7.7)
