"""P6, Chapter 14, fig:top-two-balls. Two balls that fly, and the pair on the line that flies and turns."""

from _p6_14 import arrow, ball, cos, ENERGY, FACTOR, FULL, GREY, MANY, MARK, page, radians, sin, SMALL, sqrt, WAY, words

from chb.figlib import figure


@figure("p6-14-two-balls-touch", size=(FULL, 2.6), kind="particles",
        alt="Left: a small ball A and a larger ball B apart from each other, each with an arrow in any direction, three motions each. "
        "Right: the two touch at the distance d. The pair flies and turns, five motions. A dashed arrow shows the sixth, one "
        "towards the other.")
def f(c):
    page(c, FULL, 2.6)
    ball(c, 1.5, 4.2, 0.42, color=WAY, name="A")
    ball(c, 4.5, 2.9, 0.62, color=MANY, name="B")
    for (x, y), ends in (((1.5, 4.2), ((0.75, 0.75), (0.95, -0.35))), ((4.5, 2.9), ((-0.95, 0.85), (0.9, 0.75)))):
        d = 0.45 if x < 2 else 0.65
        dx, dy = ends[0]
        n = sqrt(dx * dx + dy * dy)
        arrow(c, (x + d * dx / n, y + d * dy / n), (x + dx * (1 + d), y + dy * (1 + d)), color=GREY, width=1.6)
    words(c, 3.0, 5.95, "before: two balls fly")
    words(c, 3.0, 1.0, "3 + 3 = 6 motions")
    arrow(c, (6.1, 3.5), (7.1, 3.5), color=GREY, width=2.0)
    x, y, a = 10.1, 3.5, 25
    ux, uy = cos(radians(a)), sin(radians(a))
    pa, pb = (x - 0.62 * ux, y - 0.62 * uy), (x + 0.42 * ux, y + 0.42 * uy)
    ball(c, *pa, 0.42, color=WAY)
    ball(c, *pb, 0.62, color=MANY)
    c.segment(pa, pb, color=ENERGY, width=1.8, layer=MARK)
    words(c, x - 0.35, y + 0.3, "$d$", color=ENERGY)
    for s in (70, 250):
        c.path([(x + 1.45 * cos(radians(s + j)), y + 1.45 * sin(radians(s + j))) for j in range(0, 61, 5)], color=FACTOR, width=1.7, arrow="->")
    arrow(c, (x + 1.5, y - 0.3), (x + 2.6, y - 0.75), color=GREY, width=1.6)
    words(c, x + 0.1, 5.95, "on the line: one pair")
    words(c, x + 0.1, 1.0, "3 of flying + 2 of turning = 5")
    words(c, x + 0.1, 0.45, "the sixth: nearer, over the line", size=SMALL, color=ENERGY)
