"""A1, Chapter 9, fig:grv-stowaways. A guest on the surface, in a hole with water, and on a place of the crystal."""

from _a1_09 import GUEST, STRUT, W, ball, lines, page, salt

from chb.figlib import FULL, figure

H = 2.5


@figure("a1-09-three-stowaways", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three cuts through a crystal of blue and orange ions. (a) Violet ions sit outside on the edge. (b) In the middle is a hole with water and two violet ions. (c) A violet ion sits on a place of the "
            "crystal, between the others.")
def guests(c):
    page(c, FULL, H)
    s, a = W / 3, 0.38
    nx, ny = 8, 7
    y0 = 1.75
    for i in range(3):
        x0 = (i + 0.5) * s - (nx - 1) * a / 2
        if i == 1:
            hole = {(u, v) for u in (3, 4, 5) for v in (2, 3, 4)} | {(2, 3), (4, 5)}
            salt(c, x0, y0, nx, ny, a, holes=hole)
            for u, v in ((3.4, 2.7), (4.7, 3.9)):
                ball(c, x0 + u * a, y0 + v * a, "guest", 0.8 * a)
        else:
            salt(c, x0, y0, nx, ny, a, guests={(3, 3)} if i == 2 else ())
        if i == 0:
            m = 1.18 * a
            for u, v in ((1, ny - 1 + 1.18), (4, ny - 1 + 1.18), (5, ny - 1 + 1.18), (nx - 1 + 1.18, 2), (nx - 1 + 1.18, 5), (-1.18, 3), (2, -1.18), (6, -1.18)):
                ball(c, x0 + u * a, y0 + v * a, "guest", a)
            assert m > a
    for i, (t, u) in enumerate((("(a) on the surface", "it holds on at the edge"), ("(b) in a hole", "with the water around it"), ("(c) in the crystal", "on the place of another ion"))):
        c.text(((i + 0.5) * s, 5.75), STRUT + f"\\textbf{{{t}}}")
        c.text(((i + 0.5) * s, 0.65), STRUT + u, color="mutedtext")
    lines(c, W / 2, 0.2, ("the guest is violet, with a white middle",), color=GUEST)
