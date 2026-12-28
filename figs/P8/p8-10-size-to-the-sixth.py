"""P8, Chapter 10, fig:stl-sixth-power. The sixth power of the size."""

from _p8_10 import BACK, GRAIN, ORANGE, STRUT, Paper, dot, grain, page, says, tint, words

from chb.figlib import figure


@figure("p8-10-size-to-the-sixth", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="On paper with steps of ten a steep straight line goes from 1 at 10 nm to one million at 100 nm. From about 45 nm on the paper is shaded, because the law ends there for blue light, and the line is dashed.")
def size_to_the_sixth(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (2.2, 12.7), (1.5, 6.7), (5, 200), (1e-2, 1e8), xlog=True, ylog=True)
    a, b = p.at(45, 1e-2), p.at(200, 1e8)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GRAIN, 0.86), color=None, width=0, layer=BACK)
    p.bottom([5, 10, 20, 50, 100, 200], "diameter, nm", ["5", "10", "20", "50", "100", "200"], grid=True)
    p.left([0.01, 1, 100, 1e4, 1e6, 1e8], "light of one grain", ["0.01", "1", "100", "10,000", "1 million", "100 million"], grid=True)
    p.curve(lambda d: (d / 10) ** 6, 5, 45, color=ORANGE, width=2.2)
    p.curve(lambda d: (d / 10) ** 6, 45, 200, color=ORANGE, width=2.0, dash="dashed")
    for d in (10, 20, 100):
        q = p.at(d, (d / 10) ** 6)
        dot(c, q, "square", ORANGE)
    c.text((p.at(10, 1)[0] + 0.2, p.at(10, 1)[1] - 0.2), STRUT + "1", pos="right", gap=0)
    c.text((p.at(20, 64)[0] + 0.2, p.at(20, 64)[1] - 0.2), STRUT + "64", pos="right", gap=0)
    c.text((p.at(100, 1e6)[0] + 0.2, p.at(100, 1e6)[1] - 0.2), STRUT + "1 million", pos="right", gap=0)
    words(c, p.at(95, 1)[0], p.at(1e1, 0.6)[1], ["too much here:", "the grain is no longer", "small beside the wave"])
    says(c, 13.2, 7.35, "computed")
