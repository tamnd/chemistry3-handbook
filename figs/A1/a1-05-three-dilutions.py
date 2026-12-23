"""A1, Chapter 5, fig:abt-three-dilutions. One strong acid at three concentrations, each with base of the same concentration."""

from _a1_05 import ANALYTE, GREY, STRONG, STRUT, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

LEVELS = ((0.1, 2.6, "0.1 mol/L"), (0.01, 1.8, "0.01 mol/L"), (0.001, 1.1, "0.001 mol/L"))


def around(x):
    return [round(ph_at(v, [(STRONG, x)], cb=x), 2) for v in (24.9, 25.1)]


assert around(0.1) == [3.70, 10.30] and around(0.001) == [5.70, 8.30], (around(0.1), around(0.001))


@figure("a1-05-three-dilutions", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three titration curves of a strong acid with cliffs at 25 mL. At 0.1 mol/L the cliff goes from about pH 3 to 11, at 0.01 mol/L from 4 to 10, and at 0.001 mol/L from 5 to 9. "
            "All three cross pH 7 at the same place.")
def dilutions(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 11.0, 6.6), range(0, 41, 5), range(0, 15, 2))
    c.segment(f(0, 7), f(40, 7), color=GREY, width=1.0, dash="dashed")
    for x, w, name in LEVELS:
        draw(c, f, way(lambda p, x=x: volume(p, [(STRONG, x)], cb=x), 0, 40), ANALYTE, w)
        c.text(f(40.4, ph_at(40, [(STRONG, x)], cb=x)), STRUT + name, pos="right", color=ANALYTE)
    c.text(f(39.6, 7.55), STRUT + "pH 7", pos="left", color="mutedtext")
