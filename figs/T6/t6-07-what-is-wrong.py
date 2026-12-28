"""T6, Chapter 7, section 5. F(t) of a tank with a short cut and a dead part. The moving form has a slider for each."""

from _t6 import REAL, TANK, WRONG, curve, page, plot, says, words
from _t6_07 import FULL, faulty, figure, same, tanks_f

H = 2.9
S, D = 0.2, 0.25
same(faulty(1, S, D), 0.725, 3)


@figure("t6-07-what-is-wrong", size=(FULL, H), kind="graph",
        alt="F of t of a sick tank and of a healthy one. The healthy one, dashed, starts at zero. The sick one starts at 0.2, the share of the short cut, and climbs to one a little above the other. The area between the sick curve and the line at one is 0.75, the share of the volume that works.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 12.4, 6.1), (0, 4), (0, 1.12), (0, 1, 2, 3, 4), (0, 0.2, 0.4, 0.6, 0.8, 1), r"time in units of $\tau$", "$F(t)$")
    f = lambda x: faulty(x, S, D)  # noqa: E731
    pts = [at(4 * i / 80, f(4 * i / 80)) for i in range(81)]
    c.path([at(0, 1), *pts, at(4, 1)], closed=True, color=None, width=0, fill="#F6ECDD", layer=1)
    c.segment(at(0, 1), at(4, 1), width=0.8, dash="dotted")
    curve(c, at, lambda x: tanks_f(1, x), 0, 4, colour=TANK, width=1.6, dash="dashed")
    c.segment(at(0, 0), at(0, S), color=WRONG, width=4)
    curve(c, at, f, 0, 4, colour=REAL, width=2.4)
    words(c, *at(0.14, 0.1), "the short cut: 0.2", pos="right", colour=WRONG)
    words(c, *at(0.1, 0.85), "area 0.75", pos="right")
    words(c, *at(1.75, 0.55), "a healthy tank starts at zero, area 1", pos="right", colour=TANK)
    c.segment(at(1.72, 0.57), at(1.05, 0.62), color=TANK, width=0.9)
    says(c, 13.3, 0.3, "model, short cut 0.2, dead part 0.25")
