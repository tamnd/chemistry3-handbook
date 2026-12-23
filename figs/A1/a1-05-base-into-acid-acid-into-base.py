"""A1, Chapter 5, fig:abt-mirror. Ethanoic acid with a strong base, and ammonia with a strong acid."""

from _a1_05 import AMMONIUM, ANALYTE, FLASK, GREY, PRODUCT, STRUT, acid_volume, dot, draw, graph, page, ph_acid, ph_at, volume, way

from chb.figlib import FULL, figure

AMMONIA = [(AMMONIUM, 0.1)]                            # counted from NH4+, with as much base as ammonium: free ammonia


def falls(p):
    return acid_volume(p, AMMONIA, 0.1)


assert f"{ph_acid(25, AMMONIA, 0.1):.2f}" == "5.28" and abs(ph_acid(12.5, AMMONIA, 0.1) - 9.25) < 0.01
assert max(abs(ph_acid(v, AMMONIA, 0.1) + ph_at(v, FLASK) - 14) for v in (2, 10, 20, 24.9, 25.1, 30)) < 0.02


@figure("a1-05-base-into-acid-acid-into-base", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves. The blue one for ethanoic acid rises from pH 2.9 with a cliff at 25 mL. The green one for ammonia falls from pH 11.1 with a cliff at 25 mL. "
            "They are mirror images of each other in the line at pH 7.")
def mirror(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.1), range(0, 41, 5), range(0, 15, 2), x="volume of titrant in mL")
    c.segment(f(0, 7), f(40, 7), color=GREY, width=1.0, dash="dashed")
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), ANALYTE, 2.3)
    draw(c, f, way(falls, 0, 40), PRODUCT, 2.3)
    dot(c, f(25, ph_at(25, FLASK)), ANALYTE, 0.13)
    dot(c, f(25, ph_acid(25, AMMONIA, 0.1)), PRODUCT, 0.13)
    c.text(f(11, 3.4), STRUT + "ethanoic acid, a base runs in", color=ANALYTE)
    c.text(f(11, 10.6), STRUT + "ammonia, an acid runs in", color=PRODUCT)
    c.text(f(25.7, 8.73), STRUT + "8.73", pos="right", color=ANALYTE)
    c.text(f(25.7, 5.28), STRUT + "5.28", pos="right", color=PRODUCT)
