"""T6, Chapter 1, section 5. A reactant that is in its own way: the rate rises first when A gets less."""

from _t6 import A, REAL, TANK, TUBE, block, curve, mark, page, plot, says, under, words
from _t6_01 import FULL, figure, same, slowed, tank_need, tube_need

H = 2.95


@figure("t6-01-slowed-by-itself", size=(FULL, H), kind="graph",
        alt="Left, the rate against the share of A that is left. From the right end it rises while A gets less, has its top when a fifth is left, and then falls to zero. Right, one over the rate against the conversion. It falls from 36 to 20 at 80 percent and then shoots up. A tank to 80 percent takes 16, a tube 21.6.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.4, 6.0, 5.9), (0, 1), (0, 0.06), (0, 0.2, 0.6, 1), (), "share of A that is left", "rate")
    curve(c, at, lambda s: s / (1 + 5 * s) ** 2, 0, 1, colour=A, width=2.4)
    p = at(0.2, 0.05)
    mark(c, *p, A)
    words(c, p[0], p[1] + 0.35, "fastest", colour=A)
    c.arrow(at(0.95, 0.036), at(0.55, 0.0475), width=1.2)
    words(c, *at(0.82, 0.0465), "on the way")
    at = plot(c, (7.9, 1.4, 12.6, 5.9), (0, 1), (0, 60), (0, 0.4, 0.8, 1), (0, 20, 40, 60), "conversion", r"$c_0/r$, in units of $1/k$")
    under(c, at, slowed, 0, 0.8, TUBE, share=0.6)
    block(c, at, 0, 0.8, 20, TANK, share=0.6, width=1.6)
    curve(c, at, slowed, 0, 0.976, colour=REAL, width=2.2, n=300)
    same(tank_need(slowed, 0.8), 16, 6)
    same(tube_need(slowed, 0.8), 21.6, 1)
    words(c, *at(0.4, 10), "tank 16.0", colour=TANK)
    words(c, *at(0.42, 39), "tube 21.6 with the cap", colour=TUBE)
    says(c, 13.3, 7.1, "computed, invented reaction")
