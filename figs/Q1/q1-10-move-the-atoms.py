"""Q1, Chapter 10, fig:ion-move-the-atoms. Two functions with their product, and the curves of the sum and the difference."""

from _q1_10 import BEST, FULL, GREY, INK, ION, MINUS, PLUS, area, atom, figure, frame, level_axis, line, np, page, proton, text, upright

H = 2.8
R = 2.5
LOW, UP = ION.two(R)[0], ION.two(R, 1.0, -1)[0]
assert (round(LOW, 4), round(UP, 4)) == (-0.5648, -0.2906) and abs(BEST - R) < 0.01


@figure("q1-10-move-the-atoms", size=(FULL, H), kind="graph",
        alt="Left, two pointed functions at two protons 2.5 bohr apart, with their product as a low shaded piece between them, flat on the top. Right, energy against distance: the curve of the sum has a shallow valley and a point near its lowest place, and the curve of the difference falls towards minus 0.5 from above, with a point at the same distance.")
def move(c):
    page(c, FULL, H)
    xs = np.unique(np.concatenate([np.linspace(-4.5, 4.5, 181), [-R / 2, R / 2]]))
    f = frame(c, (-4.5, 4.5), (0, 0.6), (0.3, 1.5, 6.3, 5.4))
    area(c, [f(-4.5, 0), *[f(x, atom(x, -R / 2) * atom(x, R / 2) * 3) for x in xs], f(4.5, 0)], PLUS, 0.65)
    for s in (-1, 1):
        c.path([f(x, atom(x, s * R / 2)) for x in xs], color=PLUS, width=1.6)
    c.segment(f(-4.5, 0), f(4.5, 0), color=INK, width=0.6)
    for s, n in ((-1, "A"), (1, "B")):
        proton(c, *f(s * R / 2, 0), 0.11, n)
    text(c, 3.3, 6.3, "two functions", size="small")
    text(c, 3.3, 5.85, "shaded: their product, three times as high")
    text(c, 3.3, 0.55, "distance 2.50 bohr")
    g = frame(c, (1, 6), (-0.68, 0), (8.3, 1.2, 12.9, 5.9))
    upright(c, g, (-0.6, -0.5, -0.4, -0.3, -0.2, -0.1), name="E")
    level_axis(c, g, range(1, 5))
    c.segment(g(1, -0.5), g(6, -0.5), color=GREY, width=0.8, dash="dashed")
    for sign, col, dash, v in ((1, PLUS, "solid", LOW), (-1, MINUS, "dashed", UP)):
        line(c, g, lambda x, sign=sign: ION.two(x, 1.0, sign)[0], 1, 6, col, 1.8, dash, 200)
        c.point(g(R, v), color=col, r=3.2)
    text(c, *g(R, UP), "difference", MINUS, "above right", gap=5)
    text(c, *g(2.7, -0.565), "sum", PLUS, "below right", gap=5)
