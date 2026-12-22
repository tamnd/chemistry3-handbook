"""F2, Chapter 1, fig:rsk-slices. The six layers of the case, each with the hole that the report found in it."""

from _f2_01 import HOT, OIL, number, slice_, words

from chb.figlib import FULL, figure

NAMES = [["a limit that", "is written"], ["a question", "before a", "larger batch"], ["the hazard", "looked at", "on paper"], ["a notebook", "that is read"],
         ["a near miss", "that is told"], ["goggles"]]
OTHER = [((0.3, 0.82, 0.17),), ((0.72, 0.2, 0.2),), ((0.3, 0.17, 0.15), (0.7, 0.85, 0.14)), ((0.65, 0.2, 0.17),), ((0.3, 0.85, 0.16),), ((0.68, 0.17, 0.14), (0.3, 0.8, 0.2))]


@figure("f2-01-slices-with-names", size=(FULL, 2.2), kind="drawing",
        alt="Six slices of cheese one behind the other, each with some holes. One hole in each of them is at the same height, and an arrow goes through all six. The slices have "
            "the names: a limit that is written, a question before a larger batch, the hazard looked at on paper, a notebook that is read, a near miss that is told, goggles.")
def slices(c):
    c.view(0, 13.4, 0, 5.5)
    y, lane = 1.75, 0.52
    way = y + 2.9 * lane
    xs = [1.55 + 2.05 * i for i in range(6)]
    for x, more, name, n in zip(xs, OTHER, NAMES, range(1, 7), strict=True):
        slice_(c, x, y, h=2.9, w=0.6, holes=[(0.5, lane, 0.3), *more])
        number(c, (x, 1.12), n, OIL)
        words(c, x, 0.72 if len(name) == 3 else 0.68, name, step=0.34)
    left = 0.1
    for x in [*xs, None]:                                  # the arrow goes behind each slice from the left edge to the hole
        right = 13.3 if x is None else x - 0.62
        c.path([(left, way), (right, way)], color=HOT, width=2.4, **({"arrow": "->"} if x is None else {}))
        if x is not None:
            c.path([(x - 0.17, way), (x + 0.72, way)], color=HOT, width=2.4)
            left = x + 0.7
