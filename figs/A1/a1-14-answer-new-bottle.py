"""A1, Chapter 14, fig:qua-new-bottle-answer. The chart of the problem with the two means and the note of the day."""

from statistics import mean

from _a1_14 import NEW_BOTTLE, TITRANT, new_bottle_chart, page, words

from chb.figlib import FULL, figure

ONE, TWO = mean(NEW_BOTTLE[:12]), mean(NEW_BOTTLE[12:])
assert (round(ONE, 2), round(TWO, 2)) == (50.0, 51.1)


@figure("a1-14-answer-new-bottle", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="The chart of the problem. A thick line at 50.00 goes over the first twelve days and one at 51.10 over the other twelve. A dashed line stands between day 12 and day 13 with the note: day 13, new bottle of standard.")
def answer(c):
    page(c, FULL, 2.3)
    g = new_bottle_chart(c)
    g.points(NEW_BOTTLE, r=0.09)
    x = (g.x(12) + g.x(13)) / 2
    c.segment((x, 1.15), (x, 5.35), color=TITRANT, width=1.4, dash="dashed")
    words(c, (x, 5.6), "day 13: new bottle of standard", colour=TITRANT)
    for v, a, b, t, dy in ((ONE, 1, 12, "$50.00 \\pm 0.09$", -1.35), (TWO, 13, 24, "$51.10 \\pm 0.09$", -0.85)):
        c.segment((g.x(a) - 0.15, g.y(v)), (g.x(b) + 0.15, g.y(v)), color=TITRANT, width=2.6)
        words(c, ((g.x(a) + g.x(b)) / 2, g.y(v) + dy), t, colour=TITRANT)
