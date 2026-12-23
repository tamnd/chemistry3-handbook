"""A1, Chapter 5, fig:abt-check-cliffs. Three acids with two protons, to be matched with their constants."""

from _a1_05 import ANALYTE, INDICATOR, PRODUCT, STRUT, draw, graph, page, volume, way

from chb.figlib import FULL, figure

ACIDS = (("A", (6.4, 10.3), INDICATOR), ("B", (2.0, 7.2), PRODUCT), ("C", (3.0, 4.4), ANALYTE))


@figure("a1-05-check-how-many-cliffs", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three small graphs, A, B and C, from 0 to 75 mL. A begins at pH 3.7 and has a low step at 25 mL. B begins at pH 1.5 and has a step at 25 mL and one at 50 mL. C begins at pH 2 and has one cliff, at 50 mL.")
def cliffs(c):
    page(c, FULL, 2.6)
    for j, (name, k, colour) in enumerate(ACIDS):
        x0 = 0.85 + 4.4 * j
        f = graph(c, (0, 75), (0, 14), (x0, 1.15, x0 + 3.5, 5.3), range(0, 76, 25), range(0, 15, 2), y="")
        draw(c, f, way(lambda p, k=k: volume(p, [(k, 0.1)]), 0, 75), colour, 2.1)
        c.text((x0 + 1.75, 5.85), STRUT + name)
    c.text((0.05, 5.75), STRUT + "pH", pos="right", color="mutedtext", gap=0)
