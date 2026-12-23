"""Q1, Chapter 1, fig:col-slope-zero. The slope of the sum against r."""

from _q1 import MINUS, PLUS, page
from _q1_01 import A, A0, B, graph, total

from chb.figlib import WIDE, figure


def slope(r):
    return -2 * A / r ** 3 + B / r ** 2


assert abs(slope(A0)) < 1e-12 and abs((total(60.01) - total(59.99)) / 0.02 - slope(60)) < 1e-6
TOP = max(range(54, 200), key=slope)
assert TOP == 79 and round(slope(TOP), 3) == 0.076


@figure("q1-01-slope-is-zero-here", size=(WIDE, 2.7), kind="graph", aspect="auto",
        alt="A graph of the slope against r from 20 to 200 picometres. The curve comes up steeply from negative values, crosses zero "
            "at 52.9 picometres, reaches its highest value near 80 picometres and falls slowly towards zero.")
def slope_zero(c):
    page(c, WIDE, 2.7)
    f = graph(c, (0, 200), (-0.6, 0.2), (1.4, 1.25, 10.3, 5.9), (0, 50, 100, 150, 200), (-0.6, -0.4, -0.2, 0, 0.2), "$r$ in pm", "slope in eV/pm", zero=True)
    lo = next(r / 10 for r in range(200, 600) if slope(r / 10) > -0.6)
    f.curve(slope, lo, A0, color=MINUS, width=1.9)
    f.curve(slope, A0, 200, color=PLUS, width=1.9)
    c.points([f(A0, 0)], color="ink", r=2.8)
    c.text(f(A0, 0), "52.9 pm", pos="below right", gap=5)
    c.text(f(45, -0.35), "on the way out the sum falls", pos="right", gap=4, color=MINUS)
    c.text(f(110, 0.09), "it rises again", pos="above", gap=2, color=PLUS)
