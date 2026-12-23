"""A1, Chapter 5, fig:abt-citric. The curve of citric acid with its one cliff."""

from _a1_05 import ANALYTE, CITRIC, STRUT, TITRANT, draw, graph, page, ph_at, shares, volume, way

from chb.figlib import FULL, figure

LEMON = [(CITRIC, 0.1)]
assert [f"{ph_at(v, LEMON):.2f}" for v in (0, 12.5, 25, 37.5, 50, 62.5, 74.8, 75, 75.2)] == ["2.08", "3.12", "3.95", "4.76", "5.58", "6.42", "8.48", "9.40", "10.31"]
assert round(100 * shares(CITRIC, ph_at(25, LEMON))[1]) == 77


@figure("a1-05-citric-one-cliff", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The curve of citric acid climbs in one long slope from pH 2.1 to 7 between 0 and 73 mL and has one cliff at 75 mL. Dashed lines at 25, 50 and 75 mL mark one, two and three protons. "
            "At the first two nothing happens.")
def citric(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 100), (0, 14), (1.2, 1.15, 13.0, 6.1), range(0, 101, 25), range(0, 15, 2))
    for v, words in ((25, "one proton"), (50, "two protons"), (75, "three protons")):
        c.segment(f(v, 0), f(v, 14), color=TITRANT, width=1.0, dash="dashed")
        c.text(f(v - 0.8, 12.9), STRUT + words, pos="left", color=TITRANT, gap=2)
    draw(c, f, way(lambda p: volume(p, LEMON), 0, 100), ANALYTE, 2.4)
