"""T6, Chapter 4, misconceptions. Somebody heats the gas behind the first bed: the point is above the curve, and hydrogen gets lost."""

# names
from _t6 import LINE, RIGHT, WRONG, cross, hook, mark, page, root, says, words
from _t6_04 import FIRST_T, FIRST_X, RISE, chart, cool, end, far, limit, same

from chb.figlib import FULL, figure
# end

H = 3.3
HOT = 460.0


@figure("t6-04-error-hotter-is-better", size=(FULL, H), kind="graph",
        alt="The enlarged top of the map. The first bed ends on the curve of equilibrium at 415 degrees and 0.957. A red arrow heats the gas to 460 degrees, to a point above the curve. In the next bed the point slides back down to the curve, to 458 degrees and 0.940: less than before. A blue wavy arrow shows the other way, cooling, with free space up to the curve.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.9, 1.4, 9.6, 7.1), ts=(300, 500), xs=(0.90, 1.0), tt=(300, 350, 400, 450, 500), xx=(0.90, 0.92, 0.94, 0.96, 0.98, 1.0), digits=2)
    limit(c, at, 300, 500, width=2.2)
    c.path([at(300 + RISE * 0.9, 0.9), at(FIRST_T, FIRST_X)], color=LINE, width=1.6)
    t = root(lambda u: FIRST_X + (u - HOT) / RISE - far(u), 400, HOT)
    same(t, 458, 0)
    same(far(t), 0.940, 3)
    c.arrow(at(FIRST_T + 2, FIRST_X), at(HOT - 1, FIRST_X), color=WRONG, width=2.2)
    c.arrow(at(HOT, FIRST_X), at(t, far(t)), color=WRONG, width=2.2)
    cool(c, at(FIRST_T - 3, FIRST_X), at(330, FIRST_X), width=1.8)
    up = end(330, FIRST_X)
    c.arrow(at(330, FIRST_X), at(*up), color=RIGHT, width=2.2)
    mark(c, *at(FIRST_T, FIRST_X), "ink")
    cross(c, *at(474, 0.948))
    hook(c, *at(320, 0.970))
    words(c, 10.0, 5.6, ["Heated once more, the", "gas stands above the", "curve and goes back:", "0.940 and not 0.957."], pos="right", colour=WRONG)
    words(c, 10.0, 3.0, ["Cooled, it has", "room to climb."], pos="right", colour=RIGHT)
    says(c, 13.35, 0.4, "computed")
