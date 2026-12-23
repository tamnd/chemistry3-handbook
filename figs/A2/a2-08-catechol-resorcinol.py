"""A2, Chapter 8, fig:cpl-two-diols. The measured rings of resorcinol and catechol at the same scale."""

from _a2_08 import AXIS, FULL, GREY, STRUT, draw, figure, measured, molecules, page, sheet

WIDTH = 34                                         # centimetres for one ppm


@figure("a2-08-catechol-resorcinol", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Two measured rows with the same scale. Above resorcinol: a triplet near 7.17 ppm, and near 6.45 ppm four lines beside a narrow group of three. Below catechol: two "
            "crowded groups of about five lines each near 6.93 and 6.86 ppm, each group the mirror picture of the other.")
def diols(c):
    page(c, FULL, 3.5)
    for y0, path, name, record, parts in (
            (5.35, "structures/benzene-1-3-diol.yaml", "resorcinol", 415, ((4.0, 7.215, 7.125, (7.20, 7.16)), (8.05, 6.525, 6.385, (6.52, 6.48, 6.44, 6.40)))),
            (1.05, "structures/benzene-1-2-diol.yaml", "catechol", 385, ((5.6, 6.99, 6.805, (6.98, 6.94, 6.90, 6.86, 6.82)),))):
        draw(c, molecules.structure(path), 1.75, y0 + 1.55, 0.6)
        c.text((1.75, y0 - 0.35), STRUT + name)
        for x0, left, right, ticks in parts:
            s = sheet(c, (x0, x0 + WIDTH * (left - right), y0, y0 + 2.9), left, right, ticks, axis="")
            measured(c, s, record, 0.95)
    c.text((8.6, 0.25), STRUT + AXIS)
    c.text((13.3, 8.6), STRUT + "1H, then 2H and 1H", color=GREY, pos="left", gap=0)
    c.text((13.3, 4.1), STRUT + "2H and 2H", color=GREY, pos="left", gap=0)
