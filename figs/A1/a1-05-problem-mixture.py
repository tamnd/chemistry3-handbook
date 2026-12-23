"""A1, Chapter 5, fig:abt-mixture. The curve of hydrochloric acid with ammonium chloride."""

from _a1_05 import AMMONIUM, ANALYTE, STRONG, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

BOTH = [(STRONG, 0.032), (AMMONIUM, 0.048)]
VS = (0, 7.9, 8, 8.1, 14, 20, 25)
assert [f"{ph_at(v, BOTH):.2f}" for v in VS] == ["1.49", "3.52", "5.34", "7.17", "9.25", "10.83", "12.00"], [ph_at(v, BOTH) for v in VS]


@figure("a1-05-problem-mixture", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A curve from pH 1.5 at 0 mL with one cliff at 8 mL up to about pH 8. Then it climbs slowly through pH 9.25 at 14 mL to pH 12 at 25 mL, without a second cliff.")
def mixture(c):
    page(c, FULL, 2.95)
    f = graph(c, (0, 30), (0, 14), (1.2, 1.15, 13.0, 6.45), range(0, 31, 2), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, BOTH), 0, 30), ANALYTE, 2.2)
