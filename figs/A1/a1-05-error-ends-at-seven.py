"""A1, Chapter 5, fig:abt-seven. Three titrations with the same amounts and three different ends."""

from _a1_05 import AMMONIUM, ANALYTE, FLASK, GREY, PRODUCT, STRONG, STRUT, TITRANT, acid_volume, dot, draw, graph, page, ph_acid, ph_at, volume, way

from chb.figlib import FULL, figure

AMMONIA, HCL = [(AMMONIUM, 0.1)], [(STRONG, 0.1)]
ENDS = [(ph_acid(25, AMMONIA, 0.1), PRODUCT), (ph_at(25, HCL), TITRANT), (ph_at(25, FLASK), ANALYTE)]
assert [f"{p:.1f}" for p, _ in ENDS] == ["5.3", "7.0", "8.7"] and f"{acid_volume(7, AMMONIA, 0.1):.2f}" == "24.86"


@figure("a1-05-error-ends-at-seven", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three curves with their equivalence points at 25 mL: ammonia with an acid at pH 5.3, hydrochloric acid with a base at pH 7.0, ethanoic acid with a base at pH 8.7. A dashed line at pH 7 goes through the middle one only.")
def ends(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.6), range(0, 41, 5), range(0, 15, 2), x="volume of titrant in mL")
    c.segment(f(0, 7), f(40, 7), color=GREY, width=1.2, dash="dashed")
    draw(c, f, way(lambda p: volume(p, HCL), 0, 40), TITRANT, 1.9)
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), ANALYTE, 1.9)
    draw(c, f, way(lambda p: acid_volume(p, AMMONIA, 0.1), 0, 40), PRODUCT, 1.9)
    for p, colour in ENDS:
        dot(c, f(25, p), colour, 0.14)
        c.text(f(25.8, p + (0.5 if p > 6.9 and p < 7.1 else 0)), STRUT + f"{p:.1f}", pos="right", color=colour)
    c.text(f(11, 10.5), STRUT + "ammonia, with an acid", color=PRODUCT)
    c.text(f(11, 5.6), STRUT + "ethanoic acid, with a base", color=ANALYTE)
    c.text(f(11, 2.3), STRUT + "hydrochloric acid, with a base", color=TITRANT)
