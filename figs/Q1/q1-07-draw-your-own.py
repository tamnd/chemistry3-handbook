"""Q1, Chapter 7, fig:gue-draw-your-own. A curve through five points and its energy. The moving figure draw-your-own starts from it."""

from _q1_07 import INK, NEAR, PLUS, SQUARE, TOTAL, area, bar, frame, np, page, pieces, text, walls

from chb.figlib import figure

H = 2.8
Y = [0, 4, 8, 6, 9, 5, 0]                                          # the heights of the five points, and the two walls
E = pieces(Y)
BEST = pieces(np.sin(np.pi * np.arange(7) / 6))
assert round(BEST, 3) == 1.023 and round(E, 2) == 1.51


@figure("q1-07-draw-your-own", size=(NEAR, H), kind="graph",
        alt="Left: a box with five points at the heights 4, 8, 6, 9 and 5, joined by straight pieces from wall to wall. Right: a bar for the energy of this curve, 1.51, and a line at 1 for the lowest level.")
def own(c):
    page(c, NEAR, H)
    f = frame(c, (0, 6), (0, 10), (1.0, 0.95, 8.0, 6.2))
    f.axes("", r"\mathrm{height}", xticks=[], yticks=[0, 5, 10], over=0.2)
    area(c, f, list(zip(range(7), Y)), PLUS, 0.88)
    c.path([f(i, y) for i, y in enumerate(Y)], color=PLUS, width=1.7)
    walls(c, 1.0, 8.0, 0.95, 6.3)
    for i in range(1, 6):
        c.point(f(i, Y[i]), color=PLUS, r=3.0)
        text(c, f(i, 0)[0], 0.5, f"{i}", INK)
    g = frame(c, (0, 1), (0, 2), (9.7, 0.95, 12.0, 6.2))
    g.axes("", "E/E_1", xticks=[], yticks=[0, 0.5, 1, 1.5, 2], over=0.2)
    bar(c, g(0.5, 0)[0], g(0, 0)[1], g(0, E)[1], 0.9, SQUARE)
    c.segment(g(0, 1), g(1.1, 1), color=TOTAL, width=1.5)
    text(c, *g(0.5, E), f"{E:.2f}", INK, "above", gap=3)
