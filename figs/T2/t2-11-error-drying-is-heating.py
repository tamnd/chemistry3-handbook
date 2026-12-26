"""T2, Chapter 11, fig:scd-error-drying-is-heating. The slice of 5 mm: the temperature of its skin and the water that it still holds, against
the time [boutelba2018]."""

from _t2 import BACK, GREY, HEAT, WATER, page, says, tint, words
from _t2_01 import graph
from _t2_11 import dot, potato
from chb.figlib import FULL, figure


@figure("t2-11-error-drying-is-heating", size=(FULL, 3.3), kind="graph",
        alt="Two graphs over one time from 0 to 6 hours. Below, the water falls from 5.5 grams to nearly zero. Above, the skin "
            "stays near 26 degrees in the first hour and climbs towards the 51 degrees of the air only when most of the water has "
            "gone.")
def views(c):
    page(c, FULL, 3.3)
    rows = potato(1)
    end = rows[-1][2]
    g = graph(c, (1.6, 4.7, 9.8, 7.5), (0, 6.6), (18, 54), [0, 1, 2, 3, 4, 5, 6], [20, 30, 40, 50], "", "skin in °C", high=0.4)
    c.segment(g(0, 51), g(6.6, 51), color=HEAT, width=1.1, dash="dashed")
    c.path([g(t, s) for t, s, _ in rows], color=tint(HEAT, 0.45), width=1.0)
    for t, s, _ in rows:
        dot(c, g(t, s), HEAT, r=0.08)
    words(c, 10.0, g(0, 51)[1], "the air, 51 °C", pos="right", colour=HEAT)
    words(c, 10.0, g(0, 28)[1], ["wet, and so", "the skin is cool"], pos="right", colour="mutedtext")
    h = graph(c, (1.6, 1.2, 9.8, 3.6), (0, 6.6), (0, 6), [0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 6], "time in h", "water that can leave, in g", low=0.7, high=0.36)
    c.path([h(t, m - end) for t, _, m in rows], color=tint(WATER, 0.45), width=1.0)
    for t, _, m in rows:
        dot(c, h(t, m - end), WATER, r=0.08)
    half = next(i for i, r in enumerate(rows) if r[1] > 40)
    c.segment(h(rows[half][0], 0), h(rows[half][0], 5.6), color=GREY, width=0.7, dash="dashed", layer=BACK)
    c.segment(g(rows[half][0], 18), g(rows[half][0], 54), color=GREY, width=0.7, dash="dashed", layer=BACK)
    words(c, 10.0, h(0, 2.4)[1], ["the skin passes 40 °C", f"when {100 * (1 - (rows[half][2] - end) / (rows[0][2] - end)):.0f} \\% of this", "water has gone"], pos="right")
    says(c, 13.2, 0.3, "measured on one slice")
