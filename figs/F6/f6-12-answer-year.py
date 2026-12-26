"""F6, Chapter 12, fig:brd-answer-year. How far a tenth more of the yield or of the growth moves the year, for near and far ends."""

from _f6_12 import FULL, GREY, GROWTH, SLIP, SOURCE, Graph, dot, figure, page, say

STEP = 0.1 / GROWTH                                       # years, for a tenth of the yield; the growth gives a tenth of the whole time
assert round(STEP, 1) == 8.9 and round(10 * STEP) == 89


@figure("f6-12-answer-year", size=(0.9 * FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph. Across: years to the end, 0 to 150. Up: by how many years a tenth moves it, 0 to 16. The line for the yield is level at 8.9. The line for the growth rises from zero, is at 3.3 at the time of Crookes, 33 years, and crosses the level line at 89 years.")
def answer(c):
    page(c, 0.9 * FULL, 2.6)
    g = Graph(c, (1.0, 1.3, 11.7, 5.95), (0, 150), (0, 16))
    g.frame((0, 4, 8, 12, 16), (0, 30, 60, 90, 120, 150))
    say(c, 0.05, 6.35, "moved by, years", pos="right", color=GREY)
    say(c, 6.35, 0.4, "years from the start to the end", color=GREY)
    c.path([(g.x(0), g.y(STEP)), (g.x(150), g.y(STEP))], color=SOURCE, width=2.0)
    c.path([(g.x(0), g.y(0)), (g.x(150), g.y(15))], color=SLIP, width=2.0)
    dot(c, g.x(10 * STEP), g.y(STEP), "computed", 0.12)
    c.segment((g.x(10 * STEP), g.y(STEP)), (g.x(10 * STEP), g.y(0)), color=GREY, width=0.9, dash="dotted")
    say(c, g.x(10 * STEP) + 0.12, g.y(0.9), "89", pos="right")
    c.segment((g.x(33), g.y(STEP)), (g.x(33), g.y(0)), color=GREY, width=0.9, dash="dotted")
    say(c, g.x(33) + 0.12, g.y(0.9), "Crookes", pos="right", color=GREY)
    say(c, g.x(4), g.y(STEP) + 0.3, "a tenth of the yield", pos="right", color=SOURCE)
    say(c, g.x(118), g.y(14.0), "a tenth of the growth", pos="left", color=SLIP)
