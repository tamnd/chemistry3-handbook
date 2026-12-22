"""F1, Chapter 6, fig:var-tiles. Two ways on a map and the tiles between them."""

from _f1_06 import SURF, TILE

from chb.figlib import BACK, HALF, figure, tint

LOW = [(0, 0), (2, 0), (2, 1), (4, 1), (4, 2), (5, 2), (5, 4)]
HIGH = [(0, 0), (0, 2), (1, 2), (1, 3), (3, 3), (3, 4), (5, 4)]
SIDE = 0.98


def inside(i, j):
    """Is the tile with the lower left corner (i, j) between the two ways?"""
    def level(way, x):
        return min(max(a[1], b[1]) if way is LOW else min(a[1], b[1]) for a, b in zip(way, way[1:], strict=False)
                   if a[1] == b[1] and min(a[0], b[0]) <= x <= max(a[0], b[0]))
    return level(LOW, i + 0.5) <= j < level(HIGH, i + 0.5)


TILES = [(i, j) for i in range(5) for j in range(4) if inside(i, j)]
assert len(TILES) == (2 + 3 + 3 + 4 + 4) - (0 + 0 + 1 + 1 + 2)


@figure("f1-06-tiles", size=(HALF, 2.3), kind="drawing",
        alt="A map with the temperature across and the pressure upwards. Two ways in steps go from the lower left corner to the upper right "
            "one. The field between them is covered with twelve square tiles, and each tile has a small arrow that turns round in it.")
def tiles(c):
    def at(x, y):
        return SIDE * x, SIDE * y
    for i, j in TILES:
        c.polygon([at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)], fill=tint(SURF, 0.78), color=SURF, width=0.7)
        x, y = at(i + 0.5, j + 0.5)
        ring = 0.24
        c.path([(x - ring, y + ring), (x - ring, y - ring), (x + ring, y - ring), (x + ring, y + ring), (x - ring + 0.12, y + ring)],
               color=SURF, width=0.9, arrow="->")
    c.path([at(*q) for q in LOW], color="ink", width=2.2)
    c.path([at(*q) for q in HIGH], color=TILE, width=2.2)
    c.arrow(at(5, 2.9), at(5, 3.2), color="ink", width=2.2)
    c.arrow(at(2.0, 3), at(2.3, 3), color=TILE, width=2.2)
    c.point(at(0, 0), r=2.8)
    c.point(at(5, 4), r=2.8)
    c.arrow((-0.45, -0.5), (5.4, -0.5), width=0.7, layer=BACK)
    c.arrow((-0.45, -0.5), (-0.45, 4.5), width=0.7, layer=BACK)
    c.label((5.45, -0.5), "T", pos="right")
    c.label((-0.45, 4.55), "p", pos="above")
