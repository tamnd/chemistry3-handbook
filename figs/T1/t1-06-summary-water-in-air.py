"""T1, Chapter 6, the summary. There, possible, and the dew point, on one picture."""

from _t1 import page
from _t1_06 import WATER, dew, dot, p_star, plot, rect, tint, water_line, words

from chb.figlib import FULL, figure

H = 3.3
THERE = 0.60 * p_star(25)
DEW = dew(THERE)


@figure("t1-06-summary-water-in-air", size=(FULL, H), kind="graph",
        alt="The line of the vapour pressure of water against the temperature. At the temperature of the air a bar stands under the line. Its filled part shows how much water is there, and the whole bar up to the line shows how much could be there. A dashed line goes from the top of the filled part to the left and meets the line at the dew point.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.0, 1.35, 9.2, 7.3), (0, 32), (0, 4.6), (), (), "temperature", "pressure of the water vapour")
    water_line(c, at, 0, 32, width=2.0, top=4.6)
    x, x1 = at(24, 0)[0], at(26, 0)[0]
    y0, y1, y2 = at(0, 0)[1], at(0, THERE)[1], at(0, p_star(25))[1]
    rect(c, x, y0, x1, y1, colour=None, fill=tint(WATER, 0.45))
    rect(c, x, y0, x1, y2, width=1.2, dash="dashed")
    q = at(DEW, THERE)
    c.path([(x, y1), q], width=1.4, arrow="->")
    c.segment(q, (q[0], y0), color=WATER, width=1.0, dash="dashed")
    dot(c, q, WATER, 0.11, "white")
    words(c, q[0] - 0.15, y0 + 0.5, "dew point", pos="left", gap=0, colour=WATER)
    words(c, (x + x1) / 2, y0 - 0.3, "the air")
    c.brace((x1 + 0.12, y1 - 0.03), (x1 + 0.12, y0 + 0.03))
    c.brace((9.25, y2), (9.25, y0 + 0.03))
    words(c, x1 + 0.35, (y0 + y1) / 2, "there", pos="right", gap=0, colour=WATER)
    words(c, 9.5, (y0 + y2) / 2 + 0.2, "possible", pos="right", gap=0)
    words(c, 11.9, 6.1, ["relative", "humidity"])
    words(c, 11.9, 5.2, "there")
    c.segment((11.0, 4.95), (12.8, 4.95), width=0.9)
    words(c, 11.9, 4.68, "possible")
