"""A1, Chapter 5, fig:abt-check-which. The curve of ammonia with hydrochloric acid and the windows of four dyes."""

from _a1_05 import AMMONIUM, INDICATOR, PRODUCT, STRUT, WINDOWS, acid_volume, draw, graph, page, way

from chb.figlib import FULL, figure


def curve(p):
    return acid_volume(p, [(AMMONIUM, 0.1)], 0.1)


assert [f"{curve(p):.2f}" for p in (6.2, 4.2)] == ["24.98", "25.03"] and [f"{curve(p):.1f}" for p in (9.8, 8.2)] == ["5.5", "23.0"], [curve(p) for p in (9.8, 8.2, 6.2, 4.2)]


@figure("a1-05-check-which-indicator", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The falling curve of ammonia with hydrochloric acid, with its cliff at 25 mL between pH 7 and 3.5, and four violet bands: phenolphthalein 8.2 to 9.8, bromothymol blue 6.0 to 7.6, methyl red "
            "4.2 to 6.2 and methyl orange 3.4 to 4.4.")
def which(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.6), range(0, 41, 5), range(0, 15, 2), x="volume of acid in mL")
    for k, (name, (a, b)) in enumerate(WINDOWS.items()):
        c.region([f(0, a), f(40, a), f(40, b), f(0, b)], color=INDICATOR, k=(0.72, 0.88, 0.76, 0.86)[k])
        c.text(f(0.8, (a + b) / 2 + (0.25 if name == "methyl red" else 0)), STRUT + name, pos="right", color=INDICATOR, gap=0)
    draw(c, f, way(curve, 0, 40), PRODUCT, 2.4)
    c.text(f(12, 10.6), STRUT + "ammonia", color=PRODUCT)
