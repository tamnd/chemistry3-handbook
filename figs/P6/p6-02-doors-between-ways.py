"""P6, Chapter 2, fig:bol-doors. The ten ways as places in a triangle. Two ways are joined when one square moves."""

from _p6_02 import FULL, GREY, MARK, SMALL, WAY, math, page, tint, words

from chb.figlib import figure


@figure("p6-02-doors-between-ways", size=(FULL, 3.0), kind="map",
        alt="Ten rooms in a triangle, written as three numbers from 300 at the left corner, 030 at the right "
            "corner to 003 at the top. Lines with two arrow heads join the rooms that one move can change into "
            "each other. The room 111 is in the middle and has six doors.")
def f(c):
    page(c, FULL, 3.0)
    at = {}
    for a in range(4):
        for b in range(4 - a):
            d = 3 - a - b
            at[a, b, d] = (3.0 + 2.35 * (b + d / 2), 0.75 + 2.0 * d)
    doors = [(p, q) for p in at for q in at if p < q and sorted(i - j for i, j in zip(p, q)) == [-1, 0, 1]]
    assert len(at) == 10 and len(doors) == 18 and sum((1, 1, 1) in d for d in doors) == 6
    for p, q in doors:
        (x0, y0), (x1, y1) = at[p], at[q]
        n = math.dist(at[p], at[q])
        u, v = (x1 - x0) / n, (y1 - y0) / n
        c.path([(x0 + 0.52 * u, y0 + 0.52 * v), (x1 - 0.52 * u, y1 - 0.52 * v)], color=GREY, width=1.0, arrow="<->")
    for p, (x, y) in at.items():
        c.circle((x, y), 0.45, color=WAY, width=0.9, fill=tint(WAY, 0.88), layer=MARK)
        words(c, x, y, "{}{}{}".format(*p), color=WAY)
    words(c, 0.2, 5.6, "300: the first player", pos="right", size=SMALL)
    words(c, 0.2, 5.15, "has all three", pos="right", size=SMALL)
