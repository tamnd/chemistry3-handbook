"""A1, Chapter 5, fig:abt-check-row. The curve of methanoic acid with a gap, and five marks at pH 4."""

from _a1_05 import ANALYTE, STRUT, TITRANT, draw, graph, page, volume, way

from chb.figlib import FULL, figure

ACID = [((3.745,), 0.1)]
MARKS = (9.0, 12.5, 16.0, 19.5, 23.0)
assert f"{volume(4, ACID):.1f}" == "16.0"


@figure("a1-05-check-one-row", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A titration curve that is interrupted between 7 and 24 mL. In the gap, at pH 4, stand five numbered marks, at 9.0, 12.5, 16.0, 19.5 and 23.0 mL.")
def row(c):
    page(c, FULL, 2.55)
    f = graph(c, (0, 30), (0, 14), (1.2, 1.15, 13.0, 5.45), range(0, 31, 5), range(0, 15, 2))
    pts = way(lambda p: volume(p, ACID), 0, 30)
    draw(c, f, [q for q in pts if q[0] < 7])
    draw(c, f, [q for q in pts if q[0] > 24.2])
    for k, v in enumerate(MARKS):
        x, y = f(v, 4)
        c.segment((x - 0.12, y), (x + 0.12, y), color=TITRANT, width=1.6)
        c.segment((x, y - 0.12), (x, y + 0.12), color=TITRANT, width=1.6)
        c.text((x, y + 0.42), STRUT + str(k + 1), color=TITRANT)
    c.text(f(1.0, 5.4), STRUT + "methanoic acid", pos="right", color=ANALYTE)
