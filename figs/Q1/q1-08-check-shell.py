"""Q1, Chapter 8, fig:hli-check-shell. Three places on the curve of the energy in a cloud."""

from _q1_08 import INK, MOST, PUSH, frame, page, potential, text

from chb.figlib import figure

H = 2.4


@figure("q1-08-check-shell", size=(MOST, H), kind="graph",
        alt="The energy of a second electron in a cloud against the distance. The curve starts flat at the left and falls, first steeply and then slowly. A lies in the flat part near the middle, B where the curve is steepest, and C far out.")
def check(c):
    page(c, MOST, H)
    f = frame(c, (0, 4), (0, 1.1), (0.9, 0.95, 10.6, 5.35))
    f.axes(r"\mathrm{distance}", r"\mathrm{energy}", "", "", xticks=(), yticks=(), over=0.3)
    f.curve(potential, 0, 4, color=PUSH, width=2.0)
    slope = lambda x: (potential(x - 0.01) - potential(x + 0.01)) / 0.02
    top = max((slope(0.02 * i), 0.02 * i) for i in range(2, 200))[1]
    assert abs(top - 0.76) < 0.1
    for x, name in ((0.12, "A"), (0.72, "B"), (3.2, "C")):
        c.point(f(x, potential(x)), r=2.8, color=INK)
        text(c, *f(x, potential(x)), name, INK, "above right", gap=4, size="")
