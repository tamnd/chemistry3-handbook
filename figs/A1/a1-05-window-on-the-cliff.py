"""A1, Chapter 5, fig:abt-window. Three windows on the curves of ethanoic acid and of hydrochloric acid."""

from _a1_05 import ANALYTE, FLASK, INDICATOR, STRONG, STRUT, TITRANT, WINDOWS, draw, graph, page, volume, way

from chb.figlib import FULL, figure

DYES = ("methyl red", "bromothymol blue", "phenolphthalein")


@figure("a1-05-window-on-the-cliff", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Two titration curves and three violet bands for methyl red, bromothymol blue and phenolphthalein. The curve of hydrochloric acid crosses all three bands in its cliff. The curve of "
            "ethanoic acid runs flat through the band of methyl red and crosses only the band of phenolphthalein in its cliff.")
def window(c):
    page(c, FULL, 2.95)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.5), range(0, 41, 5), range(0, 15, 2))
    for k, name in enumerate(DYES):
        a, b = WINDOWS[name]
        c.region([f(0, a), f(40, a), f(40, b), f(0, b)], color=INDICATOR, k=(0.86, 0.78, 0.86)[k])
        c.text(f(39.5, (a + b) / 2), STRUT + name, pos="left", color=INDICATOR, gap=0)
    draw(c, f, way(lambda p: volume(p, [(STRONG, 0.1)]), 0, 40), TITRANT, 2.2)
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), ANALYTE, 2.2)
    c.text(f(2.5, 5.2), STRUT + "ethanoic acid", pos="right", color=ANALYTE)
    c.text(f(8, 0.65), STRUT + "hydrochloric acid", pos="right", color=TITRANT)
