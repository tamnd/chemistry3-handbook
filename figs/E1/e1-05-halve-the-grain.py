"""E1, Chapter 5, fig:tea-halve. One cube, and the same cube cut in eight: the surface doubles."""

from _e1_05 import CREMA, MILD, page, say, tint

from chb.figlib import FULL, figure

A = 0.80
assert round(6 * A * A, 2) == 3.84 and round(8 * 6 * (A / 2) ** 2, 2) == 7.68


def cube(c, x, y, a):
    d = 0.42 * a
    for pts, k in ((((x, y), (x + a, y), (x + a, y + a), (x, y + a)), 0.5), (((x + a, y), (x + a + d, y + 0.6 * d), (x + a + d, y + a + 0.6 * d), (x + a, y + a)), 0.2),
                   (((x, y + a), (x + a, y + a), (x + a + d, y + a + 0.6 * d), (x + d, y + a + 0.6 * d)), 0.75)):
        c.path(list(pts), closed=True, color=MILD, width=1.0, fill=tint(CREMA, k))


@figure("e1-05-halve-the-grain", size=(FULL, 2.05), kind="drawing",
        alt="Left one cube with an edge of 0.8 mm and a surface of 3.84 square millimetres. Right eight cubes with an edge of 0.4 mm that together have 7.68 square millimetres. "
            "The mass is the same.")
def halve(c):
    page(c, FULL, 2.05)
    cube(c, 1.2, 1.65, 2.2)
    c.arrow((5.1, 3.0), (6.6, 3.0), width=1.4)
    say(c, 5.85, 3.35, "three cuts")
    for z in (1, 0):
        for j in (0, 1):
            for i in (0, 1):
                cube(c, 7.7 + 1.55 * i + 0.72 * z, 1.4 + 1.5 * j + 0.43 * z, 1.1)
    say(c, 2.3, 1.2, "0.8 mm")
    say(c, 8.25, 1.05, "0.4 mm")
    say(c, 2.6, 0.35, "surface 3.84 mm²")
    say(c, 9.4, 0.35, "surface 7.68 mm², the same mass")
