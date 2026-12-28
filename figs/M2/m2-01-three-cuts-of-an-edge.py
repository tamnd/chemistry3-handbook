"""M2, Chapter 1, fig:cub-three-cuts. A plane that cuts the edges at 1/2, 1 and 1, and the three steps to its name. The moving figure has the same name."""

from fractions import Fraction

from _m2_01 import FULL, GREY, ONE, TWO, W, Scene, page, panel, words
from chb.figlib import figure, table

CUT = (Fraction(1, 2), Fraction(1), Fraction(1))
NAME = tuple(1 / x for x in CUT)
assert NAME == (2, 1, 1)


@figure("m2-01-three-cuts-of-an-edge", size=(FULL, 2.35), kind="crystal",
        alt="Left: a cube with a shaded triangle whose corners lie at one half of the edge a, at the end of the edge b and at the end of the edge c. The corner from which we count has a mark. Right: a table with the rows cut, turn over and name; the columns a, b, c have one half, 1, 1, then 2, 1, 1, and the name is (211).")
def f(c):
    page(c, FULL, 2.35)
    panel(c, 0.05, 0.1, 6.6, 5.85, k=0.95)
    s = Scene(c, (3.4, 3.0), 3.5, 28, 17)
    s.box(colour="muted")
    pts = [tuple(float(CUT[i]) if k == i else 0.0 for k in range(3)) for i in range(3)]
    s.face(pts, ONE, 0.5, 0.65, depth=-0.2)
    for i in range(3):
        s.line((0, 0, 0), [1.0 if k == i else 0.0 for k in range(3)], "ink", 1.4)
        s.point(pts[i], 0.08, ONE)
    s.point((0, 0, 0), 0.08, TWO)
    s.paint()
    for q, t, d in (((0.72, 0, 0), "$a$", (0.0, -0.3)), ((0, 0.55, 0), "$b$", (-0.28, 0.12)), ((0, 0, 0.5), "$c$", (-0.28, 0))):
        words(c, *(s.on(q) + d), t)
    words(c, *(s.on((0.5, 0, 0)) + (0, -0.38)), r"$\tfrac12$", ONE)
    words(c, *(s.on((0, 0, 0)) + (-0.1, -0.36)), "0", TWO)
    t = table.Table(c, [[r"$\tfrac12$", "1", "1"], ["2", "1", "1"]], head=["$a$", "$b$", "$c$"], left=["cut", "turn over"],
                    widths=[1.2, 1.2, 1.2], height=0.85, at=(9.3, 4.9))
    t.tint(row=1, color=ONE)
    words(c, 8.9, 1.55, "clear", pos="left")
    words(c, 11.1, 1.55, "already whole", GREY)
    c.label((11.1, 0.75), "(211)", pos="center", size="large")
    words(c, 8.9, 0.75, "name", pos="left")
    assert W > 13
