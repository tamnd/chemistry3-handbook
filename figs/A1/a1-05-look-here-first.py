"""A1, Chapter 5, fig:abt-look-here. The seven verbs, and a curve whose height belongs to the dye and whose place is the result."""

from _a1_05 import ANALYTE, FLASK, INDICATOR, STRUT, TITRANT, draw, graph, page, ph_at, strip, volume, way

from chb.figlib import FULL, figure


@figure("a1-05-look-here-first", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Above, the seven verbs of an analysis with measure in colour. Below, a titration curve with a cliff at 25 mL. A violet arrow along the pH axis says "
            "that the height is a matter of the dye. An orange arrow along the volume axis says that the place is the result.")
def look(c):
    page(c, FULL, 2.95)
    strip(c, 0.25, 13.05, 6.95, lit=("measure",))
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 5.65), range(0, 41, 10), range(0, 15, 2))
    c.region([f(0, 8.2), f(40, 8.2), f(40, 9.8), f(0, 9.8)], color=INDICATOR, k=0.88)
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), ANALYTE, 2.6)
    c.segment(f(25, 0), f(25, ph_at(25, FLASK)), color=TITRANT, width=1.4, dash="dashed")
    c.text(f(1.0, 9.0), STRUT + "the height: a matter of the dye", pos="right", color=INDICATOR)
    c.arrow(f(33, 2.0), f(25.4, 0.5), color=TITRANT, width=1.3)
    c.text(f(33.2, 2.1), STRUT + "the place: the result", pos="above", color=TITRANT, gap=2)
    c.text(f(26, 5.6), STRUT + "the cliff", pos="right", color=ANALYTE)
