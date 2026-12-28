"""M2, Chapter 1, fig:cub-many-cells. Six boxes on one flat lattice; five are cells and one is not."""

from _m2_01 import FULL, GREY, ONE, TWO, W, WRONG, cross, letter, mark, page, tint, words
from chb.figlib import figure

K = 0.98                                                       # one step of the lattice on the page, cm
CELLS = {                                                      # corner, first step, second step, colour, place of the letter
    "A": ((0, 3), (1, 0), (0, 1), ONE), "B": ((2, 3), (1, 0), (1, 1), ONE), "C": ((5, 3), (1, 0), (2, 1), ONE),
    "D": ((0, 1), (1, 1), (1, -1), TWO), "E": ((9, 3), (3, 0), (0, 1), TWO), "F": ((5, 1), (1.5, 0), (0, 1), WRONG)}


def count(o, u, v, push=(0.0137, 0.0071)):
    """The points inside the box after a small push."""
    d, n = u[0] * v[1] - u[1] * v[0], 0
    for i in range(-3, 18):
        for j in range(-3, 9):
            x, y = i - o[0] - push[0], j - o[1] - push[1]
            s, t = (x * v[1] - y * v[0]) / d, (u[0] * y - u[1] * x) / d
            n += 0 <= s < 1 and 0 <= t < 1
    return n


assert [count(*CELLS[k][:3]) for k in "ABCDE"] == [1, 1, 1, 2, 3]


@figure("m2-01-many-cells-one-layer", size=(FULL, 2.0), kind="crystal",
        alt="A square net of points with six boxes. A is a square, B and C are slanted boxes with the same area. D is a square on its corner with a point in the middle. E is three squares long. F has two corners between the points, and a copy of it is drawn with a dashed line beside it.")
def f(c):
    page(c, FULL, 2.0)

    def at(x, y):
        return 0.38 + (x + 0.0) * K + 0.05, 0.55 + y * K

    def quad(o, u, v, **kw):
        c.polygon([at(*o), at(o[0] + u[0], o[1] + u[1]), at(o[0] + u[0] + v[0], o[1] + u[1] + v[1]), at(o[0] + v[0], o[1] + v[1])], **kw)

    for _, (o, u, v, colour) in CELLS.items():
        quad(o, u, v, fill=tint(colour, 0.82), color=colour, width=1.5)
    o, u, v, colour = CELLS["F"]
    quad((o[0] + u[0], o[1]), u, v, color=colour, width=1.0, dash="dashed")
    for i in range(14):
        for j in range(5):
            if at(i, j)[0] < W - 0.2:
                mark(c, at(i, j), 0.07)
    for k, (o, u, v, _) in CELLS.items():
        m = (o[0] + (u[0] + v[0]) / 2, o[1] + (u[1] + v[1]) / 2)
        letter(c, *(at(*m) if k not in "D" else at(m[0] - 0.42, m[1])), k)
    for k, t in (("A", "1"), ("B", "1"), ("C", "1"), ("E", "3")):
        o, u, v, _ = CELLS[k]
        words(c, *at(o[0] + u[0] / 2, 2.55), f"{t} point" + ("s" if t != "1" else ""), GREY)
    words(c, *at(3.2, 1.5), "2 points", GREY)
    cross(c, *at(8.55, 1.5), 0.16)
    words(c, *at(10.6, 1.5), "corners between points", WRONG)
