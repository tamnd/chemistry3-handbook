"""P8, Chapter 9: rods in a honeycomb from the end, and the cell of one rod."""

from _p8_09 import EDGE, FULL, HEAD, MARK, REPEL, bead, figure, math, page, polar, pool, words

D, R = 1.75, 0.6


@figure("p8-09-problem-honeycomb-cell", size=(0.9 * FULL, 2.4), kind="drawing",
        alt="Round rods seen from the end, in rows that are shifted by half a step. A dashed hexagon round one rod is its cell. An arrow of the length d "
            "goes from the middle of one rod to the middle of the next, and a short one of the length r from a middle to the edge of a rod.")
def cell(c):
    page(c, 0.9 * FULL, 2.4)
    pool(c, 0.15, 0.15, 11.95, 5.95, skin=False, light=0.9)
    high = D * math.sqrt(3) / 2
    places = {(i, j): (1.6 + D * (i + 0.5 * (j % 2)), 1.53 + high * j) for j in range(3) for i in range(5)}
    for p in places.values():
        c.circle(p, R, color=HEAD, width=2.4, fill="#F7E3AE")
        c.circle(p, 0.04, color="ink", width=0.5, fill="ink")
    m = places[1, 1]
    c.path([polar(m, 30 + 60 * k, D / math.sqrt(3)) for k in range(6)], closed=True, color=REPEL, width=2.0, dash="dashed", layer=MARK)
    a, b = places[3, 1], places[4, 1]
    c.path([a, b], arrow="<->", width=1.2, layer=MARK)
    words(c, (a[0] + b[0]) / 2, a[1] + 0.3, "$d$")
    p = places[2, 0]
    c.path([p, polar(p, 35, R)], arrow="->", width=1.2, layer=MARK)
    words(c, p[0] - 0.08, p[1] + 0.27, "$r$")
    words(c, 11.75, 4.9, ["the cell", "of one rod"], pos="left", colour=REPEL)
    words(c, 11.75, 1.0, "water between", pos="left", colour=EDGE)
    assert bead and 2 * R < D
