"""T2, Chapter 10, fig:abx-each-nine-costs-the-same. What is left in the gas against the height, for a firmly held gas and for the wash of the chapter."""

from _t2 import MARK, STILL, WATER, page, words
from _t2_10 import PHI, UNIT, fall, graph, left, math, units

from chb.figlib import FULL, figure

assert [round(units(PHI, 10.0**n), 1) for n in (1, 2, 3, 4)] == [4.4, 11.5, 19.1, 26.8]


@figure("t2-10-each-nine-costs-the-same", size=(FULL, 3.3), kind="graph",
        alt="A graph with a scale in steps of ten. For a gas that water holds firmly the rest falls along a straight line, by a "
            "factor of ten in 1.4 metres. In the wash with a factor of 1.425 the line gets flatter and needs 16 metres for four "
            "steps.")
def views(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.8, 1.5, 11.0, 7.0), (0, 18), (-2, 2), [0, 3, 6, 9, 12, 15, 18], [-2, -1, 0, 1, 2], "height in m", "share that stays, in percent", yticklabels=["0.01", "0.1", "1", "10", "100"])
    c.path([g(0, 2), g(UNIT * math.log(1e4), -2)], color=WATER, width=2.0)
    c.path([g(z / 10, 2 - math.log10(fall(PHI, z / 10 / UNIT))) for z in range(162) if fall(PHI, z / 10 / UNIT) < 1.02e4], color=STILL, width=2.0)
    for n in (1, 2, 3, 4):
        for z, col in ((UNIT * math.log(10.0**n), WATER), (UNIT * units(PHI, 10.0**n), STILL)):
            c.circle(g(z, 2 - n), 0.09, fill=col, color=col, layer=MARK)
            off, side = ((0.18, 0.26), "right") if col == STILL else ((-0.1, -0.24), "left")
            words(c, *(g(z, 2 - n) + off), f"{z:.1f}", pos=side, colour=col) if n < 4 or col == STILL else words(c, *(g(z, -2) + (0.2, 0.26)), f"{z:.1f}", pos="right", colour=col)
    words(c, *g(6.4, -1.1), ["water holds", "it firmly"], pos="right", colour=WATER)
    words(c, *g(8.2, 1.15), ["the water pushes back"], pos="right", colour=STILL)
