"""P3, Chapter 12, fig:ext-opening-sour-water. A glass of sparkling water, and the step up to carbonic acid."""

import random

from _p3_12 import GIBBS, LEFT, RIGHT, cup, fluid, page, tex, tint, words

from chb.figlib import FULL, MARK, figure

COLOURS = "real"
PAPER = ("#D9534F", "#E8894A", "#EDB14B", "#D8C64F", "#8DB255", "#4E9A62", "#3B7F86")      # pH 2 to 8 on a strip


@figure("p3-12-opening-sour-water", size=(FULL, 2.9), kind="drawing",
        alt="On the left a glass of sparkling water with an orange strip of indicator paper beside a scale of colours; the strip "
            "matches pH 4. On the right two levels of energy: carbon dioxide and water below, carbonic acid 16 kJ/mol above, with an "
            "arrow that goes up. Of 589 molecules one is up there.")
def opening(c):
    page(c, FULL, 2.9)
    fluid(c, 0.62, 0.7, 3.38, 5.3, LEFT, 0.86)
    cup(c, 0.6, 0.7, 3.4, 6.4, 0.12)
    rnd = random.Random(5)
    for _ in range(46):
        x, y = rnd.uniform(0.8, 3.2), rnd.uniform(0.9, 5.2)
        if 1.75 < x < 2.35 and y > 2.3:
            continue
        c.circle((x, y), rnd.choice((0.05, 0.07, 0.1)), color=LEFT, width=0.6, fill="white")
    c.path([(1.85, 2.5), (2.25, 2.5), (2.25, 7.0), (1.85, 7.0)], closed=True, color="muted", width=0.7, fill="#F6F0DC", layer=MARK)
    c.path([(1.85, 2.5), (2.25, 2.5), (2.25, 5.0), (1.85, 5.0)], closed=True, color=None, fill=PAPER[2], layer=MARK)
    for k, colour in enumerate(PAPER):
        y = 1.0 + 0.62 * k
        c.path([(4.2, y), (4.9, y), (4.9, y + 0.5), (4.2, y + 0.5)], closed=True, color=None, fill=colour)
        c.text((4.95, y + 0.25), f"{k + 2}", pos="right", gap=2)
    words(c, (4.6, 5.75), "pH")
    c.arrow((2.35, 2.75), (4.1, 2.49), color="muted", width=0.8)
    y0, y1 = 1.7, 5.2
    c.segment((6.9, y0), (9.7, y0), color=LEFT, width=2.4)
    c.text((8.3, y0), tex("CO2") + " and " + tex("H2O"), pos="below", color=LEFT, gap=5)
    c.segment((9.9, y1), (12.5, y1), color=RIGHT, width=2.4)
    c.text((11.2, y1), tex("H2CO3"), pos="above", color=RIGHT, gap=5)
    c.arrow((9.8, y0 + 0.05), (9.8, y1), color=GIBBS, width=1.4)
    words(c, (9.95, 3.5), "+16 kJ/mol", pos="right", color=GIBBS)
    words(c, (11.2, 4.75), "1 of 589")
    words(c, (8.3, 2.15), "588 of 589")
    c.path([(6.3, 0.4), (6.3, 6.9)], color="light", width=0.8)
    words(c, (9.7, 6.6), "uphill, and still it happens", color="mutedtext")
