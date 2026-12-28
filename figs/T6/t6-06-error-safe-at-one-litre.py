"""T6, Chapter 6, fig:rwy-error-safe-at-one-litre. The same mixture in four cubes: the rise above the wall, and the size at which there is no state any more."""

from _t6 import GREY, MADE, mark, page, plot, rect, says, words
from _t6_06 import COOL, LAST, PALE, SMALL, TOUCH, crossings, same, takes

from chb.figlib import FULL, figure


@figure("t6-06-error-safe-at-one-litre", size=(FULL, 2.8), kind="graph",
        alt="A graph of the rise above the wall against the edge of a cube from 0 to 40 centimetres. The curve is flat at first, "
            "2.1 K at 10 centimetres, climbs to 6.8 K at 20 and stands upright at 21.3 centimetres. To the right of it the field is "
            "grey with the words no state.")
def views(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.6, 1.6, 9.2, 5.7), (0, 40), (0, 11), (0, 10, 20, 30, 40), (0, 5, 10), "edge of the cube, cm", "rise above the wall, K")
    last = SMALL * 10 / LAST
    same(last, 21.3, 1)
    rect(c, at(last, 0)[0], at(0, 0)[1], at(40, 0)[0], at(0, 11)[1], colour=None, width=0, fill=PALE)
    rise = lambda e: crossings(takes(e))[0] - COOL
    pts = [at(e, rise(e)) for e in [0.5 + 0.25 * k for k in range(82)] + [21.1, 21.2, 21.26]]
    c.path([*pts, at(last, TOUCH - COOL)], color=MADE, width=2.4)
    same(rise(10), 2.1, 1)
    same(rise(20), 6.8, 1)
    c.path([at(last, 0), at(last, 11)], color=GREY, width=1.0, dash="dashed")
    for e in (10, 20):
        mark(c, *at(e, rise(e)))
    words(c, at(9.5, 0)[0], at(0, 3.3)[1], "1 L")
    words(c, at(17.4, 0)[0], at(0, 7.3)[1], "8 L")
    words(c, at(31, 0)[0], at(0, 5.5)[1], "no state", colour="mutedtext")
    words(c, 9.7, 4.9, ["1 L: quiet,", "each time"], pos="right", gap=0)
    words(c, 9.7, 3.1, ["10 L: no state", "at all"], pos="right", gap=0)
    assert last ** 3 / 1000 < 10
    says(c, 13.2, 0.35, "computed, the invented mixture")
