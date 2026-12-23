"""Q1, Chapter 7, fig:gue-problem-bump. A box with a bump in the middle third, and three hand drawings of the cloud."""

from _q1_07 import FULL, INK, POTENTIAL, SQUARE, frame, math, page, psi, solve, step_matrix, text, tint, under, walls

from chb.figlib import figure

H = 2.4
M = step_matrix(3, high=4.0, a=1 / 3, b=2 / 3)
_e, _v = solve(M)
RIGHT = lambda x: (_v[0][0] * psi(1, x) + _v[2][0] * psi(3, x)) ** 2
assert abs(M[0][0] - 3.436) < 6e-4 and round(_e[0], 3) == 3.060 and round(RIGHT(0.5), 2) == 1.14 and round(RIGHT(0.29), 2) == 1.47
CLOUDS = (("A", lambda x: 2 * math.sin(math.pi * x) ** 2), ("B", RIGHT), ("C", lambda x: 1.9 * math.sin(2 * math.pi * x) ** 2))


@figure("q1-07-problem-well-with-a-bump", size=(FULL, H), kind="graph",
        alt="Left: a box whose floor has a bump in the middle third, 4 energy units high. Right: three clouds in the box. A has one hill in the middle. B has two hills with a shallow dip between them. C has two hills with nothing between.")
def bump(c):
    page(c, FULL, H)
    f = frame(c, (0, 1), (0, 6), (1.0, 1.2, 4.0, 5.2))
    c.path([f(1 / 3, 0), f(2 / 3, 0), f(2 / 3, 4), f(1 / 3, 4)], closed=True, color=None, fill=tint(POTENTIAL, 0.75))
    c.path([f(0, 0), f(1 / 3, 0), f(1 / 3, 4), f(2 / 3, 4), f(2 / 3, 0), f(1, 0)], color=POTENTIAL, width=1.9)
    walls(c, 1.0, 4.0, 1.2, 5.3, floor=False)
    text(c, *f(0.5, 4), "$4E_1$", INK, "above", gap=4)
    text(c, 2.5, 0.6, "the box", INK)
    for i, (name, g) in enumerate(CLOUDS):
        x0 = 5.5 + i * 2.75
        h = frame(c, (0, 1), (0, 2.2), (x0, 1.2, x0 + 2.1, 5.2))
        under(c, h, g, 0, 1, SQUARE, 0.7)
        c.path([h(k / 120, g(k / 120)) for k in range(121)], color=SQUARE, width=1.6)
        walls(c, x0, x0 + 2.1, 1.2, 5.3)
        text(c, x0 + 1.05, 0.6, name, INK)
