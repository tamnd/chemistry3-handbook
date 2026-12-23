"""Q1, Chapter 7, fig:gue-bell-for-atom. The best bell and the right function of hydrogen, and the ratio of the two densities."""

from _q1_07 import BEST, FULL, GREY, INK, PLUS, SQUARE, bell, frame, np, page, right, text

from chb.figlib import figure

H = 2.8
RATIO = lambda r: (bell(BEST)(r) / right(r)) ** 2
assert [round(RATIO(r), 3) for r in (0, 2, 4)] == [0.240, 1.363, 0.084] and RATIO(6) < 0.001


@figure("q1-07-bell-for-an-atom", size=(FULL, H), kind="graph",
        alt="Left: along a line through the nucleus the right function has a sharp tip of the height 0.56, and the best bell has a round top at 0.28. Right: the ratio of the densities starts at 0.24, rises over 1 to 1.4 "
            "near 2 bohr and falls to 0.08 at 4 bohr and to nearly nothing at 6.")
def atom(c):
    page(c, FULL, H)
    f = frame(c, (-4, 4), (0, 0.6), (1.0, 1.1, 6.0, 6.2))
    f.axes("", r"\phi", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.2, 0.4, 0.6], over=0.15)
    text(c, 3.5, 0.2, "distance (bohr)", INK)
    xs = np.linspace(-4, 4, 401)
    c.path([f(x, right(x)) for x in xs], color=GREY, width=1.3, dash="dashed")
    c.path([f(x, bell(BEST)(x)) for x in xs], color=PLUS, width=1.8)
    text(c, *f(0.5, 0.5), "right", INK, "right", gap=3)
    text(c, *f(-1.1, 0.24), "bell", PLUS, "above left", gap=3)
    g = frame(c, (0, 6), (0, 1.5), (7.8, 1.1, 12.8, 6.2))
    g.axes("", r"\mathrm{bell/right}", xticks=range(7), yticks=[0, 0.5, 1, 1.5], over=0.15)
    text(c, 10.3, 0.2, "distance (bohr)", INK)
    c.segment(g(0, 1), g(6, 1), color=GREY, width=1.3, dash="dashed")
    c.path([g(r, RATIO(r)) for r in np.linspace(0, 6, 241)], color=SQUARE, width=1.8)
    c.point(g(0, RATIO(0)), color=SQUARE, r=2.4)
    text(c, *g(0.1, 0.16), "too little", INK, "right", gap=8)
    text(c, *g(2.55, 1.32), "too much", INK, "right", gap=0)
    text(c, *g(4.3, 0.3), "too little", INK, "right", gap=2)
