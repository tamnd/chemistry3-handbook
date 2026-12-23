"""A1, Chapter 9, fig:grv-check-guests. Three grains of one solid, cut open, with foreign ions at three places."""

from _a1_09 import STRUT, W, ball, page, salt

from chb.figlib import FULL, figure

H = 2.15


@figure("a1-09-check-name-the-guest", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three grains, cut open. In grain A two violet ions lie in a gap of water inside the grain. In grain B violet ions lie along the outer edge. In grain C two violet ions stand in the rows of the other ions.")
def grains(c):
    page(c, FULL, H)
    s, a, y0 = W / 3, 0.38, 1.25
    nx, ny = 9, 7
    for i, t in enumerate("ABC"):
        x0 = (i + 0.5) * s - (nx - 1) * a / 2
        if i == 0:
            salt(c, x0, y0, nx, ny, a, holes={(5, 3), (6, 3), (5, 4), (6, 4), (6, 5), (5, 5), (4, 4)})
            for u, v in ((5.0, 3.5), (6.0, 4.7)):
                ball(c, x0 + u * a, y0 + v * a, "guest", 0.8 * a)
        elif i == 1:
            salt(c, x0, y0, nx, ny, a)
            for u, v in ((0, ny + 0.18), (3, ny + 0.18), (6, ny + 0.18), (7, ny + 0.18), (nx + 0.18, 4), (nx + 0.18, 1), (-1.18, 5), (-1.18, 2), (4, -1.18)):
                ball(c, x0 + u * a, y0 + v * a, "guest", a)
        else:
            salt(c, x0, y0, nx, ny, a, guests={(2, 4), (6, 2)})
        c.text(((i + 0.5) * s, 4.85), STRUT + f"\\textbf{{{t}}}")
