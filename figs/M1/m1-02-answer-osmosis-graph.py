"""M1, Chapter 2, fig:gnt-answer-osmosis. The four points with their line and its start."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, bold, dot, figure, osmosis_axes, page, say, says

START, RISE = 24.8, 1.2375


@figure("m1-02-answer-osmosis-graph", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The same four points with a straight line through them. The line meets the axis at 24.8, and this start gives 100,000 grams per mole.")
def answer(c):
    page(c, FULL, 2.85)
    g = osmosis_axes(c)
    g.line([(2, START + 2 * RISE), (9, START + 9 * RISE)], CHAIN, 1.5)
    g.line([(0, START), (2, START + 2 * RISE)], CHAIN, 1.5, "dashed")
    dot(c, g.x(0), g.y(START), 0.13, SMALL, False, 1.8)
    c.segment((g.x(0) + 0.17, g.y(START) - 0.08), (g.x(1.3), g.y(23)), color=GREY, width=0.8)
    say(c, g.x(1.4), g.y(22.8), bold("24.8, so 100,000 g/mol"), pos="right", color=SMALL)
    says(c, 13.1, 6.7, "computed")
