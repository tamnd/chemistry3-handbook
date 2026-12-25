"""P6, Chapter 8, fig:qui-count-tones. The tones as points of a grid inside an eighth of a ball."""

from _p6_08 import BACK, FULL, GREY, MANY, MARK, SMALL, WAY, arrow, cos, page, pi, sin, tint, words

from chb.figlib import figure

SMALL_R, LARGE_R, K = 3.5, 7, 0.78


@figure("p6-08-count-the-tones", size=(FULL, 3.5), kind="graph",
        alt="Three axes for the half waves in three directions and a grid of points between them. A small eighth of a ball with filled points"
        " and one of twice the radius with light points.")
def f(c):
    page(c, FULL, 3.5)
    x0, y0 = 5.0, 3.1

    def at(p):
        x, y, z = p
        return x0 + K * (x - 0.62 * y), y0 + K * (z - 0.38 * y)

    for d, name, dx, dy in (((7.9, 0, 0), "$n_x$", 0.35, 0), ((0, 7.6, 0), "$n_y$", -0.35, -0.1), ((0, 0, 7.2), "$n_z$", -0.4, 0)):
        arrow(c, at((0, 0, 0)), at(d), color="ink")
        words(c, at(d)[0] + dx, at(d)[1] + dy, name)
    count = {SMALL_R: 0, LARGE_R: 0}
    for y in range(1, 7):
        for x in range(1, 7):
            for z in range(1, 7):
                r2 = x * x + y * y + z * z
                if r2 > LARGE_R**2:
                    continue
                count[LARGE_R] += 1
                small = r2 <= SMALL_R**2
                count[SMALL_R] += small
                if small:
                    c.circle(at((x, y, z)), 0.10, color=WAY, fill=WAY, width=0.4, layer=MARK)
                else:
                    c.circle(at((x, y, z)), 0.05, color=MANY, fill=tint(MANY, 0.55), width=0.3)
    for r, color, width in ((SMALL_R, WAY, 1.6), (LARGE_R, MANY, 1.6)):
        for u, v in (((1, 0, 0), (0, 1, 0)), ((0, 1, 0), (0, 0, 1)), ((1, 0, 0), (0, 0, 1))):
            pts = [at([r * (cos(pi / 2 * i / 40) * a + sin(pi / 2 * i / 40) * b) for a, b in zip(u, v)]) for i in range(41)]
            c.path(pts, color=color, width=width, layer=BACK if r == LARGE_R else MARK)
    words(c, 11.2, 7.3, "twice the frequency:", color=MANY)
    words(c, 11.2, 6.8, "eight times the room", color=MANY)
    words(c, 11.6, 2.5, "up to one frequency", color=WAY)
    c.segment((10.1, 2.7), at((2.7, 0.5, 1.4)), color=WAY, width=0.7)
    words(c, 11.4, 0.5, "each point: one tone", size=SMALL, color=GREY)
    assert count[LARGE_R] > 5 * count[SMALL_R]
