"""A1, Chapter 5, fig:abt-lost-gas. The end of a lemon titration with washing soda, with four amounts of dissolved carbon dioxide."""

from _a1_05 import ANALYTE, STRUT, TITRANT, draw, graph, lemon, page

from chb.figlib import FULL, figure

GAS = ((0.0, "none", 2.6), (1e-4, "0.1 mmol/L", 2.1), (1e-3, "1 mmol/L", 1.6), (3e-3, "3 mmol/L", 1.1))


@figure("a1-05-lost-carbon-dioxide", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="The pH against the share of the washing soda from 60 to 120 percent. Up to 90 percent four curves lie close together between pH 5.6 and 6.8. Without gas there is a cliff at 100 percent up to pH 11.5. With "
            "0.1 mmol/L the curve reaches 8.4, with 1 mmol/L 7.5, and with 3 mmol/L it is a flat slope up to 7.1.")
def lost(c):
    page(c, FULL, 2.95)
    f = graph(c, (60, 120), (4, 12), (1.2, 1.15, 10.9, 6.5), range(60, 121, 10), range(4, 13, 2), x="part of the way, in percent of the washing soda for three protons")
    c.segment(f(100, 4), f(100, 12), color=TITRANT, width=1.0, dash="dashed")
    c.text(f(100.6, 4.45), STRUT + "three protons", pos="right", color=TITRANT)
    for g, name, w in GAS:
        pts = [(60 + 60 * i / 400, lemon((60 + 60 * i / 400) / 100, g)) for i in range(401)]
        draw(c, f, pts, ANALYTE, w)
        c.text(f(120.6, pts[-1][1] - (0.12 if g > 2e-3 else 0)), STRUT + name, pos="right", color=ANALYTE)
    c.text(f(120.6, 9.75), STRUT + "gas that stays:", pos="right", color="mutedtext")
