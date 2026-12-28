"""E3, Chapter 7, fig:oil-quiet-steep. The three parts of the curve as an idea, and the walnut oil at 40 degrees Celsius from its two rates."""

import math

from _e3_07 import FULL, GREY, MEASURED, RAD, dashed, figure, graph, math, page, table, words


LINOLEIC = 1878.0                                         # mmol in one mole of the fat at the start, from the paper


@figure("e3-07-quiet-then-steep", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left, a curve drawn as an idea with three parts: quiet, steep, and slower at the end. Right, the lost linoleic acid of "
            "walnut oil in percent against days: a line to 7 percent on day 45, then a steep line to 69 percent on day 59. A dashed "
            "line goes on with the first rate.")
def steep(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 10), (0, 1.05), (0.9, 1.3, 5.9, 5.9), [], [], "time", "oxygen taken up", grid=False)
    raw = [(t / 20, 1 / (1 + math.exp(-1.9 * (t / 20 - 6.2)))) for t in range(201)]
    f.trace([t for t, _ in raw], [v for _, v in raw], color=RAD, width=2.0)
    for t in (4.6, 7.8):
        dashed(c, f.P((t, 0)), f.P((t, 1.05)))
    words(c, *f.P((2.3, 0.35)), "quiet")
    words(c, *f.P((6.2, 1.13)), "steep")
    words(c, *f.P((8.95, 0.55)), "slower")
    words(c, 3.4, 0.05, "drawn as an idea", color="mutedtext")
    rate = next(r for r in table("walnut") if r["temperature"] == 40 and r["oil"] == "W" and r["group"] == "linoleic")
    g = graph(c, (0, 63), (0, 80), (7.9, 1.3, 13.1, 5.9), [0, 15, 30, 45, 60], [0, 20, 40, 60, 80], "time in days at 40 °C", "linoleic acid lost in \\%")
    a = 100 * rate["first_to"] * rate["first_rate"] / LINOLEIC
    b = a + 100 * (rate["second_to"] - rate["second_from"]) * rate["second_rate"] / LINOLEIC
    g.trace([0, 45, 59], [0, a, b], color=MEASURED, width=2.0)
    g.trace([45, 59], [a, a * 59 / 45], color=GREY, width=1.4, dash="dashed")
    dashed(c, g.P((45, 0)), g.P((45, 80)))
    words(c, *g.P((19, 13.5)), "0.16 \\% a day")
    words(c, *g.P((30, 50)), "4.4 \\% a day")
