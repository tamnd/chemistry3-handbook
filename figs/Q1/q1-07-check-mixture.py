"""Q1, Chapter 7, fig:gue-which-side. For a check: two boxes with uneven floors and three clouds, one of which belongs to none."""

from _q1_07 import BACK, FULL, INK, POTENTIAL, SQUARE, frame, mixture, np, page, solve, step_matrix, text, under, walls

from chb.figlib import figure

H = 3.3
RIGHT = mixture(solve(step_matrix(12, 4.0, 0.5, 1.0))[1][:, 0])
MIDDLE = mixture(solve(step_matrix(12, 14.0, 1 / 3, 2 / 3))[1][:, 0])
CLOUDS = (("A", lambda x: RIGHT(1 - x) ** 2), ("B", lambda x: RIGHT(x) ** 2), ("C", lambda x: MIDDLE(x) ** 2))
assert CLOUDS[1][1](0.3) > 2 * CLOUDS[1][1](0.7) and MIDDLE(0.5) ** 2 < 0.6 * MIDDLE(0.25) ** 2


@figure("q1-07-check-mixture", size=(FULL, H), kind="graph",
        alt="Above: box 1, whose floor is raised in the right half, and box 2, whose floor is raised in the middle third. Below: cloud A with its hill right of the middle, cloud B with its hill left of the middle, and cloud "
            "C with two hills and a dip between them.")
def side(c):
    page(c, FULL, H)
    w = 3.2
    for x0, name, pts in ((2.4, "box 1", [(0, 0), (0.5, 0), (0.5, 1), (1, 1)]), (7.7, "box 2", [(0, 0), (1 / 3, 0), (1 / 3, 1), (2 / 3, 1), (2 / 3, 0), (1, 0)])):
        f = frame(c, (0, 1), (0, 1), (x0, 5.6, x0 + w, 6.6))
        c.path([f(*p) for p in pts], color=POTENTIAL, width=2.0)
        c.path([f(0, 0), *[f(*p) for p in pts], f(1, 0)], closed=True, color=None, fill="#E5EFEF", layer=BACK)
        walls(c, x0, x0 + w, 5.6, 7.9, floor=False)
        text(c, x0 + w / 2, 5.1, name, INK)
    for i, (name, g) in enumerate(CLOUDS):
        x0 = 0.6 + i * 4.5
        f = frame(c, (0, 1), (0, 2.7), (x0, 1.0, x0 + w, 4.1))
        under(c, f, g, 0, 1, SQUARE)
        c.path([f(x, g(x)) for x in np.linspace(0, 1, 161)], color=SQUARE, width=1.7)
        walls(c, x0, x0 + w, 1.0, 4.2)
        text(c, x0 + w / 2, 0.5, f"cloud {name}", INK)
