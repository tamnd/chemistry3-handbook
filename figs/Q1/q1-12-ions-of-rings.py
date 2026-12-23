"""Q1, Chapter 12, fig:huc-ions-of-rings. Rings of three, five and seven with the charge that gives them 4n + 2 electrons."""

from _q1_12 import FULL, cloud, corners, levels, lines, num, page, radius, ring, solve, sticks

from chb.figlib import figure

IONS = ((3, "+", 2, "two electrons", 4), (5, "{-}", 6, "six electrons", 6.472), (7, "+", 6, "six electrons", 8.988))


@figure("q1-12-ions-of-rings", size=(FULL, 3.1), kind="energy-profile",
        alt="Three rings with their levels. A triangle with a plus charge has two electrons in the lowest level. A pentagon with a minus charge has six electrons: two "
            "in the lowest level and four in the pair at 0.618. A heptagon with a plus charge has six electrons: two in the lowest level and four in the pair at "
            "1.247. The levels above are empty.")
def ions(c):
    page(c, FULL, 3.1)
    y0, s = 3.2, 0.95
    c.segment((0.6, y0), (12.9, y0), color="muted", width=0.7, dash="dashed")
    c.label((0.55, y0), r"\alpha", pos="left", gap=3)
    for i, (n, sign, e, words, total) in enumerate(IONS):
        assert abs(cloud(n, ring(n), e)[3] - total) < 0.0006 and e % 4 == 2
        x0 = 2.35 + 4.35 * i
        at = (x0, 6.45)
        sticks(c, corners(n, 0.92 * radius(n), at, 90), ring(n), width=1.8)
        c.label(at, sign, pos="center", size="large")
        levels(c, x0 - 0.15, y0, s, solve(n, ring(n))[0], e, w=0.72, gap=0.16, h=0.48, names=lambda v: num(v))
        lines(c, x0, 0.55, words)
