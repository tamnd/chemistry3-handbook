"""T2, Chapter 9, fig:dst-check-count. A finished drawing of another column, with letters at five places."""

from _t2_09 import FULL, Column, dot, frame, page, square, stairs, words

from chb.figlib import figure

OTHER = Column(3.0, 0.90, 0.08, 0.45)
assert round(OTHER.n, 1) == 6.9 and OTHER.feed == 4 and [round(x, 3) for x, _ in OTHER.floors] == [0.783, 0.633, 0.483, 0.363, 0.245, 0.144, 0.072]


@figure("t2-09-check-count", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve, two lines and steps with seven corners on the curve. The letter a stands at 0.90 on the diagonal, b "
            "at the second corner on the curve, c at the third corner on the upper line, d at 0.45 on the diagonal, and e at 0.08 "
            "on the diagonal.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 3.5, 1.4, 6.5)
    frame(c, g, OTHER)
    stairs(c, g, OTHER)
    two, three = OTHER.floors[1], OTHER.floors[2]
    marks = (("a", (0.90, 0.90), 0.3, -0.25), ("b", two, -0.25, 0.28), ("c", (three[0], OTHER.passes(3)), 0.28, -0.2), ("d", (0.45, 0.45), 0.3, -0.22),
             ("e", (0.08, 0.08), 0.32, -0.12))
    for t, p, dx, dy in marks:
        q = g(*p)
        dot(c, q, r=0.085)
        words(c, q[0] + dx, q[1] + dy, t)
