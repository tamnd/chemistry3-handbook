"""A1, Chapter 5, fig:abt-phosphoric. The curve of phosphoric acid with two cliffs and a third that the water hides."""

from _a1_05 import ANALYTE, PHOSPHORIC, STRUT, TITRANT, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

P = [(PHOSPHORIC, 0.1)]
assert [f"{ph_at(v, P):.2f}" for v in (24.9, 25, 25.1, 37.5, 49.9, 50, 50.1, 75, 100)] == ["4.44", "4.70", "4.96", "7.20", "9.42", "9.66", "9.90", "12.18", "12.46"]


@figure("a1-05-phosphoric-two-cliffs", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The curve of phosphoric acid with a cliff at 25 mL around pH 4.7 and a cliff at 50 mL around pH 9.7. At 75 mL, where the third proton should be gone, the curve is smooth at pH 12.2.")
def phosphoric(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 100), (0, 14), (1.2, 1.15, 13.0, 6.1), range(0, 101, 25), range(0, 15, 2))
    for v, words, y in ((25, "one proton", 12.9), (50, "two protons", 12.9), (75, "three protons", 6.0)):
        c.segment(f(v, 0), f(v, 14), color=TITRANT, width=1.0, dash="dashed")
        c.text(f(v - 0.8, y), STRUT + words, pos="left", color=TITRANT, gap=2)
    draw(c, f, way(lambda p: volume(p, P), 0, 100), ANALYTE, 2.4)
