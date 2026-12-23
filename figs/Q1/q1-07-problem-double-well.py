"""Q1, Chapter 7, fig:gue-problem-double-well. Two equal wells, a function in each, and the area of the overlap."""

from _q1_07 import GREY, INK, NEAR, PLUS, WALL, area, frame, math, np, page, text

from chb.figlib import figure

H = 2.8
L, R = (lambda x: math.exp(-abs(x + 1.0) ** 2 / 0.95)), (lambda x: math.exp(-abs(x - 1.0) ** 2 / 0.95))
WELL = lambda x: 0.38 * (x * x - 1) ** 2


@figure("q1-07-problem-double-well", size=(NEAR, H), kind="graph",
        alt="A floor with two equal wells side by side and a low hill between them. Over each well stands a function with one hill, number 1 on the left and number 2 on the right. A grey area in the middle marks where the two overlap.")
def wells(c):
    page(c, NEAR, H)
    f = frame(c, (-3, 3), (0, 1.2), (0.8, 2.9, 11.9, 6.6))
    g = frame(c, (-3, 3), (0, 1), (0.8, 0.95, 11.9, 2.6))
    xs = np.linspace(-3, 3, 361)
    area(c, f, [(-3, 0), *((x, min(L(x), R(x))) for x in xs), (3, 0)], GREY, 0.55)
    for h, dash in ((L, "solid"), (R, "solid")):
        c.path([f(x, h(x)) for x in xs], color=PLUS, width=1.7, dash=dash)
    c.segment(f(-3, 0), f(3, 0), color=GREY, width=0.7)
    far = [x for x in np.linspace(-1.62, 1.62, 301)]
    c.path([g(x, WELL(x) * 0.85) for x in far], color=WALL, width=2.0)
    text(c, *f(-1, 1), "function 1", INK, "above", gap=4)
    text(c, *f(1, 1), "function 2", INK, "above", gap=4)
    text(c, *f(0, 0.14), "$S_{12}$", INK)
    text(c, *g(-1, 0), "well 1", INK, "below", gap=5)
    text(c, *g(1, 0), "well 2", INK, "below", gap=5)
