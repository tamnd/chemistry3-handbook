"""F2, Chapter 14, fig:emg-slices-after. The six slices of Chapter 1; the hole of the fifth one is closed, and the arrow ends there."""

from _f2_01 import CALM, HOT, OIL, number, slice_, words

from chb.figlib import FULL, figure

NAMES = [["a limit that", "is written"], ["a question", "before a", "larger batch"], ["the hazard", "looked at", "on paper"], ["a notebook", "that is read"],
         ["a near miss", "that is told"], ["goggles"]]
OTHER = [((0.3, 0.82, 0.17),), ((0.72, 0.2, 0.2),), ((0.3, 0.17, 0.15), (0.7, 0.85, 0.14)), ((0.65, 0.2, 0.17),), ((0.3, 0.85, 0.16),), ((0.68, 0.17, 0.14), (0.3, 0.8, 0.2))]


@figure("f2-14-slices-after", size=(FULL, 2.2), kind="drawing",
        alt="The six slices of cheese of Chapter 1, one behind the other. An arrow goes through a hole in the first four. In the fifth slice, a near miss that is told, this hole is closed with a green patch, and the arrow ends there. It does not reach the sixth slice, goggles.")
def slices(c):
    c.view(0, 13.4, 0, 5.5)
    y, lane = 1.75, 0.52
    way = y + 2.9 * lane
    xs = [1.55 + 2.05 * i for i in range(6)]
    for i, (x, more, name) in enumerate(zip(xs, OTHER, NAMES, strict=True)):
        closed = i == 4
        slice_(c, x, y, h=2.9, w=0.6, holes=more if closed else [(0.5, lane, 0.3), *more], patch=[(0.5, lane, 0.3)] if closed else ())
        number(c, (x, 1.12), i + 1, CALM if closed else OIL)
        words(c, x, 0.72 if len(name) == 3 else 0.68, name, step=0.34, color=CALM if closed else "ink")
    left = 0.1
    for x in xs[:4]:
        c.path([(left, way), (x - 0.62, way)], color=HOT, width=2.4)
        c.path([(x - 0.17, way), (x + 0.72, way)], color=HOT, width=2.4)
        left = x + 0.7
    c.path([(left, way), (xs[4] - 0.66, way)], color=HOT, width=2.4, arrow="->")
